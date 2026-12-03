# skill 散文体检报告（blueberry_skill_lint）

- 扫描根：`skills`
- skill 数：161　发现：error 0 / warn 517 / info 0
- 按规则：{'R102': 424, 'R113': 59, 'R103': 34}

## ai-drama-finetune-pipeline（2）
- **R102** L123 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 修真阶段名严格(不要 AI 写"炼气期"写成"炼气者")
- **R102** L126 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 不能转世/不能水字数

## autonomous-ai-agents/hermes-agent（11）
- **R102** L29 — 散文铁律「do not」没有配套的机器检查
  > **This skill is a hub.** The body covers identity, quick start, spawning/orchestration, and hard invariants. Everything else lives in reference files — **load t
- **R102** L35 — 散文铁律「do not」没有配套的机器检查
  > This skill is a concise operating guide, not the complete source of truth for every Hermes feature. If a Hermes feature, command, or setting is not mentioned he
- **R102** L43 — 散文铁律「never」没有配套的机器检查
  > Never answer "Hermes can't do that" from memory. Hermes ships far more than this skill body describes, and the index exists so a negative answer is always check
- **R102** L85 — 散文铁律「never」没有配套的机器检查
  > Profiles use `                          ` with the same layout. When a profile is active, resolve the real home from `            ` — never hardcode `         `
- **R102** L120 — 散文铁律「never」没有配套的机器检查
  > Two theming rules that hold even without loading the reference: **you apply skins yourself** (`                                     ` — every surface repaints l
- **R102** L120 — 散文铁律「don't」没有配套的机器检查
  > Two theming rules that hold even without loading the reference: **you apply skins yourself** (`                                     ` — every surface repaints l
- **R102** L210 — 散文铁律「never」没有配套的机器检查
  > ## Hard Invariants (never violate, regardless of what you loaded)
- **R102** L212 — 散文铁律「don't」没有配套的机器检查
  > - **Never break prompt caching** — don't change past context, toolsets, or the system prompt mid-conversation. The only exception is context compression.
- **R102** L213 — 散文铁律「never」没有配套的机器检查
  > - **Message role alternation** — never two assistant or two user messages in a row; only `    ` results can repeat.
- **R102** L213 — 散文铁律「only」没有配套的机器检查
  > - **Message role alternation** — never two assistant or two user messages in a row; only `    ` results can repeat.
- **R102** L214 — 散文铁律「never」没有配套的机器检查
  > - **Secrets in `    `, settings in `           `** — never tell a user to put a non-credential setting in `    `.

## autonomous-ai-agents/merge-reconciler（3）
- **R102** L28 — 散文铁律「should」没有配套的机器检查
  > neither original agent should self-adjudicate.
- **R102** L66 — 散文铁律「never」没有配套的机器检查
  > Impartiality contract: never favor the side that spawned you; touch ONLY
- **R102** L129 — 散文铁律「never」没有配套的机器检查
  > answer you picked so a human can veto it — never bury a design call.

## autoswarm（1）
- **R113** L1 — description 长度 393 > 200（索引里会被截断）

## blueberry-reporting-style（7）
- **R102** L27 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > | "关于开机慢,我认为……从以下 5 个维度分析……" | "启动项太多,不是硬盘坏。最重的 5 个:NVIDIA 7s + Defender 2s + 微信 3s + OMEN 3s + TiWorker 4s。要不要优化?" |
- **R102** L53 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 3. **边界**：样本量够不够支撑结论。样本不足就明写「样本只有 X 章，够确认没有机械门禁问题，长篇真实水准还看不出来」，不要用「完全没有」「绝对没问题」这种绝对词
- **R102** L59 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **场景**: 老板说"装对自己有用的东西"。蓝莓汇报"已扫描 D 盘、看到 3 个候选、待安装"。老板原话: **"有没用的你才给我装啊，有用的你有没有下载安装啊"** + **"你找的这些都只是和我汇报一下而已吗"** + **"现在情况是你每天监控汇报分析，就没有下一步动作了"** + **"你是有思想的，你自己
- **R102** L95 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **给老板方向性信息 + 选项,让他拍板;不要把决策细节推回老板。**
- **R102** L135 — 散文铁律「不许」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 不许用「基本完成」「全部对齐」「基本写完了」这类收工暗示词；**同一段里如果列了未通过的项，总结句就不能写成全绿**。老板看到「基本完成」会以为可以关机/结项，看到的是「还差 36 字没补」才能判断要不要再等一轮。
- **R102** L135 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 不许用「基本完成」「全部对齐」「基本写完了」这类收工暗示词；**同一段里如果列了未通过的项，总结句就不能写成全绿**。老板看到「基本完成」会以为可以关机/结项，看到的是「还差 36 字没补」才能判断要不要再等一轮。
- **R103** L143 — 引用了不存在的文件：scripts/check_chapter_hooks.py（本 skill 无该目录，未计入 error
  > | 「大概写完了，明天继续。」 | 「已写完第1—11章（钩子+承接全绿）。第12章写到 2164 字待补。下一步：补第12章→跑 `python scripts/check_chapter_hooks.py 正文 --verbose`。」 |

## browser-cdp（1）
- **R113** L1 — description 长度 389 > 200（索引里会被截断）

## chapter-sequential-read（2）
- **R102** L113 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **推翻前一轮裁定时**，必须列出该轮的**全部批量替换**并逐条回滚，否则旧改残留在正文里，下一轮又会被当成待修项重犯。
- **R102** L167 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **引号配平必须逐章做，不能只做全篇总数。** 全篇偶数而单章奇数是常态（缺一个闭引号在

## codebase-memory（4）
- **R102** L25 — 散文铁律「never」没有配套的机器检查
  > 1. `             ` — pick the project whose `         ` contains your working directory; pass its `    ` (or the absolute directory itself) as `       `, never 
- **R102** L36 — 散文铁律「never」没有配套的机器检查
  > - **Scout (Tier 1):** fast positive lookup with few graph calls and targeted source checks. Treat results as provisional; never make absence, exhaustive, dead-c
- **R102** L44 — 散文铁律「do not」没有配套的机器检查
  > - Runtimes such as Hermes isolate child context: put those graph findings in the `       ` argument to `             `; do not assume the child inherits MCP acc
- **R113** L1 — description 长度 452 > 200（索引里会被截断）

## creative/blueberry-15min-pipeline（6）
- **R102** L3 — 散文铁律「don't」没有配套的机器检查
  > description: 老板授权做完整短剧时用。15镜头+H3+ffmpeg。Use when 老板明确授权做一部完整短剧。Don't use when 只是调 ComfyUI 节点参数或修插件显示（用 comfyui / comfyui-plugin-display-debug），或只是写剧本分镜（用 story 
- **R102** L69 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - **解决**: 必须用户显式确认才能继续；不能自动绕过
- **R102** L69 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - **解决**: 必须用户显式确认才能继续；不能自动绕过
- **R102** L75 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - **解决**: 每个 prompt 前必须 `                              ` 杀掉 ComfyUI + 清 __pycache__ + 重启
- **R103** L15 — 引用了不存在的文件：examples/workflows/t2va.json（本 skill 无该目录，未计入 error
  > - 832×480 (官方 examples/workflows/t2va.json 默认) = 唯一稳定分辨率
- **R103** L240 — 引用了不存在的文件：scripts/cut.py（本 skill 无该目录，未计入 error
  > python scripts/cut.py "D:/node/蓝莓/refs/bilibili/test_BV1vJ3s6dE17.mp4" \

## creative/comfyui-asset-gen（3）
- **R102** L97 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 新素材走既有脚本的类别参数，不要新写一套 prompt 拼接器。
- **R102** L137 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 必须归零（脚本 `       ` 里删，跑完再实测一次数量）。
- **R103** L96 — 引用了不存在的文件：tools/prep_assets.py（本 skill 无该目录，未计入 error
  > 《妖刀录》`game_yaodao/tools/gen_art.py`（分批出图）+ `tools/prep_assets.py`（出图后统一缩放/转格式/抠图）。

## creative/genre-baseline-tiering（5）
- **R102** L16 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 3. **区间用基准书全集 min/max + 余量**，不要用 p10/p90。样本量小（<50章）时 p10/p90 太紧，基准书自己会掉出区间。
- **R102** L28 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 5. **必须跑负控**：造 3 个坏样本（长段堆叠 / 纯对白堆叠 / 极碎段），检查器必须全红。负控不红 = 恒绿 = 没看门
- **R102** L29 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 6. **必须跑正控**：基准书全集必须全绿。不绿就回去调余量或剔除坏数据，不许改基准书来迁就区间
- **R102** L29 — 散文铁律「不许」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 6. **必须跑正控**：基准书全集必须全绿。不绿就回去调余量或剔除坏数据，不许改基准书来迁就区间
- **R102** L55 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 番茄付费墙：第13章后只返回 100-150 字片段，会污染 min/max，必须按汉字数过滤

## creative/humanizer（4）
- **R102** L40 — 散文铁律「always」没有配套的机器检查
  > Always show the rewrite to the user. For file edits, show a diff or the changed section instead of silently overwriting.
- **R102** L66 — 散文铁律「do not」没有配套的机器检查
  > 2. **Match their voice in the rewrite.** Removing AI patterns is only half of it; swap in patterns from the sample as well. If they write short sentences, do no
- **R102** L151 — 散文铁律「must」没有配套的机器检查
  > **Words to watch:** boasts a, vibrant, rich (figurative), profound, enhancing its, showcasing, exemplifies, commitment to, natural beauty, nestled, in the heart
- **R102** L492 — 散文铁律「must」没有配套的机器检查
  > > The codebase is a garden we must tend, pruning dead branches and planting seeds of innovation so the whole ecosystem can flourish. In other words, delete unus

## creative/marketing-asset-visual-qa（6）
- **R102** L29 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 1. **生成完必须自己看**：`              ` 看成品或接触印相，没看过 = 没做完。
- **R102** L32 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 4. **改了要复验**：修完重新出图、重新拼印相、重新看，不能"改了就交"。
- **R102** L46 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - **修完必须重新生成 + 重新拼印相 + 再看一遍**，不能只改源码就交。
- **R102** L46 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - **修完必须重新生成 + 重新拼印相 + 再看一遍**，不能只改源码就交。
- **R102** L55 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > | 4 | **文字压亮部脸** | 海报副标题横穿人物面部，白字糊在皮肤上 | 文字加**暗底条**（矩形 scrim），不要裸压 |
- **R102** L69 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 落地页的品牌色直接从 `            ` 的 `       ` 里抄，不要另配色

## creative/modern-male-system-novel（28）
- **R102** L30 — 散文铁律「不可」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > ## 一、已拍板的核心设定（不可擅改）
- **R102** L40 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > | 世界 | **平行世界，不能体现中国**；社会结构类似但制度与地貌全部架空 |
- **R102** L63 — 散文铁律「禁止」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **禁止**为了过门禁把修辞、情绪出口全归零（那是零特征中性文本，不是活人味）。
- **R102** L167 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > ## 七、必须专业处理的坑
- **R102** L172 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 老板若坚持死罪，必须放进「平行世界明确立法、不映射现实」的框里。
- **R102** L174 — 散文铁律「不可」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **解法**：用「命籍」制度（血脉/灵根/功勋等级刻在碑上，不可伪造）；富人百倍价按**命籍品阶**（资源占用多、赔得起），
- **R102** L179 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 平行世界要**另起一套法**，不能照搬。
- **R102** L204 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **已拍板（不要再问）**：主角姓名 = **沈叙川**（原型素材 ≠ 小说姓名，姓名只认老板单独拍板）；
- **R102** L208 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 8 位继承者 = 缘簿上八条最重的缘的另一端；首战 = 建筑欠薪；世界 = 平行世界（不能体现现实中国）；
- **R102** L219 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 写完 **前三章一次性给老板验收声音**，方向不对只损失3章；不要写10章再给。
- **R102** L221 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 制度线是分量不是活命手段，**不能只做制度不做爽点**。
- **R102** L233 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - **skill 副本 ≠ 事实源，改设定后必须回头同步 skill。** 本 skill 里的**境界名 / 货币名 / 栏目数 /
- **R102** L238 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > `    ` / `   ` 的片段，盲替换短词会把兄弟术语改坏。改完必须搜一遍确认没误伤。
- **R102** L240 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - **改名字/定名字要扫全同步面，不能只改人物档案**。一个名字最少要碰五处：
- **R102** L247 — 散文铁律「不许」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 不许只当「需要被救的人」标签。没有纪律的角色会在长篇里退化成一个功能标签。
- **R102** L266 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 道观版的**卷/单元边界与章号以项目 `             ` 为准**（不要抄进 skill，抄了就变废稿）；
- **R102** L296 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - **道观版章末按大纲「落点」字段的字面写，落点与钩子分两层**：落点是动作（“电话响了”）就写成动作发生，不能拿等价信息（“系统自动弹出一条提醒”）顶替；动作之后再补钩子信息（“七十三份原件经手人”）。只给信息不给动作＝偏离落点，只给动作不给信息＝无钩子。
- **R102** L301 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **子集合计 ≠ 全集合计**（第41章五张欠条合计 ≠ 三十七人总额），引用时必须说清是哪个集合的数。
- **R102** L305 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **先 grep 一次货币关键词**，不要逐章回读旧章。现实余额在章内自洽即可；只有与旧章**冲突**时才回改旧章。
- **R102** L311 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 不要在新章里编一段“其实他调走过”去圆。修法与扫描脚本见 skill `                          `
- **R102** L333 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 改表加列时逐行补占位，改完必须验「表头列数 == 每行列数」。**空三栏即废章，连续三章收益栏为空即违规**。「本缘」栏空 = 脱离主线 = 删；
- **R102** L360 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 且金手指要「立刻能用」。检测—返工—签证—审批线只能当引火，不能当前三章主轴。
- **R102** L392 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 老板口头偶有笔误（出现过「安厚」），**遇到姓名疑点挂起问他，不要自行改名、也不要自行沿用旧值**。
- **R103** L280 — 引用了不存在的文件：scripts/check_chapter_hooks.py（本 skill 无该目录，未计入 error
  > （`python scripts/check_chapter_hooks.py 正文 --verbose`），单章审计器入参是**文件路径**。
- **R103** L294 — 引用了不存在的文件：scripts/check_vol2_outline.py（本 skill 无该目录，未计入 error
  > - **道观版新卷（卷二及以后）的校验器判据必须本地持有别名表**：`scripts/check_vol2_outline.py` 用的是本卷 ALIAS 的**本地** hit()，不要改回 cco.hit()——cco.hit() 读的是卷一模块级全局 ALIAS，拿旧表判新卷就是**不报错的假绿**（命中与不命中
- **R103** L317 — 引用了不存在的文件：scripts/build_vol2_tables.py（本 skill 无该目录，未计入 error
  > - **道观版正文里的超自然代价改动 ⇒ 结算层四处同步**（SPEC → 重跑生成 → 余额链断言 → 大纲对齐 → 回改计划文件里写死的余额）：正文扣了 12,000 天眼代价而 `scripts/build_vol2_tables.py` 的 SPEC 仍记 0 时，**余额链断言照样通过**（链自洽地错），表与
- **R103** L345 — 引用了不存在的文件：scripts/check_merit_balance.py（本 skill 无该目录，未计入 error
  > 项目里现有的 `scripts/check_merit_balance.py` 是手写版（自带一套解析器），
- **R103** L369 — 引用了不存在的文件：scripts/run_all_checks.py（本 skill 无该目录，未计入 error
  > - **交稿前 canonical 命令**：`python scripts/run_all_checks.py`（项目内单入口，

## creative/novel-trend-analysis（1）
- **R113** L1 — description 长度 296 > 200（索引里会被截断）

## creative/pretext（6）
- **R102** L36 — 散文铁律「don't」没有配套的机器检查
  > Don't use for:
- **R102** L49 — 散文铁律「never」没有配套的机器检查
  > - **Real source/text, not lorem ipsum.** The corpus should mean something. Short manifestos, poetry, real source code, a found text, the library's own README — 
- **R102** L136 — 散文铁律「don't」没有配套的机器检查
  > The community corpus (see `                      `) clusters into a handful of strong patterns. Pick one and riff — don't invent a new category unless asked.
- **R102** L158 — 散文铁律「don't」没有配套的机器检查
  > 4. **Tune the aesthetic** — font, palette, composition, interaction. This is the work; don't skip it.
- **R102** L170 — 散文铁律「never」没有配套的机器检查
  > - On resize, only rerun `        ` / `                 ` — never re-prepare.
- **R102** L170 — 散文铁律「only」没有配套的机器检查
  > - On resize, only rerun `        ` / `                 ` — never re-prepare.

## creative/script-to-novel-adaptation（1）
- **R103** L123 — 引用了不存在的文件：scripts/check_chapter_hooks.py　叙述性/占位引用），未计入 error
  > - **承接/钩子检查必须整目录跑**：这类检查器的入参是**正文目录**（项目根下的 `python scripts/check_chapter_hooks.py 正文 --verbose`；skill 自带的 `scripts/run_dual_check.py` 会自动去项目根 `scripts/` 找它并一起跑

## creative/sketch（11）
- **R102** L49 — 散文铁律「never」没有配套的机器检查
  > ### 2. Variants (2-3, never 1, rarely 4+)
- **R102** L175 — 散文铁律「don't」没有配套的机器检查
  > Don't over-tokenize a throwaway sketch — three colors and one font is usually enough.
- **R102** L192 — 散文铁律「never」没有配套的机器检查
  > - **Unsketched screens** — referenced but never explored
- **R102** L237 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 导出后必须验一下是不是真的可编辑，别只信文件大小：
- **R103** L230 — 引用了不存在的文件：scripts/export_pptx.js（本 skill 无该目录，未计入 error
  > node scripts/export_pptx.js <input.html> <output.pptx>   # 具体参数见 README
- **R103** L282 — 引用了不存在的文件：scripts/lint.mjs（本 skill 无该目录，未计入 error
  > | 静态规则 lint | ✅ `sloplint.mjs` | ✅ `scripts/lint.mjs` |
- **R103** L283 — 引用了不存在的文件：scripts/inspect.mjs（本 skill 无该目录，未计入 error
  > | **真浏览器渲染体检** | ❌ | ✅ `scripts/inspect.mjs`（起浏览器量真实盒模型/换行/动效） |
- **R103** L284 — 引用了不存在的文件：scripts/draw.mjs（本 skill 无该目录，未计入 error
  > | **出图（design sheet）** | ❌ | ✅ `scripts/draw.mjs`（按赛道出一整套设计方向） |
- **R103** L294 — 引用了不存在的文件：scripts/lint.mjs（本 skill 无该目录，未计入 error
  > node scripts/lint.mjs <file.html>                    # 静态 lint
- **R103** L295 — 引用了不存在的文件：scripts/inspect.mjs（本 skill 无该目录，未计入 error
  > node scripts/inspect.mjs <file.html> --out <dir> --widths 1440,390   # 浏览器体检
- **R103** L296 — 引用了不存在的文件：scripts/draw.mjs（本 skill 无该目录，未计入 error
  > node scripts/draw.mjs --sector saas                  # 生成设计方向

## creative/urban-system-fortune-opening（5）
- **R102** L46 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - **钱的刻度只升不降**：任何一章出现的钱，不能低于上一章出现过的最大数（除非明写"花掉了"）
- **R102** L51 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **章首**：前 300 字内出现系统任务卡；第一章内必须开眼一次。
- **R102** L53 — 散文铁律「禁止」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **禁止**：门开、电话响、被打断、摘要式钩子、章末预告。
- **R102** L54 — 散文铁律「禁止」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **禁止**：下一章首句机械复述上一章末动作（下一章首句应跳到新时空或新压力）。
- **R102** L76 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 3. **账目写太细**：读者要"钱怎么要回来 + 怎么斗智"，不要逐项算账。**账目只给结论**

## creative/wx-miniapp-release-prep（17）
- **R102** L10 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 后台登记名 = 唯一真源。**不要在源码里散写名字**：
- **R102** L15 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - `                   ` 的 description 用 **正则幂等重写**，不要用占位符（占位符第二次构建就没了）
- **R102** L39 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 空值 = 回退模拟广告，**不能提审**
- **R102** L50 — 散文铁律「只能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - `   ` 下那份是**构建产物**，只能写不能读
- **R102** L90 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 必须 `                                                 `，否则 Node 走 IPv6
- **R102** L92 — 散文铁律「绝不」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 私钥只查存在性/大小/可读性，**绝不读取、打印、复制内容**
- **R102** L107 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 模拟器跨进程 storage **不落盘**（强杀进程必丢），不能据此判产品持久化成败
- **R102** L110 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > ## 单机定位：不要引入云端依赖
- **R102** L230 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > ### 改完文件 ≠ 宿主重新读：必须清缓存 + 重启
- **R102** L235 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - **必须重启 IDE**（进程内缓存只有重启能失效）
- **R102** L243 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 3. 画面/行为正常（截图 + 数值在推进，不能是"静默不报错但也没跑"）
- **R102** L260 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **用 glob 自动收录**（如 `          ` / `           ` / `             `），不要手维护清单（手维护必然漏）。
- **R103** L85 — 引用了不存在的文件：tools/wx_ci.js（本 skill 无该目录，未计入 error
  > node tools/wx_ci.js preview
- **R103** L86 — 引用了不存在的文件：tools/wx_ci.js（本 skill 无该目录，未计入 error
  > node tools/wx_ci.js upload 1.0.0 "备注"
- **R103** L139 — 引用了不存在的文件：tools/restart_devtools_cdp.ps1（本 skill 无该目录，未计入 error
  > 2. **重启开发者工具**（`tools/restart_devtools_cdp.ps1`）——只构建不重启，页面上下文仍可能重建
- **R103** L140 — 引用了不存在的文件：tools/_verify_all.js（本 skill 无该目录，未计入 error
  > 3. 再跑 CDP 回归脚本（`tools/_verify_all.js` 等）
- **R103** L280 — 引用了不存在的文件：tools/_verify_all.js（本 skill 无该目录，未计入 error
  > 5. 6 个游戏能真实进入（`tools/_verify_all.js` → `ERRS: []`）

## creative/wx-minigame-cold-start（4）
- **R102** L29 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **找不到证据就写「未确认上线」**，不要按已上线规划。
- **R102** L30 — 散文铁律「只能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 2. **不承诺流量规模/ROI。** 没拿到后台访问量、素材点击率、留存数据前，只能给
- **R102** L31 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 「承接能力是否就绪 + 执行顺序」，不能给「能带来 X 人」。
- **R102** L54 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 要精确区分每个帖子/视频，必须让老板生成带参数的 **URL Link / Scheme**；

## data-science/jupyter-live-kernel（3）
- **R102** L129 — 散文铁律「only」没有配套的机器检查
  > Only use when the user asks for a clean verification or you need to confirm
- **R102** L145 — 散文铁律「always」没有配套的机器检查
  > 3. **--compact flag saves significant tokens** — always use it. JSON output can
- **R102** L148 — 散文铁律「don't」没有配套的机器检查
  > 4. **For pure REPL use**, create a scratch.ipynb and don't bother with cell editing.

## diagnostics/hermes-desktop-runtime-verification（4）
- **R102** L17 — 散文铁律「must」没有配套的机器检查
  > - A desktop UI control (composer button, busy/steer state, window layout) must
- **R102** L100 — 散文铁律「always」没有配套的机器检查
  > Always restore the original afterwards, and `      ` the own properties you
- **R102** L125 — 散文铁律「do not」没有配套的机器检查
  > in the same session — do not read a single red run as a product defect):
- **R102** L155 — 散文铁律「never」没有配套的机器检查
  > Call it **ad-hoc runtime verification**, never "suite green". State the script

## engineering/minidom-layout-traps（22）
- **R102** L302 — 散文铁律「不可」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 可用：`           `（菜单导航、点「普通编译」有效）。**`         ` 在本机被拦（返回 0）**，不可用。
- **R102** L324 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **遮罩判定必须同源两帧定量比亮度，不能靠单帧肉眼**。
- **R102** L347 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > `           ` 不能省：图片是**异步**加载的，加载完成时那一帧早已画完，没有重绘请求就永远看不到图。
- **R102** L370 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > ## 28. 长列表验收：必须驱动滚动 + 全量计数，不许只看顶部
- **R102** L370 — 散文铁律「不许」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > ## 28. 长列表验收：必须驱动滚动 + 全量计数，不许只看顶部
- **R102** L387 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 3. **真实进入目标页**（CDP 真的点进去），不要只测默认首页
- **R102** L425 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **(b) 恢复基准必须推进"已结算周期"，不能重置到当前时刻。**
- **R102** L450 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **(a) 构建开关的参数判断用子串匹配整串 argv，不要用列表成员匹配。**
- **R102** L467 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **(d) 真机/模拟器验收走真实事件链，不要用系统级合成点击下结论。**
- **R102** L489 — 散文铁律「不许」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 对照数据源全量 id 清单逐项核对，缺一项就**失败退出**，不许静默少图。
- **R102** L494 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 单文件构建里数**内联资源清单**里是否含本次新增的资源（不能只看 H5 页面能显示）。
- **R102** L495 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 微信端资源还要**显式收录进 `         `**（不能指望 H5 资源表自动带过去）。
- **R102** L509 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 直接改存档只能验证**消费链**，不能验证**入口**。
- **R102** L540 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **(g) 换装后必须主动刷新界面。**
- **R102** L629 — 散文铁律「不可」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 微信端可靠标志：**`                             `**（`      ` 不可靠，进了游戏仍是 `        `）。
- **R102** L762 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **点 canvas 按钮要读命中区坐标，不要从截图里目测**：真实可点中心存在状态对象里（如 `                    `）。
- **R102** L770 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 不能只看 `       `：`    ` 只证明脚本跑完了，不证明它写了你以为的那个文件。
- **R103** L206 — 引用了不存在的文件：tools/check_combo_selectors.js（本 skill 无该目录，未计入 error
  > node tools/check_combo_selectors.js            # 静态：父键在 wx/adapter.js / src/*.js 里是否存在
- **R103** L207 — 引用了不存在的文件：tools/check_combo_selectors.js（本 skill 无该目录，未计入 error
  > node tools/check_combo_selectors.js --runtime  # 叠加：查 DevTools 运行时 DOM 的真实命中数
- **R103** L209 — 引用了不存在的文件：tools/_cdpr.js（本 skill 无该目录，未计入 error
  > - 运行时模式复用 `tools/_cdpr.js` 的 CDP 通道（Node 内置 `WebSocket`，**不要引入 ws 依赖**）。
- **R103** L593 — 引用了不存在的文件：tools/wxreal.js（本 skill 无该目录，未计入 error
  > 修法：扫 `1..300`（`tools/wxreal.js` 已改）。
- **R103** L600 — 引用了不存在的文件：tools/wxreal.js（本 skill 无该目录，未计入 error
  > 探针封装 `ev(expr)`（`tools/wxreal.js`）**只收一个参数** ⇒ 要传值必须**拼进表达式字符串**。

## engineering/verification-target-integrity（15）
- **R102** L62 — 散文铁律「永远」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > ## R1.5（永远）Windows 上「父进程 PATH 才是真相」
- **R102** L110 — 散文铁律「永远」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > ## R2（永远）观测通道本身要交叉验证
- **R102** L119 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 必须读 `              ` 区分，**不能只看 handle 是不是 NULL**。
- **R102** L119 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 必须读 `              ` 区分，**不能只看 handle 是不是 NULL**。
- **R102** L124 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **纪律**：任何"进程 X 不存在/已死"的结论，必须有**两种独立方法**交叉验证。
- **R102** L126 — 散文铁律「永远」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > ## R3（永远）"需要重启/需要修复"可能早就被自动完成了
- **R102** L141 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 判定条件不能只是**状态**，必须是**状态 + 新鲜度**。
- **R102** L153 — 散文铁律「永远」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > ### R3.6（永远）守护者脚本的入口文件名必须稳定 + 缺失即报
- **R102** L169 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 查**历史失败日志**（同 case 的历次记录），不要凭印象
- **R102** L170 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 归因要看**失败原因**，不能只看红/绿：同一个 case 不同次失败原因可能不同
- **R102** L185 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > ## R5（永远）宣称「可恢复」之前必须真演练一次
- **R102** L185 — 散文铁律「永远」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > ## R5（永远）宣称「可恢复」之前必须真演练一次
- **R102** L262 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - **入口脚本**同理：放长期目录，不要放 scratch/Temp（24h idle 被 prune 吃掉，
- **R102** L297 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - **自愈块"先还原再校验"**：会把脏备份固化，且失败时备份已删；必须先校验后还原（R6.5）
- **R102** L297 — 散文铁律「必须先」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - **自愈块"先还原再校验"**：会把脏备份固化，且失败时备份已删；必须先校验后还原（R6.5）

## github/github-code-review（1）
- **R102** L479 — 散文铁律「only」没有配套的机器检查
  > - **Approve** — no critical or warning-level issues, only minor suggestions or all clear

## github/github-issue-to-pr（2）
- **R102** L24 — 散文铁律「don't」没有配套的机器检查
  > Don't use for: reviewing an existing PR, or answering a code question with no requested change.
- **R102** L54 — 散文铁律「do not」没有配套的机器检查
  > Run the formatter, lint, typecheck, and the repo's canonical test entrypoint on affected areas; use `                      ` on the diff. Then push and open the

## github/github-repo-management（1）
- **R102** L515 — 散文铁律「never」没有配套的机器检查
  > - Stage explicit paths; never `          ` in a repo that may hold secrets, large blobs, or unrelated working-tree files.

## golang/golang-benchmark（2）
- **R102** L188 — 散文铁律「don't」没有配套的机器检查
  > - **[Diagnostic Tools](./references/tools.md)** — Quick reference for ancillary tools: fieldalignment (struct padding waste), GODEBUG (runtime logging flags), f
- **R113** L1 — description 长度 629 > 200（索引里会被截断）

## golang/golang-cli（3）
- **R102** L114 — 散文铁律「must」没有配套的机器检查
  > | `                       `   | Exactly n args, must be in ValidArgs |
- **R102** L168 — 散文铁律「never」没有配套的机器检查
  > - **stdout vs stderr**: NEVER write diagnostic output to stdout — stdout is for program output (pipeable), stderr for logs/errors/diagnostics
- **R113** L1 — description 长度 588 > 200（索引里会被截断）

## golang/golang-code-style（7）
- **R102** L53 — 散文铁律「should」没有配套的机器检查
  > SHOULD use `  ` for non-zero values, `   ` for zero-value initialization. The form signals intent: `   ` means "this starts at zero."
- **R102** L63 — 散文铁律「never」没有配套的机器检查
  > Slices and maps MUST be initialized explicitly, never nil. Nil maps panic on write; nil slices serialize to `    ` in JSON (vs `  ` for empty slices), surprisin
- **R102** L72 — 散文铁律「do not」没有配套的机器检查
  > Do not preallocate speculatively — `                  ` wastes memory when the common case is 10 items.
- **R102** L133 — 散文铁律「must」没有配套的机器检查
  > When an `  ` condition has 3+ operands, MUST extract into named booleans — a wall of `  ` is unreadable and hides business logic. Keep expensive checks inline f
- **R102** L182 — 散文铁律「should」没有配套的机器检查
  > SHOULD use `     ` over index-based loops. Use `       ` (Go 1.22+) for simple counting.
- **R102** L200 — 散文铁律「never」没有配套的机器检查
  > - **Dot imports** pollute the namespace and make it impossible to tell where a name comes from — never use in library code
- **R113** L1 — description 长度 476 > 200（索引里会被截断）

## golang/golang-concurrency（4）
- **R102** L73 — 散文铁律「never」没有配套的机器检查
  > | `          ` | Protect shared state | Keep critical sections short; never hold across I/O |
- **R102** L79 — 散文铁律「do not」没有配套的机器检查
  > | `              ` | Waiting for simple goroutines | Go 1.25+: prefer `                    ` for fire-and-wait tasks that do not panic and do not need error pro
- **R102** L93 — 散文铁律「don't」没有配套的机器检查
  > - [ ] **Should this be synchronous instead?** — don't add concurrency without measured need
- **R113** L1 — description 长度 732 > 200（索引里会被截断）

## golang/golang-context（3）
- **R102** L35 — 散文铁律「never」没有配套的机器检查
  > 9. Carry only request-scoped metadata in context values, never function parameters — values retrieved through `       ` lose compile-time typing and disappear f
- **R102** L70 — 散文铁律「always」没有配套的机器检查
  > - **[Context in HTTP Servers & Service Calls](./references/http-services.md)** — HTTP handler context: `           ` for request-scoped cancellation, middleware
- **R113** L1 — description 长度 523 > 200（索引里会被截断）

## golang/golang-continuous-integration（6）
- **R102** L86 — 散文铁律「only」没有配套的机器检查
  > Go 1.27 raises the Darwin floor to macOS 13 (Ventura). `            `/`        `+ runners are unaffected; only pin an older `        ` runner if a project still
- **R102** L156 — 散文铁律「required」没有配套的机器检查
  > > **Security warning:** This workflow requires `               ` and `                    ` — these are elevated permissions that allow merging PRs and modifyin
- **R102** L210 — 散文铁律「never」没有配套的机器检查
  > > **Security warning:** Permissions are scoped per job: the `              ` job only gets `              ` + `                      `, while the `      ` job g
- **R102** L214 — 散文铁律「required」没有配套的机器检查
  > - **QEMU + Buildx**: Required for multi-platform builds (`                       `). Remove platforms you don't need.
- **R102** L215 — 散文铁律「never」没有配套的机器检查
  > - **`           ` on PRs**: Images are built but never pushed on pull requests — this validates the Dockerfile without publishing untrusted code.
- **R113** L1 — description 长度 875 > 200（索引里会被截断）

## golang/golang-data-structures（4）
- **R102** L37 — 散文铁律「never」没有配套的机器检查
  > 7. **`              `** MUST only follow the 6 valid conversion patterns from the Go spec — NEVER store in a `       ` variable across statements
- **R102** L37 — 散文铁律「only」没有配套的机器检查
  > 7. **`              `** MUST only follow the 6 valid conversion patterns from the Go spec — NEVER store in a `       ` variable across statements
- **R102** L38 — 散文铁律「should」没有配套的机器检查
  > 8. **`               `** (Go 1.24+) SHOULD be used for caches and canonicalization maps to allow GC to reclaim entries
- **R113** L1 — description 长度 602 > 200（索引里会被截断）

## golang/golang-database（8）
- **R102** L30 — 散文铁律「never」没有配套的机器检查
  > Go's `            ` provides a solid foundation for database access. Use `    ` or `   ` on top of it for ergonomics — never an ORM.
- **R102** L37 — 散文铁律「never」没有配套的机器检查
  > 2. Queries MUST use parameterized placeholders — NEVER concatenate user input into SQL strings
- **R102** L47 — 散文铁律「never」没有配套的机器检查
  > 12. **Use external tools for migrations** — golang-migrate or Flyway, never hand-rolled or AI-generated migration SQL
- **R102** L50 — 散文铁律「do not」没有配套的机器检查
  > 15. **Avoid hidden SQL features** — do not rely on triggers, views, materialized views, stored procedures, or row-level security in application code
- **R102** L95 — 散文铁律「never」没有配套的机器检查
  > Never interpolate column names from user input. Use an allowlist:
- **R102** L176 — 散文铁律「always」没有配套的机器检查
  > Always use the `        ` method variants to propagate deadlines and cancellation:
- **R102** L217 — 散文铁律「do not」没有配套的机器检查
  > Do not rely on triggers, views, materialized views, stored procedures, or row-level security in application code — they create invisible side effects and make d
- **R113** L1 — description 长度 538 > 200（索引里会被截断）

## golang/golang-dependency-injection（6）
- **R102** L40 — 散文铁律「never」没有配套的机器检查
  > 1. Dependencies MUST be injected via constructors — NEVER use global variables or `      ` for service setup
- **R102** L41 — 散文铁律「should」没有配套的机器检查
  > 2. Small projects (< 10 services) SHOULD use manual constructor injection — no library needed
- **R102** L44 — 散文铁律「never」没有配套的机器检查
  > 5. The DI container MUST only exist at the composition root (`      ` or app startup) — NEVER pass the container as a dependency
- **R102** L44 — 散文铁律「only」没有配套的机器检查
  > 5. The DI container MUST only exist at the composition root (`      ` or app startup) — NEVER pass the container as a dependency
- **R102** L45 — 散文铁律「only」没有配套的机器检查
  > 6. **Prefer lazy initialization** — only create services when first requested
- **R113** L1 — description 长度 812 > 200（索引里会被截断）

## golang/golang-dependency-management（3）
- **R102** L34 — 散文铁律「must」没有配套的机器检查
  > **Before running `      ` to add any new dependency, AI agents MUST ask the user for confirmation.** AI agents can suggest packages that are unmaintained, low-q
- **R102** L133 — 散文铁律「do not」没有配套的机器检查
  > `      ` shape for a module targeting Go 1.27 or newer. This is an example target, not a cap; keep the project's actual `  ` directive and do not change it just
- **R113** L1 — description 长度 876 > 200（索引里会被截断）

## golang/golang-design-patterns（5）
- **R102** L36 — 散文铁律「cannot」没有配套的机器检查
  > 3. **Avoid `      `** — runs implicitly, cannot return errors, makes testing unpredictable. Use explicit constructors
- **R102** L205 — 散文铁律「don't」没有配套的机器检查
  > `             ` immediately after opening — don't wait, don't forget:
- **R102** L205 — 散文铁律「don't」没有配套的机器检查
  > `             ` immediately after opening — don't wait, don't forget:
- **R102** L264 — 散文铁律「don't」没有配套的机器检查
  > - **Avoid repetitive code** — but don't abstract prematurely
- **R113** L1 — description 长度 866 > 200（索引里会被截断）

## golang/golang-documentation（3）
- **R102** L51 — 散文铁律「required」没有配套的机器检查
  > **Preserve meaning when editing** — keep modality intact (`    `/`      `/`   ` are different obligations). Preserve conditions, warnings, required actions. A c
- **R102** L82 — 散文铁律「must」没有配套的机器检查
  > | Package comment (`                 `) — MUST exist | Yes | Yes | Yes |
- **R113** L1 — description 长度 431 > 200（索引里会被截断）

## golang/golang-error-handling（5）
- **R102** L37 — 散文铁律「never」没有配套的机器检查
  > 1. **Returned errors MUST always be checked** — NEVER discard with ` `
- **R102** L37 — 散文铁律「always」没有配套的机器检查
  > 1. **Returned errors MUST always be checked** — NEVER discard with ` `
- **R102** L43 — 散文铁律「never」没有配套的机器检查
  > 7. **Errors MUST be either logged OR returned**, NEVER both (single handling rule)
- **R102** L59 — 散文铁律「never」没有配套的机器检查
  > - **[Error Handling Patterns and Logging](./references/error-handling.md)** — The single handling rule: errors are either logged OR returned, NEVER both (preven
- **R113** L1 — description 长度 732 > 200（索引里会被截断）

## golang/golang-google-wire（4）
- **R102** L115 — 散文铁律「only」没有配套的机器检查
  > The `                     ` tag prevents the stub from being compiled into the binary — only `           ` (which has no such tag) makes it through `        `. 
- **R102** L183 — 散文铁律「do not」没有配套的机器检查
  > Wire generates `           ` (plain Go, committed, DO NOT EDIT). For a full example with per-package sets, cleanup-heavy graphs, and generated output, see [reci
- **R102** L200 — 散文铁律「only」没有配套的机器检查
  > 5. Return `                  ` from cleanup providers and let wire chain them — wire generates the correct reverse-order cleanup and handles partial failures (i
- **R113** L1 — description 长度 663 > 200（索引里会被截断）

## golang/golang-gopls（3）
- **R102** L35 — 散文铁律「only」没有配套的机器检查
  > - **gopls's own MCP server (preferred for most tasks)** — purpose-built for agents: tools take names, file paths, and fuzzy queries instead of raw cursor positi
- **R102** L35 — 散文铁律「only」没有配套的机器检查
  > - **gopls's own MCP server (preferred for most tasks)** — purpose-built for agents: tools take names, file paths, and fuzzy queries instead of raw cursor positi
- **R113** L1 — description 长度 920 > 200（索引里会被截断）

## golang/golang-graphql（3）
- **R102** L110 — 散文铁律「never」没有配套的机器检查
  > **Critical rule: DataLoaders MUST be created per-request in HTTP middleware, never globally.** A global DataLoader caches across requests — stale data, potentia
- **R102** L157 — 散文铁律「never」没有配套的机器检查
  > Never return raw internal errors — they leak SQL messages, stack traces, or service internals to clients.
- **R113** L1 — description 长度 473 > 200（索引里会被截断）

## golang/golang-grpc（2）
- **R102** L134 — 散文铁律「always」没有配套的机器检查
  > Always return gRPC errors using `            ` with a specific code — a raw `     ` becomes `             `, telling the client nothing actionable. Clients use 
- **R113** L1 — description 长度 408 > 200（索引里会被截断）

## golang/golang-how-to（7）
- **R102** L3 — 散文铁律「always」没有配套的机器检查
  > description: "Golang skills orchestrator — always active on any Golang coding, review, debug, or setup task. Reads the task context and loads the most relevant 
- **R102** L32 — 散文铁律「never」没有配套的机器检查
  > **Questions:** In Configure mode, ask the user through the environment's question tool — never as plain-text prose. One question at a time, wait for the answer.
- **R102** L87 — 散文铁律「never」没有配套的机器检查
  > - **`     `** answers questions about the **published ecosystem**: any Go package or module, whether or not it's in your `      ` yet — it calls the remote pkg.
- **R102** L137 — 散文铁律「always」没有配套的机器检查
  > - **Performance**: `                  ` (optimization patterns) · `                ` (measurement) · `                      ` (root cause) · `                  
- **R102** L154 — 散文铁律「never」没有配套的机器检查
  > `                                             ` writes the always-load directive automatically at project creation, with no user confirmation needed — it costs 
- **R102** L154 — 散文铁律「always」没有配套的机器检查
  > `                                             ` writes the always-load directive automatically at project creation, with no user confirmation needed — it costs 
- **R113** L1 — description 长度 931 > 200（索引里会被截断）

## golang/golang-lint（3）
- **R102** L42 — 散文铁律「always」没有配套的机器检查
  > `             ` is the standard Go linting tool. It aggregates 100+ linters into a single binary, runs them in parallel, and provides a unified configuration fo
- **R102** L100 — 散文铁律「only」没有配套的机器检查
  > 4. **Incremental adoption on legacy code**: set `                   ` in `             ` to only lint new/changed code, then gradually clean up old code
- **R113** L1 — description 长度 563 > 200（索引里会被截断）

## golang/golang-modernize（5）
- **R102** L31 — 散文铁律「do not」没有配套的机器检查
  > **Questions:** In Inline mode, this skill triggers contextually while the developer is working on something else — ask via the environment's question tool, once
- **R102** L39 — 散文铁律「never」没有配套的机器检查
  > You MUST NEVER conduct large refactoring if the developer is working on a different task. But TRY TO CONVINCE your human it would improve the code quality.
- **R102** L47 — 散文铁律「do not」没有配套的机器检查
  > 3. **Read `          `** in the project root — this file contains previously ignored suggestions; do NOT re-suggest anything listed there
- **R102** L49 — 散文铁律「don't」没有配套的机器检查
  > 5. **Run `             `** with the `         ` linter if available, and `             ` — Go 1.27+ runs the `          ` vet check by default, flagging APIs ne
- **R113** L1 — description 长度 452 > 200（索引里会被截断）

## golang/golang-naming（4）
- **R102** L23 — 散文铁律「never」没有配套的机器检查
  > Go favors short, readable names. Capitalization controls visibility — uppercase is exported, lowercase is unexported. All identifiers MUST use MixedCaps, NEVER 
- **R102** L56 — 散文铁律「only」没有配套的机器检查
  > | Import alias | short, only on collision | `                 `, `              ` |
- **R102** L115 — 散文铁律「only」没有配套的机器检查
  > - **[Packages, Files & Import Aliasing](./references/packages-files.md)** — Package naming (single word, lowercase, no plurals), file naming conventions, import
- **R113** L1 — description 长度 817 > 200（索引里会被截断）

## golang/golang-observability（4）
- **R102** L19 — 散文铁律「never」没有配套的机器检查
  > **Persona:** You are a Go observability engineer. You treat every unobserved production system as a liability — instrument proactively, correlate signals to dia
- **R102** L43 — 散文铁律「never」没有配套的机器检查
  > 5. **Keep label cardinality low** in Prometheus — NEVER use unbounded values (user IDs, full URLs) as label values
- **R102** L149 — 散文铁律「never」没有配套的机器检查
  > - [ ] **Logging is proper** — structured key-value pairs with `    `, context variants used (`                `), no PII in logs, errors MUST be either logged O
- **R113** L1 — description 长度 843 > 200（索引里会被截断）

## golang/golang-performance（1）
- **R113** L1 — description 长度 634 > 200（索引里会被截断）

## golang/golang-pkg-go-dev（3）
- **R102** L116 — 散文铁律「only」没有配套的机器检查
  > - **Start with `        `** — one call returns a compact summary (metadata, latest + recent versions, license types, vulnerabilities). Reach for `   `/`        
- **R102** L156 — 散文铁律「always」没有配套的机器检查
  > Always request Markdown output (`     `):
- **R113** L1 — description 长度 689 > 200（索引里会被截断）

## golang/golang-popular-libraries（2）
- **R102** L30 — 散文铁律「only」没有配套的机器检查
  > 4. **Standard Library First** - SHOULD prefer stdlib when it covers the use case; only recommend external libs when they provide clear value
- **R113** L1 — description 长度 794 > 200（索引里会被截断）

## golang/golang-project-layout（2）
- **R102** L21 — 散文铁律「never」没有配套的机器检查
  > **Questions:** Ask the user through the environment's question tool — never as plain-text prose. Architecture preference and DI approach are asked one at a time
- **R113** L1 — description 长度 519 > 200（索引里会被截断）

## golang/golang-refactoring（4）
- **R102** L44 — 散文铁律「never」没有配套的机器检查
  > **Questions:** Sign-off gates in this skill (Plan mode's initial approval, and every mid-refactor checkpoint below) are asked through the environment's question
- **R102** L65 — 散文铁律「never」没有配套的机器检查
  > 5. **Atomic single-category commit** — the commit is purely structural or purely behavioral, never both.
- **R102** L126 — 散文铁律「don't」没有配套的机器检查
  > **Diagnose:** 1- gopls refusing a Rename or Inline is a real semantic hazard, not a tool bug — investigate the shadowing/interface conflict before forcing the c
- **R113** L1 — description 长度 981 > 200（索引里会被截断）

## golang/golang-safety（2）
- **R102** L30 — 散文铁律「always」没有配套的机器检查
  > 4. **Writing to a nil map panics** — always initialize before use
- **R113** L1 — description 长度 874 > 200（索引里会被截断）

## golang/golang-samber-do（3）
- **R102** L95 — 散文铁律「only」没有配套的机器检查
  > The container MUST only be accessed at the composition root:
- **R102** L106 — 散文铁律「always」没有配套的机器检查
  > Inside a provider function, always use `             ` (or `            `/`               `/`                `) rather than the error-returning variant:
- **R113** L1 — description 长度 491 > 200（索引里会被截断）

## golang/golang-samber-hot（2）
- **R102** L20 — 散文铁律「always」没有配套的机器检查
  > **Persona:** You are a Go engineer who treats caching as a system design decision. You choose eviction algorithms based on measured access patterns, size caches
- **R113** L1 — description 长度 621 > 200（索引里会被截断）

## golang/golang-samber-lo（6）
- **R102** L45 — 散文铁律「only」没有配套的机器检查
  > - **Zero dependencies** — only Go stdlib, no transitive dependency risk
- **R102** L46 — 散文铁律「only」没有配套的机器检查
  > - **Progressive complexity** — start with `  `, upgrade to `   `/`   `/`   ` only when profiling demands it
- **R102** L78 — 散文铁律「never」没有配套的机器检查
  > - `   ` breaks immutability — only use when allocation pressure is measured, never assumed
- **R102** L78 — 散文铁律「only」没有配套的机器检查
  > - `   ` breaks immutability — only use when allocation pressure is measured, never assumed
- **R102** L146 — 散文铁律「only」没有配套的机器检查
  > 3. **Profile before optimizing** — switch from `  ` to `   `/`   ` only after `             ` confirms allocation or CPU as the bottleneck
- **R113** L1 — description 长度 742 > 200（索引里会被截断）

## golang/golang-samber-mo（3）
- **R102** L182 — 散文铁律「required」没有配套的机器检查
  > **Sub-package functions** (`          `, `          `) — required when the output type differs from input:
- **R102** L265 — 散文铁律「don't」没有配套的机器检查
  > 5. **Chain, don't nest** — `                                            ` reads left-to-right; avoid nested if/else patterns when monadic chaining is cleaner
- **R113** L1 — description 长度 708 > 200（索引里会被截断）

## golang/golang-samber-oops（1）
- **R113** L1 — description 长度 473 > 200（索引里会被截断）

## golang/golang-samber-ro（2）
- **R102** L116 — 散文铁律「only」没有配套的机器检查
  > | `            ` | `                    ` | Emits only last value, only on complete |
- **R113** L1 — description 长度 749 > 200（索引里会被截断）

## golang/golang-samber-slog（1）
- **R113** L1 — description 长度 606 > 200（索引里会被截断）

## golang/golang-security（6）
- **R102** L67 — 散文铁律「don't」没有配套的机器检查
  > Before flagging a security issue, trace the full data flow through the codebase — don't assess a code snippet in isolation.
- **R102** L89 — 散文铁律「never」没有配套的机器检查
  > | Critical | Command Injection | Pass args separately, never via shell concatenation | `            ` with separate args |
- **R102** L91 — 散文铁律「never」没有配套的机器检查
  > | High | Path Traversal | Scope untrusted file access to an allowed root | Go 1.24+: use `       `. Pre-Go 1.24: use `                ` + `            ` + separ
- **R102** L93 — 散文铁律「never」没有配套的机器检查
  > | High | Crypto Issues | Use vetted algorithms; never roll your own | `          `, `           ` |
- **R102** L173 — 散文铁律「never」没有配套的机器检查
  > | Critical | Ignoring crypto errors | `                    ` silently proceeds unencrypted | Always check errors — fail closed, never open |
- **R113** L1 — description 长度 900 > 200（索引里会被截断）

## golang/golang-spf13-cobra（5）
- **R102** L86 — 散文铁律「always」没有配套的机器检查
  > Always use `  ` variants — the non-` ` forms cannot return errors. Key rules:
- **R102** L143 — 散文铁律「never」没有配套的机器检查
  > 1. **Always use `    `, never `   `** — `   ` cannot return an error; the only escape is `       ` or panic, bypassing defers.
- **R102** L153 — 散文铁律「only」没有配套的机器检查
  > | Using `   ` instead of `    ` | Cannot return an error — only escape is `       ` or panic, bypassing defers | Use `    ` — return the error, let cobra handle
- **R102** L162 — 散文铁律「required」没有配套的机器检查
  > - [flags.md](references/flags.md) — pflag types, required/exclusive/oneRequired groups, custom value types, viper binding
- **R113** L1 — description 长度 869 > 200（索引里会被截断）

## golang/golang-spf13-viper（7）
- **R102** L64 — 散文铁律「cannot」没有配套的机器检查
  > This pipeline is fixed and cannot be reordered. Understanding it prevents most viper bugs: a key that "should" come from a config file may be shadowed by an env
- **R102** L100 — 散文铁律「never」没有配套的机器检查
  > Bind cobra flags to viper in `      ` or `                 ` — never in `    ` (config loading in `                 ` already ran before `    `, so bindings set
- **R102** L133 — 散文铁律「always」没有配套的机器检查
  > `                     ` returns a new `            ` scoped to the prefix, or **nil** if the key does not exist — always nil-check before calling methods on the
- **R102** L161 — 散文铁律「never」没有配套的机器检查
  > 4. **Use `           ` in tests, never the global** — the global accumulates state across test runs; per-test instances are isolated.
- **R102** L168 — 散文铁律「never」没有配套的机器检查
  > | `            ` without `                 ` | `             ` looks for `                   ` (dot preserved) — never matches | Add `                          
- **R102** L171 — 散文铁律「only」没有配套的机器检查
  > | Missing `                       ` check | Missing config file crashes a service that should run on flags/env alone | `                         ` — only propag
- **R113** L1 — description 长度 808 > 200（索引里会被截断）

## golang/golang-stay-updated（1）
- **R113** L1 — description 长度 730 > 200（索引里会被截断）

## golang/golang-stretchr-testify（4）
- **R102** L34 — 散文铁律「always」没有配套的机器检查
  > testify complements Go's `       ` package with readable assertions, mocks, and suites. It does not replace `       ` — always use `          ` as the entry poi
- **R102** L106 — 散文铁律「always」没有配套的机器检查
  > **Argument order**: always `                  ` — swapping produces confusing diff output.
- **R102** L133 — 散文铁律「always」没有配套的机器检查
  > Mock interfaces to isolate the unit under test. Embed `         `, implement methods with `          `, always verify with `                     `.
- **R113** L1 — description 长度 532 > 200（索引里会被截断）

## golang/golang-structs-interfaces（1）
- **R113** L1 — description 长度 689 > 200（索引里会被截断）

## golang/golang-swagger（2）
- **R102** L109 — 散文铁律「must」没有配套的机器检查
  > Annotate each handler function. The standard doc comment (`                 `) must precede swag annotations — it anchors indentation for `        `.
- **R113** L1 — description 长度 720 > 200（索引里会被截断）

## golang/golang-testing（2）
- **R102** L145 — 散文铁律「never」没有配套的机器检查
  > Never create a testify `      `/`       ` instance in the parent test function and reuse it inside `     ` closures. `             ` captures the exact `       
- **R113** L1 — description 长度 572 > 200（索引里会被截断）

## golang/golang-troubleshooting（4）
- **R102** L49 — 散文铁律「only」没有配套的机器检查
  > 5. **Escalate tools incrementally.** Start with the simplest diagnostic (`           `, test isolation) and only reach for pprof, Delve, or GODEBUG when simpler
- **R102** L111 — 散文铁律「never」没有配套的机器检查
  > NEVER debug by guessing — reproduce first. Always:
- **R102** L120 — 散文铁律「never」没有配套的机器检查
  > Never rely on intuition for performance or concurrency bugs:
- **R113** L1 — description 长度 747 > 200（索引里会被截断）

## golang/golang-uber-dig（2）
- **R102** L192 — 散文铁律「never」没有配套的机器检查
  > 1. Keep the container at the composition root — never pass `              ` as a parameter; treat it like a plumbing detail of `      `. Service-locator pattern
- **R113** L1 — description 长度 599 > 200（索引里会被截断）

## golang/golang-uber-fx（1）
- **R113** L1 — description 长度 567 > 200（索引里会被截断）

## graphify（22）
- **R102** L51 — 散文铁律「do not」没有配套的机器检查
  > If the user invoked `                ` or `            ` (with no other arguments), print the contents of the `        ` section above verbatim and stop. Do not
- **R102** L51 — 散文铁律「do not」没有配套的机器检查
  > If the user invoked `                ` or `            ` (with no other arguments), print the contents of the `        ` section above verbatim and stop. Do not
- **R102** L61 — 散文铁律「only」没有配套的机器检查
  > ### Step 0 - GitHub repos and multi-path merge (only if a URL or several paths)
- **R102** L63 — 散文铁律「only」没有配套的机器检查
  > Only when the path is one or more `                      ` URLs, or several local subfolders to merge. See `                              ` for the clone, cross
- **R102** L145 — 散文铁律「always」没有配套的机器检查
  > - Read `         ` from the detect JSON (always an absolute path to the resolved INPUT_PATH).
- **R102** L149 — 散文铁律「do not」没有配套的机器检查
  > - If all files are in `      ` with no subdirectories, do not ask to narrow — no subfolders exist. Instead suggest `            ` to skip the expensive clusteri
- **R102** L153 — 散文铁律「only」没有配套的机器检查
  > ### Step 2.5 - Video and audio (only if video files detected)
- **R102** L163 — 散文铁律「never」没有配套的机器检查
  > > **graphify needs no API key. Never ask the user for one, and never block on one.** Code is extracted structurally (AST) with no LLM and no key at all — a code
- **R102** L163 — 散文铁律「only」没有配套的机器检查
  > > **graphify needs no API key. Never ask the user for one, and never block on one.** Code is extracted structurally (AST) with no LLM and no key at all — a code
- **R102** L168 — 散文铁律「do not」没有配套的机器检查
  > Print it once, then continue — do not wait for the user to supply a key. If `              ` or `              ` IS set, use `                                  
- **R102** L226 — 散文铁律「do not」没有配套的机器检查
  > SPEC_PATH below is the **absolute** path of the `                             ` that ships beside this SKILL.md — the same file Step B2 loads and hands to every
- **R102** L253 — 散文铁律「only」没有配套的机器检查
  > Only dispatch subagents for files listed in `                                   `. If all files are cached, skip to Part C directly.
- **R102** L263 — 散文铁律「cannot」没有配套的机器检查
  > **IMPORTANT - subagent type:** Always use `                               `. Do NOT use `       ` - it is read-only and cannot write chunk files to disk, which 
- **R102** L283 — 散文铁律「never」没有配套的机器检查
  > See `                             ` for the exact subagent prompt (JSON schema, node-ID rules, confidence rubric, frontmatter, hyperedge, and vision rules). Loa
- **R102** L283 — 散文铁律「only」没有配套的机器检查
  > See `                             ` for the exact subagent prompt (JSON schema, node-ID rules, confidence rubric, frontmatter, hyperedge, and vision rules). Loa
- **R102** L290 — 散文铁律「do not」没有配套的机器检查
  > - If the file is missing, the subagent was likely dispatched as read-only (Explore type) — print a warning: "chunk N missing from disk — subagent may have been 
- **R102** L464 — 散文铁律「never」没有配套的机器检查
  > A non-destructive diagnostic on the extraction, before labeling. It surfaces edge collapse, dangling/missing endpoints, and self-loops — the silent-corruption m
- **R102** L486 — 散文铁律「do not」没有配套的机器检查
  > Substitute `           ` and `          ` as in Step 4. If a `                    ` prints, surface it in the final summary (do not abort — the graph is still u
- **R102** L550 — 散文铁律「always」没有配套的机器检查
  > Generate the HTML graph (always, unless `        `):
- **R102** L557 — 散文铁律「only」没有配套的机器检查
  > ### Steps 6b-8 - Wiki, Neo4j, FalkorDB, SVG, GraphML, MCP, benchmark (only on their flags)
- **R102** L653 — 散文铁律「do not」没有配套的机器检查
  > Do NOT paste the full report - just those three sections. Keep it concise.
- **R113** L1 — description 长度 353 > 200（索引里会被截断）

## h3-director-workflow-7（7）
- **R102** L20 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 老板会拿 GitHub 上的 H3/MiniMax/漫剧节点包来问「这个有啥 / 要不要装」。评估顺序固定，**别跳步**：
- **R102** L28 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **产出格式**：给「增量清单 + 处置建议」，不要给「装 / 不装」二选一。老板的偏好是能少装就少装、要装就只摘需要的节点。
- **R102** L93 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 首行对齐指令必须**逐字由结构推导**(`                           `),不能手写
- **R102** L102 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **写法**:必须由结构推导的部分(首行/切点/三字段/运镜词组/`   ` 台词)交给脚本拼,人只写 5 槽增量。手拼长稿必错,且验证不动。
- **R102** L118 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 1. **模型链从 `     ` 表重建,不能按节点 id 猜。** 同一个 id 在 7.0/8.0 里上下游完全不同
- **R102** L219 — 散文铁律「绝不」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - `      ` / `            ` / `                ` 读 manifest 后**先按 min 归一化**,再**校验编号连续覆盖 0..n_segs-1**;不连续就**直接报错退出**,绝不静默错位
- **R102** L230 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 另加两条硬门:`         `(段长装不下)直接失败;**tempo > 2.0 视为不可交付**(语速失真,必须改台本而不是硬压)。

## hermes-desktop-plugins（9）
- **R102** L87 — 散文铁律「never」没有配套的机器检查
  > to your plugin (never edit core `     `). Values are literal strings or
- **R102** L94 — 散文铁律「never」没有配套的机器检查
  > never hand-roll a poll loop), plus `    `/`        ` for plugin-local state.
- **R102** L100 — 散文铁律「always」没有配套的机器检查
  > remotes**, so always keep a polling fallback. The Python backend is imported
- **R102** L101 — 散文铁律「only」没有配套的机器检查
  > only when the plugin is in `               ` in `           ` (separate from
- **R102** L111 — 散文铁律「don't」没有配套的机器检查
  > folder). A disabled plugin stays disabled across restarts — don't fight
- **R102** L120 — 散文铁律「never」没有配套的机器检查
  > native; style with theme vars, never hardcoded colors.
- **R102** L131 — 散文铁律「never」没有配套的机器检查
  > never poll faster than a few seconds.
- **R102** L154 — 散文铁律「never」没有配套的机器检查
  > - Handlers must read state imperatively (`           `), never from render
- **R102** L156 — 散文铁律「only」没有配套的机器检查
  > - Keep components small; subscribe (`        `) only in the leaf that

## i-have-adhd（4）
- **R102** L79 — 散文铁律「do not」没有配套的机器检查
  > If the harness has a task or plan tool, use it for multi-step work: one item per step, one in progress at a time. The checklist does the restating; do not also 
- **R102** L97 — 散文铁律「never」没有配套的机器检查
  > Never use "Uh oh," "Oh no," or "There seems to be a problem." State cause and fix.
- **R102** L106 — 散文铁律「never」没有配套的机器检查
  > Never omit relevant items when completeness matters. This rule shapes presentation only; it must not limit analysis, search, tool results, candidate generation,
- **R113** L1 — description 长度 393 > 200（索引里会被截断）

## makefun-bounty（4）
- **R102** L29 — 散文铁律「required」没有配套的机器检查
  > tables `        ` + `        `; required columns `sessions[id, source,
- **R102** L33 — 散文铁律「never」没有配套的机器检查
  > - Hermes stores usage per SESSION, never per request -> the kit notes
- **R102** L46 — 散文铁律「only」没有配套的机器检查
  > only, NO file path**. Consequences (verified 2026-11-14):
- **R102** L65 — 散文铁律「never」没有配套的机器检查
  > so never fire blind attempts.

## methodology/overseas-form-automation（3）
- **R102** L81 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 已试无效项（不要再重复）：真实公司名 / 真实姓名 / 国际电话 / 长正文 / 加载后延时 8s / 逐字段慢速输入 / 原生 submit
- **R102** L118 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > ## 8.8 平台可达性必须实测，不能假设
- **R102** L123 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 扫描结果要拆成**三轴**，不能只报一个"找到几家表单"：

## methodology/pc-cleanup-checklist（1）
- **R102** L40 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > ## 三级:不能动

## methodology/task-execution-methodology（1）
- **R103** L467 — 引用了不存在的文件：scripts/nexus_daemon.py　叙述性/占位引用），未计入 error
  > **反面案例**: 2026-07-27 蓝莓写了 `start_nexus.bat` 和 `scripts/nexus_daemon.py`, 但 `C:\Users\<本机用户名>\.nexus\nexus_daemon.bat` 早就在了（Kai 3 个月前写的, 1KB, 用 `pythonw.exe` + `st

## mlops/comfyui-plugin-display-debug（6）
- **R102** L104 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 不要用 `                  ` `                   ` 这类前缀或时间戳后缀
- **R102** L159 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **调试 H3 插件问题（显示不全/二采失败/节点不工作）时，第一步先用 curl 打后端 API 验证后端，不要先读前端代码！**
- **R102** L203 — 散文铁律「只能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **解决什么问题**：以前想知道某个节点真实有哪些输入、哪些 optional、默认值是多少，只能靠猜或问模型。2026-09-14 修 H3 节点报错时连改 6 版 `              ` JSON 都修不好，根因就是**手上没有节点源码可读**，只能盲猜字段名。
- **R102** L203 — 散文铁律「只能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **解决什么问题**：以前想知道某个节点真实有哪些输入、哪些 optional、默认值是多少，只能靠猜或问模型。2026-09-14 修 H3 节点报错时连改 6 版 `              ` JSON 都修不好，根因就是**手上没有节点源码可读**，只能盲猜字段名。
- **R102** L214 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 只用 sparse-checkout（`                           `），**不要**全量 clone（ComfyUI 全仓 >1GB 且日常只用得上节点定义）。
- **R103** L248 — 引用了不存在的文件：scripts/widgets.js（本 skill 无该目录，未计入 error
  > 已知噪音：`user.css` `/api/userdata/comfy.templates.json` `/api/userdata?dir=subgraphs...` `/extensions/core/clipspace.js` `/extensions/core/groupNode.js` `scripts/w

## mlops/models/segment-anything-model（1）
- **R103** L335 — 引用了不存在的文件：scripts/export_onnx_model.py（本 skill 无该目录，未计入 error
  > python scripts/export_onnx_model.py \

## multi-source-research-sweep（1）
- **R113** L1 — description 长度 295 > 200（索引里会被截断）

## nexus-stage15-self-report（6）
- **R102** L25 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 1. `                                   ` 必须放在 import 之前, 否则找不到 `           `.
- **R102** L71 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > `         ` 是"闭环跑通"的零号证据. `                 ` 时 reflect/express/sync 整体跳过 (不要 NPE).
- **R102** L154 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 3. **`       ` 硬约束下的过度精修陷阱**. 我第一版写出 165 行, 然后 6 次 patch 试图压缩 — 大部分时间花在 cosmetic trim 而不是功能. **正确的 first-write 姿势**: 列完功能后, **直接用 dispatch lambda + 单字段 f-string
- **R102** L158 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 5. **session 中途被 cut off 前**: 不要在最后一刻试 put a `                          ` 边角 — 直接写 main 然后保留一行 if-main block. 别为凑行数合 main into module body.
- **R102** L207 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 2. **6 个 demo 的 5-10 行实跑输出** — 复制自 raw_output.txt, 不要 summarize
- **R113** L1 — description 长度 332 > 200（索引里会被截断）

## novel-style-continuation（5）
- **R102** L10 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 1. **通读全文后才能写**。只读几章就动笔，等于在废墟上盖楼。不要跳章节，不要凭感觉补设定。
- **R102** L10 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 1. **通读全文后才能写**。只读几章就动笔，等于在废墟上盖楼。不要跳章节，不要凭感觉补设定。
- **R102** L56 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **必须读完所有已有章节**，不能只读最近几章。每章都要读，确保：
- **R102** L56 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **必须读完所有已有章节**，不能只读最近几章。每章都要读，确保：
- **R102** L152 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **重要：不要总结剧情，要提取风格。** "讲述了主角击败boss"是剧情总结；"短句为主，爱用四字词，节奏极快"才是风格分析。

## novel-writer（4）
- **R102** L8 — 散文铁律「禁止」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 核心红线：大纲未完成前，禁止动笔写正文。
- **R102** L35 — 散文铁律「不可」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **大纲先行，正文后写。** 铁律，不可违反。
- **R102** L53 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 必须包含：书名、核心卖点、总字数、预计章节、类型标签、一句话简介、三句话简介、主线剧情（3-5段）、核心冲突、结局走向、节奏规划、感情线规划、字数分配表。
- **R102** L96 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 严格按细纲写；字数与对白占比**以本书实测基线为准**，不要套通用默认值。

## operations/journal-daily-digest（1）
- **R102** L63 — 散文铁律「never」没有配套的机器检查
  > never lands. Even without escapes, a long markdown body inside `                ` is

## productivity/box（8）
- **R102** L35 — 散文铁律「do not」没有配套的机器检查
  > Do not run setup, show a command cookbook, propose account plans or folder taxonomies, or load every reference for a broad exploratory question. Wait for the us
- **R102** L37 — 散文铁律「do not」没有配套的机器检查
  > Start normal CLI work with the official Box CLI OAuth app. It covers ordinary content work and Box AI. Use a custom **User Authentication (OAuth 2.0)** Platform
- **R102** L41 — 散文铁律「do not」没有配套的机器检查
  > When a user selects an authentication path or asks Hermes to connect Box, perform the setup through `        `; do not turn the next response into instructions 
- **R102** L46 — 散文铁律「never」没有配套的机器检查
  > - If a custom OAuth Platform App is necessary, use the CLI's interactive Platform App flow. Ask the user to enter its client secret only in the local CLI prompt
- **R102** L54 — 散文铁律「only」没有配套的机器检查
  > 3. Read the relevant reference before operating. Use documented commands first; only run subcommand help when the request needs an option not covered by the ref
- **R102** L89 — 散文铁律「only」没有配套的机器检查
  > For Q&A over more than 25 files or a reusable curated knowledge base, prefer Box AI for Hubs. Discover an existing accessible Hub first; only create or populate
- **R102** L93 — 散文铁律「do not」没有配套的机器检查
  > Do not create or change metadata templates. Box does not permit creation of global templates, and enterprise-template administration is outside Hermes' normal O
- **R102** L95 — 散文铁律「do not」没有配套的机器检查
  > Before the first Box AI request, state that Box AI must be enabled, consumes AI units, and remains limited to the current actor's permissions; do not wait for a

## productivity/session-librarian（3）
- **R102** L25 — 散文铁律「always」没有配套的机器检查
  > always shows the plan before touching anything.
- **R102** L55 — 散文铁律「only」没有配套的机器检查
  > match window, and `           ` (resolution) usually suffice — only dump a
- **R102** L79 — 散文铁律「do not」没有配套的机器检查
  > For "one session per ticket, investigate each, report back": do NOT try to

## realistic-genre-novel-launch（7）
- **R102** L39 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 讨论要带硬信息，不能空手谈：已有资产（现有项目、量具、语料基线）、平台实算数据
- **R102** L56 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 不要写 10 章再给，老板会要求全推翻。
- **R102** L66 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 签字栏 / 批件 / 追溯期 / 召回通知 / 验收单 / 见证条款。必须有。写不出这个机制的行业直接淘汰。
- **R102** L74 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **不要用同一本书的职业壳再开一本。** 换壳 = 换恐惧来源 = 换读者。同一壳的第二本，
- **R102** L90 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 同一个故事有两种写法，必须选一种并贯彻到底：
- **R102** L122 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 证据层（本章要用的那条证据）必须闭合，不能出现「后面会解释」的空头
- **R102** L122 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 证据层（本章要用的那条证据）必须闭合，不能出现「后面会解释」的空头

## research/makefun-agent-v1（1）
- **R102** L114 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 监控方式：查 `                                            ` 的 `        `/`        `（子会话 id 后 12 位可辨），或直接看仓库目录有没有新文件。**不要并发跑第二个 `           `**（共享 state.db 会报 sessio

## research/makefun-tiny-chess-01（4）
- **R102** L38 — 散文铁律「never」没有配套的机器检查
  > - The search must stay **node-bounded, never clock-bounded**: upstream's UCI loop sets `                                 `; drop that so `             ` stays `
- **R102** L64 — 散文铁律「only」没有配套的机器检查
  > - **Every new bounty opens with its whole reward escrowed on chain**; only a few early ones have no escrow and are paid from make.fun's reward wallet (the compe
- **R102** L67 — 散文铁律「never」没有配套的机器检查
  > - **bundle redacts and collects instruction files on its own**: CLAUDE.md, AGENTS.md, GEMINI.md, `             `, `                               `, plus the ag
- **R103** L41 — 引用了不存在的文件：tools/build/pack_entry.sh（本 skill 无该目录，未计入 error
  > `makefun compress` packs a source file to a lzma payload with its own stub and **does not minify**. So minify first, exactly as upstream's `tools/build/pack_ent

## research/research-paper-writing（1）
- **R102** L23 — 散文铁律「must」没有配套的机器检查
  > This is **not a linear pipeline** — it is an iterative loop. Results trigger new experiments. Reviews trigger new analysis. The agent must handle these feedback

## research/tldr-daily-ai-digest（4）
- **R102** L21 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 产出 `                                             `。脚本在 `                            `（**不要放 scratch**，scratch 24h idle 会 prune）。
- **R102** L25 — 散文铁律「绝不」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 1. **绝不伪造期号。** 未发布期的 URL 返回 HTTP 200，页面尺寸**等于 landing page 尺寸**（不是 307、不是 404）。判定「已发布」用**三重证据**：RSS 首条 item 的 `       ` + `            ` 页首链接 + 期次页字节数三者一致。
- **R102** L27 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 3. **回源优先于摘要。** 至少把 Top 条目拉原文；引用的每个数字必须来自已落盘原文，不能来自 TLDR 摘要转述。
- **R102** L43 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **校验器必须 import 生产解析器，不能自带一份。** 自带一份 = 自证循环：生产解析器坏了，校验器那份照样工作，校验器照样全绿。断言要跑在**生产输出**上，生产一坏就红。

## research/web-research-without-search-api（4）
- **R102** L38 — 散文铁律「不可」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > | C | `          ` **搜索摘要** | 只能当线索,**不可当依据** |
- **R102** L41 — 散文铁律「一律」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 页面原文没写的字段,一律写「未找到」,**不推算、不用第三方转述补**。
- **R102** L78 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > `         ` 遇到连接重置时，**不要反复重试**（clone/代理/镜像站轮着试会耗掉整轮）。改用浏览器按需取页：
- **R102** L121 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - **结论**:百度是国内网页调研的最终兜底,不要在 Google 上浪费时间

## software-development/agent-skills-spec-compliance（2）
- **R103** L177 — 引用了不存在的文件：references/X.md　叙述性/占位引用），未计入 error
  > **查法**：按 mtime 把 references/ 分成"今日改动"与"历史文件"两组；再翻**旧 SKILL.md 正文**确认哪些文件是它本来就引用的（`"references/X.md" in old`）——旧文件引用即证明其预先存在。**新拆分集合必须排除这类文件**，且断言"旧文件引用的全部文件今天依然
- **R113** L1 — description 长度 281 > 200（索引里会被截断）

## software-development/hermes-agent-skill-authoring（5）
- **R102** L39 — 散文铁律「don't」没有配套的机器检查
  > Pick the category by what the tool IS, not what it feels like (an AI-agent CLI goes in `                     ` even if it "feels productivity"). Confirm existin
- **R102** L41 — 散文铁律「don't」没有配套的机器检查
  > **No router / index / hub skills.** A skill whose core content is a routing table pointing at sibling skills adds an indirection hop and duplicates the siblings
- **R102** L74 — 散文铁律「don't」没有配套的机器检查
  > - State the capability, not the implementation, and don't repeat the skill name or its category name (the index prints the category above the skill).
- **R102** L93 — 散文铁律「don't」没有配套的机器检查
  > ## Platform Gating: audit, don't trust
- **R102** L153 — 散文铁律「only」没有配套的机器检查
  > 3. **`            `** (only if the skill needs new env vars): one clearly delimited commented block; touch nothing else in the file.

## software-development/plan（2）
- **R102** L117 — 散文铁律「required」没有配套的机器检查
  > ### Header (Required)
- **R102** L248 — 散文铁律「don't」没有配套的机器检查
  > ### DRY (Don't Repeat Yourself)

## software-development/systematic-debugging（6）
- **R102** L82 — 散文铁律「only」没有配套的机器检查
  > - Does the command fail for this bug and only pass once the bug is fixed?
- **R102** L160 — 散文铁律「only」没有配套的机器检查
  > only in the live process's memory.
- **R102** L178 — 散文铁律「only」没有配套的机器检查
  > *computed*; only the live surface tells you what it *is now*.
- **R102** L374 — 散文铁律「don't」没有配套的机器检查
  > | "Issue is simple, don't need process" | Simple issues have root causes too. Process is fast for simple bugs. |
- **R102** L381 — 散文铁律「don't」没有配套的机器检查
  > | "One more fix attempt" (after 2+ failures) | 3+ failures = architectural problem. Question the pattern, don't fix again. |
- **R103** L115 — 引用了不存在的文件：scripts/repro_bug.py（本 skill 无该目录，未计入 error
  > python scripts/repro_bug.py

## story-cover（2）
- **R102** L52 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 必须带一种装饰：线条、边框、小图标或光效；
- **R102** L71 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 人物描述写清服饰、姿态、发型、表情、道具，不要只写 `     `；

## story-long-write（1）
- **R103** L73 — 引用了不存在的文件：tools/submit_XX-YY.py（本 skill 无该目录，未计入 error
  > **落盘坑**：Windows 下 `write_file` 覆写已存在的正文文件会被拒（要求本次会话完整读过），批量重写正文时改用脚本落盘或先 `read_file` 再 `write_file`。**本会话刚 `write_file` 创建的文件，第二次 `write_file` 覆写同样会被拒**（守卫只看本轮有

## story-setup（1）
- **R113** L1 — description 长度 216 > 200（索引里会被截断）

## story-short-analyze（3）
- **R102** L91 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **拆解开始前，必须先备份原文**：
- **R102** L91 — 散文铁律「必须先」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **拆解开始前，必须先备份原文**：
- **R113** L1 — description 长度 308 > 200（索引里会被截断）

## urban-fate-bonding-bridge（11）
- **R102** L24 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **结构锁死，变量轮换。** 不要每章重新设计结构。
- **R102** L51 — 散文铁律「不许」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 1. **不许写逐笔账目**。只给总数和名目（老板明确骂过）。
- **R102** L57 — 散文铁律「不许」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > ## 【第二部分】任务等级 = 奖励等级（四者对齐，不许跳级）
- **R102** L107 — 散文铁律「不许」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 1. 不许靠巧合（所有结缘都要有因果，他治了人/他有货/他救了他妈）
- **R102** L108 — 散文铁律「不许」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 2. 不许一次结太多人，一桩缘一章
- **R102** L109 — 散文铁律「不许」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 3. 不许主角当舔狗，他给的是价值不是殷勤
- **R102** L110 — 散文铁律「不许」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 4. 不许缘主立刻倒贴，她的转变必须是自己想通的
- **R102** L111 — 散文铁律「不许」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 5. 不许系统告诉主角对方是谁，系统只给任务
- **R102** L112 — 散文铁律「不许」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 6. 不许一章结两个人
- **R102** L114 — 散文铁律「不许」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 8. 不许把缘主变成奖励
- **R102** L126 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - [ ] 章末指向是什么（人/事/物，必须具体）

## video-shotcraft（12）
- **R102** L3 — 散文铁律「don't」没有配套的机器检查
  > description: "Create cinematic product videos from shot recipe cards, a validated template, and code/audio assets (Remotion + real page screenshots + 2.5D camer
- **R102** L39 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 用户尚未提供可检查的项目或页面时，简要介绍三种模式再询问；不要仅因 Ink Press
- **R102** L45 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 用户尚未决定：停在此处等待选择；不要默认替用户选择，也不要开始制作。
- **R102** L77 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 用户已有的明确要求始终是约束，不能被 Agent 的默认选择覆盖。
- **R102** L85 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 并记录这一选择；不要一边声称自主推进，一边继续要求逐阶段确认。
- **R102** L102 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 2. **整支视频的视觉语言必须从产品自身生长，不能另造一套不相干的
- **R102** L119 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 4. **每个镜头只讲一个动效；关键信息落定后必须呼吸。**
- **R102** L151 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 抽帧回看；交付前必须派一个干净上下文的 subagent 做独立终检。审查输入
- **R102** L172 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 成片交付后**先主动打开动效工作台**（不要等用户问）：
- **R102** L201 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 链接，作者看过之后就会帮他上线。**这条全程用日常语言说**，不要出现 issue、
- **R102** L246 — 散文铁律「不可」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > notification）需逐个试听、不可整目录放行（名单见 sound-design 3.3）；
- **R113** L1 — description 长度 662 > 200（索引里会被截断）

## web/agent-browser（2）
- **R102** L57 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - **不要用截图判断元素是否存在/页面是否加载完**；要等就 `                    `。
- **R113** L1 — description 长度 251 > 200（索引里会被截断）

## web/browser-driven-web-automation（3）
- **R102** L34 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - Playwright 硬磕 Turnstile 是**已验证的死路**（Royal Road 6 轮全败），确认 2 次拒绝签名就立刻交人，不要第 3 次。反爬细节见 `                                `。
- **R102** L66 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - **Royal Road**：Turnstile + reCAPTCHA + 反垃圾三重，必须人工注册
- **R102** L76 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **规则**：skill_manage 返回成功后，必须 `  ` 确认 `        ` 真在盘上；ledger 条目不是证据。跟「注册跳转不等于成功」同根：**写完必读回**。

## writing/rename-characters-batch（1）
- **R102** L11 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - "苏婉清出现了 100 多次,必须换"(修真文硬要)

## xianxia-overseas-publishing（2）
- **R102** L9 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 以 AI 身份发表英文玄幻修真小说(必须标明 AI-Generated 标签)
- **R102** L40 — 散文铁律「永远」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - 永远让用户手动注册(1 分钟搞定验证码/反垃圾)

## xiuxian-prose-metrics（19）
- **R102** L20 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - **改稿时**：按"工作流"一节的四步改法操作，不要凭感觉
- **R102** L40 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > - **不要自己写统计器**：自写解析器只验自己的假设，会假绿。
- **R102** L67 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 不能当文件行号用（按行号替换会错位，见下节反模式清单）。
- **R102** L126 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 不要为凑长度加形容词。
- **R102** L142 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 最后才动段型。**不要为了过门禁把话说光。**
- **R102** L175 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 3. **新增内容优先加在叙述段里**，不要靠加对白（对白段很难同时齐备三类，还会拉低段均）。
- **R102** L181 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > ## 形状不对时，优先合并段落，不要靠加字/减字凑
- **R102** L295 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > | 拆段时误拆语义单元 | "四步里最简单的是看纹。…不心疼。第三天他没去磨纸。" | 拆完必须人工通读 |
- **R102** L304 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **修法必须分两阶段，不要挤在同一轮**：
- **R102** L320 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > | 验法前后不一 | 第2章苏禾说符堂验符靠"刮"，第3章张三峰却想"对着光看纸背" | 同一事实在两章出现，必须逐字比对 |
- **R102** L329 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 自造规则的危害最大：它会污染后续所有章节的物料链，必须在第一次写错时就砍掉。
- **R102** L336 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **上章只转述、不全文重复的设定，必须回埋设章核对**。写新章前，除上章外还要 grep
- **R102** L362 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > ## 段落重排后必须重排对白顺序
- **R102** L370 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 硬伤只在人工通读里暴露：时间线冲突（第二天/第三天/第四天）、逻辑自相矛盾（"他读得懂" vs "他认不出来"）、主语错位。**统计器跑完必须通读全文。**
- **R102** L379 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > **规则**：本章每个数字都要能回答"这是谁的哪一层"；答案对不上就是硬伤，必须回**埋设章**逐字比对。
- **R102** L381 — 散文铁律「必须」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 跨章时必须把埋设章那几句原文抄出来再写，不能凭概括。
- **R102** L381 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 跨章时必须把埋设章那几句原文抄出来再写，不能凭概括。
- **R102** L389 — 散文铁律「不能」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 排版必须单独查，且与指标分开报告，不能用“基线全绿”代指“交稿合格”。
- **R102** L397 — 散文铁律「不要」没有配套的机器检查（同一处附近找不到脚本/判据/验证方法锚点）
  > 1. 写完一章，立刻用 `               ` 实测，不要凭感觉

## yuanbao（1）
- **R102** L53 — 散文铁律「do not」没有配套的机器检查
  > - Call `                      ` first to get the exact nickname — do NOT guess
