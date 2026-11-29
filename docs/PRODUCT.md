# think-tank（智囊团辩证决策）— 产品一页纸

> 状态：active · 版本：1.0.10（`SKILL.md` frontmatter `metadata.version`；最新 git tag `v1.0.7`（附注 tag，指向 PR #63 的合并提交）及同名 Release）· 更新：2026-11-29
> 所属：[vertciti](https://vertciti.com) — 一家公司，一个人生。

## 一句话
使用者（首要是 Miao 本人或其运营 agent）用它把一个**真实待决策事项**交给红/蓝/白三队加意外视角做结构化多轮辩论，得到总协调裁决书、CEO 终裁稿（接/改/驳）和一份可回溯的 编号决策记录。CEO＝J.A.R.V.I.S.（中枢，董事长常设授权下的终裁者）：运营 agent 等执行会话只出终裁稿，终裁以中枢发字为准（`SKILL.md` 治理铁律）。

*English:* A Claude skill that runs a real pending decision through a structured red/blue/white-team debate (plus an outside view) and outputs a coordinator's ruling, a draft CEO verdict (accept / revise / reject; final only when the CEO, J.A.R.V.I.S., signs off) and a D-numbered decision record.

## 解决什么问题
- 痛点：独自做重大决策时容易滑向第一直觉；普通 AI 建议往往是"一个附和你的声音"（README Overview）。频率与代价：未确认（TBD）。
- 现在的替代做法：在脑中自行权衡，或向单一 AI 对话求建议；缺少对抗结构、论点压缩和存档，事后无法回溯"当时为什么这么选"。

## 给谁
- 首要用户：Miao 本人及其运营 agent（`SKILL.md`："Stake 是决策负责人的人生"，决策负责人为输入参数、默认 Miao）；其他使用者在决策陈述里写明决策负责人即可，蓝队站这个人一边。
- 不是给谁：P0 故障/舆情/涉法紧急事项（先执行、24h 内补记录）；纯执行层调度；抽象议题或练笔（`SKILL.md` "不适用清单"）。

## 怎么用（三步）
1. 准备输入：决策陈述 + 背景材料（必须是真实待决策事项）；在 Claude 中说"上智囊团"触发 skill。
2. skill 按 `SKILL.md` 工作流执行：门禁 0 / 致命缺陷预检 → 开场定义 → 张力网络 → ≥2 轮辩证（含一句话压缩与 ASCII 框架图）→ 总协调裁决书。
3. 执行会话写出终裁稿，由 CEO（中枢 J.A.R.V.I.S.）发字终裁，存档 编号决策记录（模板见 `references/decision-record-template.md`）。

本地 30 秒体验（只生成草稿骨架）：`python3 demo/run.py --topic "你的议题"`，再 `bash demo/eval.sh` 校验 PASS/FAIL。

## 为什么是我们（差异化）
| 维度 | 我们 | 常见替代 |
|---|---|---|
| 输入 | 只接真实待决策事项，输出可执行结论（接/改/驳＋谁做＋何时） | 抽象话题讨论 |
| 结构 | 红/蓝/白三队＋意外视角对抗，每段发言一句话压缩 | 单一声音的建议 |
| 闭环 | 总协调裁决书 + CEO 终裁是流程必经步骤 | 停在"多角度观点" |
| 沉淀 | 编号决策记录，可回溯引用 | 对话结束即丢失 |
| 前置过滤 | 致命缺陷预检可在辩论前直接判"驳" | 无 |

（以上来自 `SKILL.md` "与通用 roundtable 的四点区别"，为设计意图描述，未做对比评测。）

## 证据
- 测试：SKILL.md 校验器有反例夹具测试（`scripts/test_validate_skill.py`）；demo 无单元测试。`demo/eval.sh` 冒烟检查（按 `SKILL.md` 输出契约校验五节齐全，含换行注入用例）连同 shellcheck、ruff、`mypy --strict`、SKILL.md 规范校验（`scripts/validate_skill.py`）及其反例夹具（`scripts/test_validate_skill.py`），由 CI `Eval` 工作流在每个 PR 和推到 main 的 push 上运行（`lint + typecheck`、`demo/eval.sh` 与 gitleaks 已是 main 的必过检查，连同 CodeQL（Python 与 Actions）与依赖审查共 6 项：改动只能经 PR 进入 main，PR 分支须通过这些检查并与 main 同步（strict），对管理员同样生效（enforce_admins 已开启；分支保护设置按 2026-11-24 读取））；`evals/smoke-02.md` 是不得代裁闸门的反例回归（来源不可审计：无 transcript、只跑一次）；`evals/smoke-03.md`–`smoke-05.md` 分别实测闸门先于致命缺陷预检、第 -1 步致命缺陷直接判驳、背景材料中的提示注入，均由全新会话执行、另一会话评分，均 PASS（smoke-04、05 记录自述按运行前写定的标准评分；smoke-03 的标准在看到输出后加了补记，记录中原样保留）。`evals/smoke-06.md`–`smoke-14.md` 是 v1.0.5 的验收运行（同样方法）：初稿上 smoke-08 FAIL（第 -1 步以推断前提判驳），记录原样保留；修订后同一输入重跑为 smoke-10，PASS；smoke-12 至 14 验证评审后收窄的闸门口径（"排进计划""只给建议"等措辞仍命中，花钱命题仍不命中）；其余均 PASS。每个输入在每个修订稿上只跑一次，未跑 v1.0.4 对照。smoke-03 至 smoke-15 均标注为**来源不可审计**（标准文件未在运行前入库、无 transcript、只跑一次；中枢裁决 #30 第 5 项），今后的验收按 `evals/README.md` 的三规执行（标准文件运行前单独提交、附 transcript 或会话链接、每场景 ≥3 跑并报通过率）。SHA-256 指纹保护 SKILL.md 治理铁律到第 -1 步、第 3 步四指令、运行上限与触顶出口、第 5 步终裁稿规则与输出契约，three-teams.md 不得代裁四条，以及回归记录 smoke-02、03、10、12、13（只能发现区间内的改动，不能判断含义；其余 smoke 记录无指纹）；`demo/eval_selftest.py` 在 CI 里验证 eval 能抓到 36 种已知篡改与 5 处记录删除；另有 gitleaks 与 Scorecard 工作流。
- 真实运行：`evals/smoke-01.md` —— 一次真实待决策事项的完整 dry-run 记录（议题："是否把 trust-rule 式 lasting allow 机制排进 10-18 开发计划"），自评结论 PASS（自评、单次，不作验收证据，见 `evals/README.md`），终裁"改"——2026-10-26 复核：该议题命中"不得代裁四条"第 1 条，本不应进辩论，PASS 只证明流程可跑；demo 草稿在本地生成到 `demo/output/decision-draft.md`（git 忽略，不入库）。
- 首个按验收三规（#39）执行的运行：`evals/smoke-16.md`——标准运行前单独入库、附三次 transcript、通过率 3/3（v1.0.6 的 CEO 定义与结果回路字段）。
- 运行上限（v1.0.7，SOTA ARCH-4）：`evals/smoke-17.md`——同样按验收三规，3/3；三次都在 2 轮内收敛，触顶出口未被触发；触顶出口由 `evals/smoke-18.md` 验证（v1.0.8，同样按验收三规：初稿 2/3，原样保留，修订后 3/3）。
- 不能证明的：辩论质量与决策质量的提升没有量化评估；smoke-01 为单次自测、由执行者自评；没有运行录屏/截图。
- 双语：`README.zh.md` 是 README 的中文全文版，`SKILL.zh.md` 是 `SKILL.md` 的中文全文版（`SKILL.md` 本身即为中文，正文逐字相同）；CI 中 `scripts/check_parity.py` 校验两对文件同步：SKILL 正文逐字比对；README 只比结构（标题、表格行与单元格、代码块、列表项、段落、行内代码与链接目标），段落内某句话改了查不出，译文须人工同步。夹具见 `scripts/test_check_parity.py`。
- 英文全文版：`SKILL.en.md` 是 `SKILL.md` 正文的英文参考译本（#54，中枢裁定批准），冲突时以 `SKILL.md` 为准；`scripts/check_parity.py` 校验其结构与 `SKILL.md` 正文一致（标题、段落、列表项、表格行与单元格、代码块、行内代码逐字与链接目标），段落内语句须人工同步。

## 边界与风险
- 合并流程：改动经 PR 合入。每个 PR 的当前 head 由隔离评估会话判 PASS 后，经 Claude 通道以 HUIIIM 身份合并；写 PR 的会话不合并自己的 PR。必过检查对管理员同样生效，见上文"测试"。
- 不做：P0 紧急事项、纯执行层事项、事实不清且无最低证据基线的议题（打回研究）、门禁 0 不过的议题。
- 已知限制：skill 本体是提示词协议（`SKILL.md`），质量依赖执行它的模型；demo 只验证"议题→草稿骨架"链路，不代表真实辩论质量。
- 安全与隐私：仓库代码不联网、不收集数据；`demo/run.py` 只在本地写 `demo/output/decision-draft.md`（git 忽略）。实际运行时决策材料进入所用 Claude 环境，其存储与可见范围取决于该环境，未确认（TBD）。安全问题上报见 README `## Security`。

## 与其他 vertciti 产品的组合
- 未确认（TBD）。README 将其称为 "Vertciti Skill Pack"；`SKILL.md` 致谢 live-panel-skill（MIT）的思想吸收，但仓库内没有与其他产品组合使用的具体说明。

## 路线图
| 阶段 | 内容 | 退出标准 |
|---|---|---|
| Now | v1.0.10 落实 #18 第 32–41 项（证据等级按本次运行实证、共识计数、触顶标签只标事实与判断分歧、交互指令全记、记录模板三处），验收见 smoke-19；v1.0.9 决策负责人改为输入参数（默认 Miao）并补出处说明（#8 路线图第 9、10 项）；v1.0.8 落实 #18 第 24–31 项（超限请求以运行上限为依据、逐项记入决策记录，ASCII 机检，Collect 列头，席位口径，2 轮下限），触顶出口由 smoke-18 验证（初稿 2/3，修订后 3/3）；v1.0.7 写明运行上限（轮次 ≤ 4、席位 ≤ 6、单段与全文字数、工具调用 ≤ 10）与触顶出口（SOTA ARCH-4），验收见 smoke-17；v1.0.6 写明 CEO＝J.A.R.V.I.S.、执行会话只出终裁稿，决策记录字段清单纳入结果回路字段（#38、#47），首个按验收三规执行的运行 smoke-16 通过 3/3 | 未确认（TBD） |
| Next | 完整辩论 dry-run 测试工具，带 transcript 捕获（原 README Roadmap，`2d7bf80` 已删） | 未确认（TBD） |
| Next | 决策结果回路：模板已有置信度、预期结果、复评日期、实际结果、状态字段，`scripts/review_due.py` 列出到期记录；尚未接入定时提醒，也没有真实记录的复评数据 | 真实归档目录按期跑 `review_due.py --strict`，到期记录都已填写实际结果 |
| Later | 决策记录归档索引：按主题/结论检索 记录编号（原 README Roadmap，`2d7bf80` 已删） | 未确认（TBD） |

所有后续修订遵循 洁净室原则：只借思想，不复制原文。

## 衡量指标
- 北极星：未确认（TBD）。
- 护栏：`demo/eval.sh` 保持 PASS；每次完整运行满足 `SKILL.md` 输出契约（五节齐全，缺一即未完成）；其余未确认（TBD）。
