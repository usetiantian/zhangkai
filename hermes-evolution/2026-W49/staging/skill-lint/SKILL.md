---
name: skill-prose-lint
description: |
  技能库散文体检器：找出"只有散文、没有机器检查"的铁律，以及失效的文件引用。
  借鉴 itsthecsguy/ratchet 的机制（Rust → Python 重写），落到我们的 skills/ 与 evolution/。
  触发场景：技能库体检、周度进化体检、给 skill 写完铁律后自检、"这个 skill 的规则有人执行吗"、
  "skill 里引用的脚本还在吗"。不用于改写 skill 正文（那是 authoring 的事）。
---

# skill 散文体检（skill-prose-lint）

## 解决什么问题

我们 160 个 SKILL.md 里堆满了"必须 / 禁止 / 一律 / NEVER"式铁律，
但绝大多数**没有任何机器检查**——它们只在下一次会话被读一遍。

这是 MEMORY 里「判据绿 ≠ live 生效」的近亲：**散文写了 ≠ 会执行**。

工具：`skills/methodology/skill-prose-lint/scripts/blueberry_skill_lint.py`

## 规则表

| 规则 | 含义 | 级别 |
|---|---|---|
| R102 | 散文铁律没有配套机器检查（同行无锚点 且 skill 级也无判据） | warn |
| R103 | 引用了不存在的文件 | error（仅当本 skill 自持该目录）/ warn（跨项目引用） |
| R105 | Markdown 链接失效 | error |
| R110 | frontmatter `name` 与目录名不一致 | error |
| R111 | frontmatter `name` 重复 | error |
| R113 | `description` 超长（>200 字符） | warn |
| R114 | 泄漏他人本机路径或任何凭据（token/私钥/API key） | error |

## 关键设计（都是本轮实测踩出来的，别改回去）

1. **R102 只在"真祈使位置"报**：句首 / 祈使引导词（要·得·应·需·请·切记·务必）。
   弱绝对词（不要 / 不能 / 应该）还要额外满足强祈使位置。
2. **解释性句子排除**：含 `⇒ → 所以 因此 因为` 的句子是分析不是指令。
3. **锚点按 skill 级判定**：铁律写在 SKILL.md，判据在 skill 自己的 `scripts/` 下。
   只看同行上下文会误报"没有机器检查"——实测 772→424 条。
4. **路径基准要分清**：
   - 本 skill 自持 `scripts/`/`references/` 目录 ⇒ 引用缺失 = 真硬伤（error）
   - 本 skill 没有该目录 ⇒ 指向别的项目 / 上游仓库 ⇒ warn
   - 显式写了"项目根下的…" ⇒ warn
   - 讲历史 / 反面案例 / 占位文件名 ⇒ warn
5. **性能必须 O(n)**：跨目录引用判定要一次建索引。
   第一版每次引用都全树 walk ⇒ 160 skill 跑 180s 超时 ⇒ 改成索引后 1.7s。
   判据 `test_negative_control_performance` 锁住这条（>30s 即红）。

## 用法

```bash
cd <HERMES_HOME>   # 本机 Hermes 根目录

# 全量体检（只读，绝不写生产）
python skills/methodology/skill-prose-lint/scripts/blueberry_skill_lint.py --root skills

# 出报告
python skills/methodology/skill-prose-lint/scripts/blueberry_skill_lint.py \
    --root skills --json evolution/reports/skill-lint-YYYY-Www.json \
    --md evolution/reports/skill-lint-YYYY-Www.md

# 只跑某几条规则
python skills/methodology/skill-prose-lint/scripts/blueberry_skill_lint.py --root skills --only R102,R110
```

退出码：`0` = 无 error 级发现；`1` = 有 error 级发现；`2` = 运行错误。

## 判据

```bash
cd skills/methodology/skill-prose-lint/scripts && python _prove_skill_lint.py
```

17 条判据，每条都带负向控制（关掉关键行为必须报红）。
**改规则后必须先跑判据**，判据红 ⇒ 你的改动引入回归，别放松判据去迁就代码。

## 已移除的规则（记录在案，别重新发明）

**R115 文档行数声明漂移**：借鉴 make-the-film 的 `check_line_count_sync`（README 声称 N 行 vs 实际）。
本机实测不可靠——`SKILL.md <500 行` 是**阈值**不是"自称行数"，`500` 被当成声明行数 ⇒ 误报。
中文文档里数字的用途无法从字面区分 ⇒ 与其做半对的规则，不如不做。
若要复活：必须限定在"本文件共 N 行"这类明确措辞，并写负控。

**R114 第一版把本机路径也报出来**：自己机器的绝对路径在 skill 里是正常且必要的
（agent 要用绝对路径）⇒ 26 个 error 全是噪音 ⇒ 规则等于没用。
现在只报**他人**路径 + 任何凭据。

## 与既有 lint 的分工

| 工具 | 管什么 |
|---|---|
| `skills/software-development/agent-skills-spec-compliance/scripts/skill_lint.py` | frontmatter / spec 合规（字段、命名、格式） |
| 本工具（`blueberry_skill_lint.py`） | **散文语义**（铁律有没有牙齿）+ **引用完整性** |

两者互补，都只读。

## 产物完整性（借鉴 ebti 机制）

`skills/methodology/skill-prose-lint/scripts/blueberry_artifact_manifest.py`：
canonicalize（CRLF→LF、去行尾空白）后算 SHA-256，生成可复核的产物清单。

```bash
python skills/methodology/skill-prose-lint/scripts/blueberry_artifact_manifest.py --root <目录> --out manifest.json
python skills/methodology/skill-prose-lint/scripts/blueberry_artifact_manifest.py --root <目录> --verify manifest.json
```

为什么先规范化再哈希：换行符/行尾空白差异不是实质改动，
不归一化 ⇒ 清单频繁失效 ⇒ 大家开始忽略它 ⇒ 锚就废了。

## 借鉴来源与许可证

- `itsthecsguy/ratchet`（MIT）——机制：unchecked claim / stale reference / broken link 的规则设计。
  **只借鉴规则设计，实现是本机 Python stdlib 重写，未搬用其 Rust 代码。**
- `Wangdev0/ebti`（MIT）——机制：canonicalize + SHA-256 内容锚 + 固定 schema。
  **只借鉴锚的机制，实现是本机重写。**
