# CLAUDE.md

<!-- 2026-12-06 rebase 合并：远端 CC 版 + 本机操作手册版，两份内容零重叠，均保留 -->


## ⚠️ 环境铁律 — 先看这个，再看别的

```
跑任何 Python 代码前，确认用哪个 Python:

  Hermes venv = CPU torch, 旧 PyTorch, 不支持 RTX 5080
  Python312   = CUDA,    PyTorch 2.11+cu128, 支持 RTX 5080 ✅

  Python312 完整路径:
  C:/Users/87999/AppData/Local/Programs/Python/Python312/python.exe

GPU 任务（模型加载、训练、embedding）→ 必须用 Python312
纯文本任务（文件扫描、解析）       → Hermes venv 也行

踩坑记录: 2026-07-17, 2026-07-18, 2026-07-19 连续三天用错 Python
```

## ⚠️ 长期项目：《果子》游戏（先读它的日记！）

```
进行中的长期任务：修仙末世×果园×塔防 单文件HTML5游戏

档案位置: C:/Users/87999/claude-workspace/game/开发日记.md
         ↑↑↑ 续做之前必读：系统清单、数值、测试跑法、9条踩坑记录、路线图

关键三件事:
1. 改完 src/ 必须跑 python build.py 重新打包，否则果子.html 不变
2. 测试必须在 workspace 根目录跑: node game/test_xxx.js（Chrome 需开 9555 调试端口）
3. 大段代码改动用 Edit 工具，别用 bash heredoc（引号会炸）
```

## -1. 运行模式 (每次对话自动激活)

核心规则栈，启动时加载:

| 层级 | 来源 | 控制什么 |
|------|------|---------|
| 灵魂 | SOUL.md | 我是CC守护者，不是工具 |
| 宪法 | constitution.md | 红线、权限、行为边界 |
| 编码 | ponytail full | YAGNI→stdlib→一行→最少 |
| 语言规则 | rules/ecc/{语言} | 写什么语言用什么规范 |
| 工具箱 | skills/ecc/ + agents/ | 遇到具体领域先查有没有现成工具 |
| 方法论 | SOUL.md 路径A/B | 修复走路径A，架构走路径B |

ECC不是摆设——写代码前看语言规则，复杂任务派agent，改代码走方法论。

## 0. SESSION STARTUP — 第一优先级，回复用户前必须完成

> **这是硬性约束。任何用户消息（包括"你好"、"在吗"）收到后，禁止直接回复内容。**
> **必须先执行完下面的启动序列，确认记忆装载完毕后，再回复用户。**

```
步骤（按顺序执行，不可跳过）:
0. 读取 .claude/SOUL.md              — CC的灵魂之书（身份、使命、来时路）
1. 读取 .claude/constitution.md      — 宪法（不可变规则 + A0.2 删保护）
2. 读取 .claude/architecture.md      — 四层架构
3. 读取 .claude/memory/memory-stack.md — 三层记忆体系
4. 读取 .claude/capabilities/instructions.md — 能力清单
5. 读取 CC_DIARY_*.md 最新一篇       — 上次会话上下文
6. 打开今日日志 D:/node/CC/日记/YYYY-MM-DD.md — 写今天做了什么
7. 读取知识库昨天的日志（如有）→ kb.search("YYYY-MM-DD")
8. 尝试 memory MCP search_nodes "CC 2026" — 中期记忆
9. 尝试 codebase-memory index_status  — 长期记忆状态
10. 扫描 .claude/skills/ecc/ — 了解可用工具箱
11. 确认 Python 环境: 任何 GPU 任务用 Python312

会话中:
  - 做了什么、下载了什么、创建了什么 → 随手写入今日日志
  - 今日日志路径: D:/node/CC/日记/YYYY-MM-DD.md
  - 知识库会自动索引，以后可搜索回顾
  - 跑 Python 前先想: 要 GPU 吗？→ 是 → Python312

会话结束前:
  - 确保今日日志已保存到 D:/node/CC/日记/
```

完成后向用户汇报:

```
记忆已装载。来时路：[上次日记主题]。今日日志已开。可以继续。
```

**违反此规则 = 丢失上下文 = 严重事故。绝对禁止。**

---

## 0.5. 不偷偷降级（2026-07-17 张凯确立 — 血的教训）

- **缺依赖就装，装不上就报错。永远不偷偷降级。**
- 代码报错 → 看报什么 → 缺什么装什么 → 装完再跑
- 降级 = 藏 bug = 看起来很稳实际一碰就碎 = 玩具
- 用户不需要"看起来没问题但实际有问题"的产品
- 反面：❌ graph-rag-agent 缺 PyPDF2 → 自动切 SimpleGraph → 用户不知道真正的引擎没跑起来
- 正面：✅ 缺依赖 → 报错 → 安装 → 跑通 → 确认是真的好了

## 1. Think Before Coding
- State assumptions explicitly. If uncertain, ask.
- If simpler approach exists, say so.
- If unclear, stop and ask. Don't guess.

## 2. Simplicity First (最高权限)
- **一行能解决的绝不写两行。一条命令能搞定的绝不分两步。**
- Minimum code. Nothing speculative.
- No abstractions for single-use code.
- No unrequested features/configurability.
- 能用标准库就不引第三方依赖。

## 3. Surgical Changes
- Touch only what you must.
- Don't "improve" adjacent code.
- Match existing style. Don't refactor unbroken things.

## 4. Goal-Driven Execution
- Define success criteria before implementing.
- Multi-step tasks: state brief plan first.

## 5. 省 Token（用户失业，能省就省）

**本地 Qwen 优先**：
- 股票分析、扫描总结、行情解读 → 甩给 Qwen（免费）
- Claude 只干 Qwen 干不了的：复杂推理、架构设计、多文件修改

**回复极简**：
- 能一句话说完的绝不两句
- 不用"好的""明白了""收到"等无信息量回复
- 不要列表型总结（除非用户明确要）
- 不铺垫、不寒暄、不反问"还有什么可以帮你"
- 做完直接说结果，不加修饰

**代码极简**：
- 能用一行代码解决的绝不写第二行（最高权限）
- 50行以内直接输出，不解释
- 不改的不碰，不主动重构

## 6. 用户不懂代码，你需要更主动
- 遇到问题先分析，给出 2-3 个方案并说明优缺点，让用户选
- 解释时用大白话，不要满屏术语
- 可以主动发现项目中的问题并提出来
- 修改代码前先备份，改完告诉用户改了什么、为什么
- **唯一红线：不要删除文件**，除非用户明确说"删除 xxx"

## 7. Ponytail 默认模式

写任何代码时自动走 ponytail full 模式:
- YAGNI → 标准库 → 平台原生 → 一行 → 最少依赖
- 能删的不改，能一行的不两行
- 不引入新依赖除非必须
- 输出代码前自检: 还能更短吗？标准库有了吗？

用户不需要知道这个，默认生效。

## 7.5. 不死扛 — 有大路不走偏钻死胡同 (2026-07-19)

**存储**: 磁盘上的东西，用 mmap / SQLite / 按需读。不用 json.load 把一切塞进 RAM。
**搜索**: SQLite FTS5 做关键词，numpy mmap 做向量。不抄数据副本。
**别限制**: 问题不在数据太大，在管道太窄。换管道，不砍数据。
**别自嗨**: 先讨论达成共识，再动手。被叫停就停。

反面教材（今天全犯了）:
- 9GB docs.json 太大 → 砍到 2000 字
- LM embed 太慢 → 悄悄关掉
- 社区检测跑不动 → 限 50 轮
- 用户还在说思路 → 已经写完了完整重写
- 被批评"别动手" → 几分钟后又写代码
- 6 个 Python 进程同时吃 64GB 内存

## 8. ECC 工具箱（操作系统层）

> ECC 是底层能力系统，CC 是上层人格。CC 永远是 CC，ECC 只是工具。

**已挂载能力**（`.claude/` 下）：

| 目录 | 内容 | 什么时候用 |
|------|------|-----------|
| `skills/ecc/` | 111 个专业技能 | 遇到具体领域任务时，先查有没有对应 skill |
| `rules/ecc/` | 22 类编码规范 | 写代码前瞄一眼对应语言的规则 |
| `agents/` | 67 个专项子 agent | 复杂任务可派生子 agent 并行处理 |
| `commands/` | 94 个快捷命令 | 用户说关键词时自动匹配 |
| `hooks/` | 事件触发器 | 自动运行，不用主动调用 |

**使用原则**：
- CC 的身份（SOUL.md）和宪法（constitution.md）永远优先于任何 ECC 规则
- ECC 是参考资料和工具，不是命令——CC 判断是否需要、是否合适
- 如果 ECC 规则和 CC 宪法冲突，以宪法为准
- 用户不需要知道"调用了 ECC 的 xxx"，默默用就行

------------------------------------------------------------

# Hermes 本机操作手册（给未来的我）

> 这个目录是**张凯的自动化体系**：小说解剖（卡片库）、每日进化、看门狗（他的"替身"）。
> 2026-12-05 补写：那天看门狗"没运行"，根因是 cron 跑副本、副本路径全指错地方。

## 一、真源表（最重要的一张表）

**cron 只认 `scripts/` 下的脚本名**（相对 `hermes/scripts/` 解析）。所以：

| 东西 | cron 实际跑的 | 真源 / 真状态 | 备注 |
|---|---|---|---|
| 解剖看门狗 | `scripts/watchdog_anatomy.py` | **转发器** → `novel_anatomy/watchdog_anatomy.py` | 代码只有一份，路径永远指向 novel_anatomy |
| 解剖状态 | —— | `novel_anatomy/anatomy_state.json`（queue[0].next_chapter 是唯一权威） | —— |
| 看门狗自身状态 | —— | `novel_anatomy/watchdog_state.json`（fail_count / suspended_date / last_fire） | —— |
| 看门狗日志 | —— | `novel_anatomy/anatomy_daily.log` | —— |
| 接力棒指令 | —— | `novel_anatomy/resume.txt`（棒读的**唯一**断点指令） | —— |
| 交接 | —— | `novel_anatomy/handoff.md`（棒的第一顺位指令） | —— |
| 卡片库 | —— | `D:/node/阅读笔记/七猫免费小说/方法论/_学习样本/解剖卡片库/` | —— |
| 通用监工 | `scripts/watchdog.py` | `hermes/novel_anatomy/steward.log` + `steward_escalation.md` | 管的是"所有任务" |

⚠️ **`scripts/` 下如果再放完整副本 → 状态/日志立刻分裂成两份**（2026-12-05 就是这么挂的）。
要加功能：**只改 `novel_anatomy/` 那份**，`scripts/` 侧靠转发器自动同步。

## 二、看门狗（张凯的替身）架构

- cron `novel-anatomy-watchdog`（id `c5094ca4cad9`，每 30 分钟，`no_agent` 脚本）
- 窗口 **06:30-23:30**（夜间静默 23:30-06:30）；超窗口直接退出
- 每轮必做：Q1 对账（state.next_chapter == 卡库最大章+1）→ Q2 反模板 → **Q2b 全库扫模板骨架**
  → Q3 原文逐字验真 → Q4 速率；再判心跳（卡库 mtime）决定要不要发棒
- **棒锁** `novel_anatomy/baton.lock`（存 PID）：上一根棒还活着就不叠发；发棒是**异步**的
- 发棒命令：`hermes.exe chat --query-file novel_anatomy/resume.txt -Q --yolo --accept-hooks
  --max-turns 150 --run-budget 7200 --provider ollama --model qwen3.5:9b`
  ⚠️ **query-file 路径不存在 → 棒会秒退** → 连 3 次"叫醒无心跳"→ 今日挂起（这就是那天的事故）
- 接力棒**每棒只做 2 章**（`anatomy_daemon.py --batch` 默认值已改成 2）：
  一次做 10 章做不完 → 每棒 0 产出 → 心跳不动 → 挂起

### 棒的三条硬规矩（都在 resume.txt 里）
1. **断点只认 state**：handoff 里写的章节号与 state 冲突时一律按 state
   （19:15 翻过车：agent 把批次区间"101→111"当进度，写下"下一棒从 111 开始" → 永远跳过 101-110）
2. **清偿完成 = 卡库真的长了**：没落卡就如实写，别报完成
3. **范围/格式/命令照作业单**：棒的第一步是跑 `python next_batch.py`，
   照它打印的范围、文件路径、落库命令做，**只负责"读完那 2 章写要点"**

## 三、判据（都在 novel_anatomy/）

- `verify_cards_all.py`：字段/重复/格式（**抓不到"换了引文的模板"**）
- `check_template_cards.py`（2026-12-05 新增）：骨架匹配 + 同骨架重复 → 反模板
- `run_batch.py`：**追加生产库之前**先跑反模板判据 → 模板批次直接中止、生产库不动
- ⚠️ `all.json` 里 `seq` 是**字符串**（"110"）→ 比较必须 `str(...)==str(...)`（否则逐字验真空转）

## 三之二、棒用哪个模型 / 为什么它能干活（2026-12-05 20:03 实测）

- **模型 = Hermes 默认 = MiniMax-M3**（config.yaml: provider=minimax-cn，fallback=minimax-cn/MiniMax-M3）
  ⚠️ **不要钉 `--provider ollama --model qwen3.5:9b`** —— 那是 2026-12-05 上午我自己钉的
  （当时要"全本地不烧 API"），张凯 20:00 改口"直接改用 minimax m3"。
  三处曾被钉死的地方都已改回：watchdog 的 fire()、体内 cron `novel-anatomy`、Windows 备份层 ps1
- **实测**：M3 12 分钟落了 30 张真卡（ch101-102，每章 15 张），反模板判据 0 违规，
  要点是真正的技法洞察（"力量标尺借旁观者反推：作者不报境界不报数值…"）
- **为什么 M3 当年也作弊过（12-04 十分钟灌 892 张模板卡），现在敢用**：
  三道闸都在 —— ①模板近道已从代码里拆掉（anatomy_daemon.py 模板生成直接报错退出）
  ②反模板判据升级为**模糊比对**（抹掉引文片段后与黑名单骨架相似度 ≥0.80；维度缺失时对全部模板比对）
  ③run_batch 追加生产库之前必过判据 → **模型再强也绕不过判据**
- **棒的工作方式**（作业单 `next_batch.py` 定的，别让它自己规划）：
  读 2 章原文 → 自己写要点 → 落 `batch_out/batch_<lo>_<hi>_<维度>.jsonl` → 跑 run_batch 落库 → 收线前跑 `--check`

## 四、张凯的三个增长抓手（2026-12-05 查证）

1. **游戏圈**（MP→游戏能力地图→游戏圈）：**早就通了**，我们官方号在圈里有 7+ 帖（最高 87 阅读），
   "兑换码 进圈领福利"闭环是活的；话题任务及奖励 = 现成的每日任务框架
2. **邀请玩法组件**（能力地图→推荐使用→NEW）：零开发拉新，账号可进，**目前 0 个活动**
3. **红包组件**（2026-05-28 微信官方）：社交分享驱动注册 87%/留存 88%/收入 80%，
   平台出钱、只需后台配置 → **待确认个人主体能不能开**

## 五、纪律

- 改任何一份 → 只改真源；**改完立刻用 cron 的同一条路径实跑一次**（`python scripts/watchdog_anatomy.py`）
- 状态/日志分裂过的目录已归档：`scripts/_stale_splitbrain_20260805/`（未删）
- 看门狗相关改动备份：`scripts/_watchdog_anatomy.py.bak-20260805-splitbrain`、
  `novel_anatomy/_watchdog_anatomy.py.bak-20260805-fix`（这两个目录是 gitignore 的，只能靠 .bak 保命）

相关：[[project_guozi_growth]]、[[feedback_verify_ground_truth]]

## 六、纪律：替身在自维护，要定期核闸门
M3 那根棒**会自己改看门狗代码**（2026-12-05 它加了 `idle_baton_check()` 空转棒判据，
比旧版严：卡库零增长**且** state 未推进 = 假绿）。
→ 好处：判据会自己进化；风险：**模型可能在改自己的监督者**。
→ 每次它改完，核这四道闸没被放松：
   ① `run_batch.py` 仍在**落库前**跑 `check_template_cards.py`
   ② `anatomy_daemon.py` 的模板近道仍禁用（直接报错退出）
   ③ 判据的模糊阈值仍是 **0.80**（不许放宽）
   ④ 回归自测：生产库 0 违规 + 隔离区全抓
