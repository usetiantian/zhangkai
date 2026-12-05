# kg-credential-redact — 经验库写入侧凭据脱敏

## 解决的问题

`plugins/hermes-kg/experience.py` 的 `record()` 把 `assistant_reply` / `user_input` /
`tool_output` **原文**写进 `hermes-kg.db` 的 `experiences` 表，无任何脱敏。

2026-07-24 的一次会话里出现了真 API key（`MINIMAX_CN_API_KEY`，值 `[REDACTED]`），
于是它至今躺在 `experiences.assistant_reply` 里。

**记忆库不是天然安全区** —— 它存的是"原文"，而原文里可能有凭据。

## 机制

入库**前**把文本里的凭据形态替换成 `[REDACTED]`。

覆盖形态：

| 形态 | 例子（值均为假） |
|---|---|
| OpenAI 兼容 | `sk-aaaa…` / `sk-ant-bbbb…` |
| AWS | `AKIAIOSFODNN7EXAMPLE` |
| GitHub | `ghp_cccc…` |
| Slack | `xoxb-dddd…` / `xapp-eeee…` |
| 赋值式 | `*_API_KEY=…` / `token: …` / `password = "…"` / `secret=…` |

白名单（**不**脱敏，避免误伤教学文本与无害短值）：
`your_api_key` / `changeme` / `${API_KEY}` / `token=ok` / `password=***` 等。

## 关键设计约束：绝不动非凭据内容

`experience.py` 里那段注释写得很清楚 ——

> 工具输出原文必须入库（错误现场）。库里没有工具输出 ⇒ 抽取只能瞎猜成闲聊句子。

所以脱敏**只针对凭据模式**。实测负控：215 字的真实 traceback 样本
（含 `File "run.py", line 128` / `ValueError` / `data={"size": 1536}`）
脱敏后**长度 215 → 215，一字未改**。

其它性质：

- **幂等**：对已脱敏文本再跑一次不产生二次替换
- **永不抛异常**：脱敏是安全网不是主链，异常时放行原文（`experience.py` 同款纪律）
- **入库前做，不做后置清洗**：后置会漏掉 FTS 索引（`exp_fts`）与 embedding 文本
  —— 那两处存的是同一份原文

## 怎么用

```python
from redact import redact, redact_fields

# 三个字段一次性脱敏
ui, ar, tool = redact_fields(user_input, assistant_reply, tool_output)
```

## 验证方法（可直接跑）

```bash
# 1) 模块自检：7 正控（必须吃掉）+ 7 负控（必须原样保留）
python scripts/redact.py
# 期望输出：14 行 [PASS]，末行 "RESULT: 全部通过"，exit code 0

# 2) 对真实库做只读验证（不打印任何真值）
sqlite3 "file:hermes-kg.db?mode=ro" \
  "SELECT rowid FROM experiences WHERE assistant_reply LIKE '%_API_KEY%';"
# 取那些 rowid 的 assistant_reply 跑 redact()，比对 redact.count_hits() 前后：
#   期望 前 > 0 且 后 == 0
```

## 实测结果（2026-12-06）

| 项 | 结果 |
|---|---|
| 模块自检 | **14/14**（7 正控 + 7 负控），rc=0 |
| 自检抓真 bug | 首轮 1 FAIL：`key = bbbb…` 未被脱敏（裸 `key` 不在关键词表）⇒ 已修（补 `\bkey\b`） |
| 真 key 实测 | 脱敏前命中 **5** 处 ⇒ 脱敏后 **0** 处，**无残留** |
| 工具输出完整性 | 215 字 → 215 字，**完全一致** |

## 已接入写入路径（2026-12-06 06:00 轮）

canonical 于 06:00 结束 ⇒ 冻结快照释放 ⇒ `plugins/hermes-kg/experience.py` 可安全改动。

接入点：`record()` 里 `tool_text` 拼好之后、`INSERT INTO experiences` 之前，
对三个字段各过一次 `redact.redact_fields()`。

**为什么必须在那个位置**：脱敏要在**所有下游使用点之前**——
入库 / FTS 双写 / 教训抽取 / embedding 文本源。漏掉任何一处就仍有副本残留。
（第一次插在 `record()` 开头是错的：那时 `tool_text` 还没定义 ⇒ NameError。）

**端到端实测**（副本上跑，live 库零写入）：

| 检查项 | 结果 |
|---|---|
| `experiences.user_input` | `MINIMAX_CN_API_KEY=[REDACTED]` |
| `experiences.assistant_reply` | `MINIMAX_CN_API_KEY=[REDACTED]` |
| `experiences.tool_output` | `KeyError: [REDACTED]`，`Traceback` / `line 128` **结构完整保留** |
| `exp_fts`（FTS 索引） | `[REDACTED]` ← **只有入库前脱敏才有这个效果** |
| 真凭据残留（含 FTS） | **0 处** |
| 教训抽取 | 不受影响（结构未改） |

详见周报「十三、体检修红（第三轮）」。

## 来源

本模块由 2026-12-06 周度进化的「体检修红」环节产出，根因是 canonical 判据
`verify_selfgrowth.py` 报红 `no real-looking key assignment in staged content`。
非第三方代码，无外部许可证依赖。
