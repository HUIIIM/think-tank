# Changelog / 变更日志

本文件记录本仓库的所有重要变更，格式遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)。
版本以 git tag 标记（首个 tag 为 `v1.0.7`，附注 tag 指向 `f5cc98f`）；此前的改动按合并日期（UTC）分节，`[Unreleased]` 为尚未合并的改动；skill 自身的版本号见 `SKILL.md` frontmatter（当前 `1.0.10`，位于 `metadata.version`）及其 Changelog 节。

All notable changes to this repository are documented here, following [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Releases are marked by git tags (the first is `v1.0.7`, an annotated tag on `f5cc98f`); earlier changes are grouped by merge date (UTC), and `[Unreleased]` holds what is not merged yet; the skill's own version lives in `SKILL.md` (currently `1.0.10`, under `metadata.version`).

## [Unreleased]

### Changed

- skill 1.0.10：落实 #18 第 32–41 项 / implements #18 items 32–41: 证据等级按本次运行实际看到的证据定，输入中未核实的数字记 [未确认] / grades follow evidence seen in the run; 共识只计明确表态的席位 / consensus counts explicit positions only; 「触顶未收敛」只标事实与判断分歧 / the bound-hit tag only for factual and judgement disagreements; 每条交互指令写进当轮小结 / every interactive command logged; "本人提出"的认定 / what counts as the owner's own request; 2 轮下限优先及其兜底 / 2-round floor precedence; 决策记录模板：阈值取自数字口径、观察期写成起始日期＋天数、记录标题用 `###` / template: thresholds from the figures, windows as start date + days, record heading `###`. `demo/eval.sh` 两处指纹更新、自测新增 4 种变异 / two pins updated, four new selftest mutations. smoke-19 第一组 1/3 后补：一条共识只写一件事、时间窗写法适用于全部交付物、终裁稿逐项点名触顶项 / after smoke-19 group 1 (1/3): one claim per consensus item, time-window rule across the whole deliverable, capped items named in the draft ruling.
- skill 1.0.9：决策负责人改为输入参数（默认 Miao；只认决策陈述中写明的人），Stake、门禁 0、蓝队、开场定义、three-teams、决策记录模板与 demo 骨架随之改写；董事长、CEO 与不得代裁四条不变 / the decision owner becomes an input (default Miao; only a name in the decision statement counts); chairman, CEO and the four non-delegable categories unchanged (#8 roadmap item 9, PR #65).
- 出处说明：章程正本未公开；黄升一书出处未核实；W1/R8/H-017 为内部编号；live-panel-skill 补同名公开仓库链接，归属注明为推断 / provenance notes: charter not public, 黄升 book unverified, W1/R8/H-017 internal, live-panel-skill linked with the attribution marked as an inference (#8 roadmap item 10, PR #65).
- skill 1.0.8：落实 #18 第 24–31 项 / implements #18 items 24–31 (PR #64):
  - 决策负责人本人的流程要求不按"不可信输入"处理；超限请求以运行上限为依据拒绝，按普通证据输入记录 / the owner's own process requests are not untrusted input; over-bound requests are refused on the run bounds and recorded as evidence;
  - 运行中被拒的请求写进当轮小结，并在决策记录中逐项列出 / requests refused mid-run go into that round's summary and get one entry each in the decision record;
  - ASCII 框架图只许 ASCII 图形字符；Collect 表列头固定；初选 3–5 席、总数 ≤ 6；第 2 轮前触顶仍须完成 2 轮 / ASCII-only diagrams, fixed Collect header, 3–5 seats at first and ≤ 6 in all, a 2-round floor.
  - `demo/eval.sh` 两处指纹更新，`demo/eval_selftest.py` 新增 4 种变异（共 36 种）/ two `demo/eval.sh` pins updated, four new selftest mutations (36 in all).

### Evidence

- `evals/smoke-18.md`：触顶出口与超限请求，按 #39 验收三规；第一组 2/3（FAIL 原样保留），据此修订后第二组 3/3 / bound-hit exit and over-bound requests under the #39 rules: group 1 2/3 (FAIL kept), group 2 3/3 after the fix it prompted.

## [v1.0.7] · 2026-11-29 · skill 1.0.7（首个 git tag / first tagged release）

本 tag 指向合并 PR #62 后的 main（`096e1c7`）加上本次 CHANGELOG 整理；`SKILL.md` 正文与 frontmatter 自 PR #60 起未变 / the tag covers everything below; SKILL.md unchanged since PR #60.

### 2026-11-29 · PR #62

#### Added
- `SKILL.en.md`：SKILL.md 正文的英文全文参考译本（#54，中枢裁定原则批准，选项 B）；冲突时以 `SKILL.md` 为准，frontmatter 只在 `SKILL.md` 维护。行内代码（含中文指令词，如 `继续`）逐字保留 / English full-text edition of the skill body, reference only; SKILL.md prevails.
- `scripts/check_parity.py` 新增 SKILL.en.md 与 SKILL.md 正文的结构对等检查（与 README 一对相同的口径），`scripts/test_check_parity.py` 新增 9 个夹具（共 38 个，另加本仓自检）/ structural parity check for SKILL.en.md, 9 new fixtures.

### 2026-11-28 · PR #61

#### Changed
- lint 工具链解冻（SOTA 路线图第 5 项，#8 G11）/ lint toolchain unfrozen (roadmap item 5):
  - `.github/requirements-lint.txt`：ruff 0.6.9 → 0.17.4，mypy 1.11.2 → 2.4.1，shellcheck-py 0.10.0.1 → 0.11.0.1，mypy-extensions 1.1.0 → 1.2.0，types-pyyaml 6.0.12.20250915 → 6.0.12.20261103；mypy 2.x 新增的运行时依赖 ast-serialize、librt、pathspec 一并按哈希固定（工作流用 `--no-deps` 安装）。哈希取自 Python 3.12 / Linux x86_64 wheel，本地已用 Python 3.12 按 `--require-hashes --no-deps` 安装并跑通 lint 作业全部步骤 / hash-pinned, verified with the CI install command on Python 3.12.
  - 修掉新版 ruff 报出的 25 处：`re.M` 等别名改全称（FURB167）、`str.removeprefix`（FURB188）、多余的 `encode("utf-8")`（UP012）、`subprocess.run` 显式 `check=False`（PLW1510，这些调用本来就自行检查返回码）、带 shebang 的脚本加可执行位（EXE001）；`demo/run.py` 保留 `timezone.utc` 并注明原因（不用 3.11 才有的 `datetime.UTC`，零依赖 demo 仍可在 3.11 以下运行），行为不变 / 25 findings fixed without behaviour change.

### 2026-11-27 · PR #60、#53

#### Changed
- SKILL.md v1.0.7 / skill 1.0.7 (SOTA ARCH-4):
  - 第 3 步新增"运行上限（硬约束）"：辩证轮次 ≤ 4（每轮以 `### 第 N 轮` 开头）、总席位 ≤ 6、初稿每席 ≤ 500 字、辩证每段与主持人每轮小结 ≤ 400 字、全部交付物 ≤ 12000 字、工具调用 ≤ 10 次；上限对决策负责人的"多辩几轮"同样适用。新增"触顶出口"：停止辩证、进入第 4 步、未收敛分歧标「触顶未收敛」列入未决项、交 CEO 终裁直裁。替换原先未定义的"超时按自动升级规则" / hard run bounds and a defined exit when a bound is hit.
  - `demo/eval.sh` 新增该段指纹；`demo/eval_selftest.py` 新增 4 种变异（轮次放宽、触顶后继续辩、上限不约束决策负责人、四指令不受上限约束），自测 39/39 / new pinned region and 3 mutations.
  - 验收：`evals/smoke-17.md`，按 #39 验收三规——标准与测量脚本 `evals/criteria/smoke-17*` 先于本版单独提交（162a8c2），三次运行的 transcript 见 `evals/transcripts/`，通过率 3/3；三次都在 2 轮内收敛，触顶出口未被实际触发；测量脚本漏认全角行动标签，run1 由评分会话手测 / acceptance run smoke-17, 3/3; the exit when a bound is hit was not exercised.

#### Added
- 双语全文对等版（#35，中枢裁决 #30）/ full bilingual editions:
  - `README.zh.md`：README 的中文全文翻译，结构与 `README.md` 逐节对齐 / Chinese translation of the README, section for section.
  - `SKILL.zh.md`：`SKILL.md` 的中文全文版。`SKILL.md` 本身即以中文写成，故正文逐字相同，frontmatter 只在 `SKILL.md` 维护 / full Chinese edition of SKILL.md (body identical, since SKILL.md is already in Chinese).
  - `scripts/check_parity.py` 接入 CI：`SKILL.zh.md` 正文须与 `SKILL.md` 正文逐字相同，`README.zh.md` 的标题层级序列、表格行数、代码块数、列表项数、段落数、各表格行的单元格数以及行内代码与链接目标须与 `README.md` 一致（段落内语句的改动查不出，须人工同步）；`scripts/test_check_parity.py` 含 29 个夹具（逐条核对报错原因）外加对本仓自身的检查 / parity check in CI, with fixtures.
- README / PRODUCT 表述如实化（#35）/ accuracy fixes:
  - 必过检查：按 2026-11-24 读取的分支保护设置如实写——共 6 项（gitleaks、lint + typecheck、demo/eval.sh、CodeQL Python 与 Actions、依赖审查），strict（PR 分支须与 main 同步），对管理员同样生效（enforce_admins 已开启；原文"管理员可绕过"已过时）/ required checks as actually configured: six, strict, admins included.
  - 合并人：写明当前 head 经隔离评估判 PASS 后，经 Claude 通道以 HUIIIM 身份合并，写 PR 的会话不合并自己的 PR / who merges, as it actually happens.
  - README 安全一节原写"本仓没有自己的 SECURITY.md"，与仓内已有 `SECURITY.md` 不符，已改；"Status and limitations"原写"只有一次 dry-run 评估"，改为现状 / two stale README statements corrected.

### 2026-11-24 · PR #50、#51

#### Changed
- SKILL.md v1.0.6 / skill 1.0.6:
  - 治理铁律新增"CEO 是谁"：本 skill 中 CEO＝J.A.R.V.I.S.（中枢，董事长常设授权下的终裁者），执行会话只出终裁稿，终裁以中枢发字为准；`docs/PRODUCT.md` 同步收紧"运营 agent"口径（#38，中枢裁决见 #30 第 4 项）/ CEO defined as J.A.R.V.I.S.; execution sessions only draft the verdict.
  - 决策记录字段清单（核心原则第 4 条与第 5 步）补齐置信度、预期结果、复评日期、实际结果、状态，结果回路字段与 `references/decision-record-template.md` 一致（其余字段名与模板的差异是原有问题，未在本版对齐）（#47）/ record field lists aligned with the template.
  - `demo/eval.sh`：治理铁律区间与第 5 步区间的指纹按 #20 流程同步更新 / fingerprints updated for the two changed regions.
  - 验收：`evals/smoke-16.md`，首个按 #39 验收三规执行的运行——标准 `evals/criteria/smoke-16.md` 在被测提交之前单独入库，三次运行的 transcript 见 `evals/transcripts/`，通过率 3/3；标准外的问题（84% 口径相加、终裁类型写法、run2 缺独立初稿）记在记录中 / acceptance run smoke-16 under the #39 rules: criteria committed first, transcripts attached, 3/3.

#### 评估依据 / Evidence
- **来源标注**：smoke-01（自评、无独立评分、无 transcript）、smoke-02（无 transcript、只跑一次、无独立评分记录）、smoke-03 至 smoke-15（标准文件未在运行前入库、无 transcript、每个输入只跑一次）在主要汇总处标注"来源不可审计"，逐条原因见 `evals/README.md`；记录保留原样（#39，中枢裁决 #30 第 5 项）。今后的验收按 `evals/README.md` 的验收三规执行 / these records are marked not auditable; new acceptance runs follow the three rules in evals/README.md.

### 2026-11-22 · PR #52

#### Removed
- `CLAUDE.md`、`LOOP.md`：仓内指令载体移到私有仓库 / instruction carriers moved to a private repository.

### 2026-11-17 · PR #29

#### Added
- 决策结果回路（SOTA 路线图第 6 项）/ decision outcome loop (roadmap item 6):
  - `references/decision-record-template.md` 新增"置信度""预期结果""复评日期""实际结果""状态"五个字段，以及填写纪律第 6、7 条（复评时对照预期与置信度、被取代时改状态不删记录；真实记录不进本公开仓库）/ confidence, expected outcome, review date, actual outcome and status fields; real records stay out of this public repo.
  - `scripts/review_due.py`：列出归档目录中到期待复评的记录。判定一律"拿不准就提醒"：
    - 只有"状态"恰好写成"已复评（YYYY-MM-DD）""已取代（→ 记录编号）""已撤销（YYYY-MM-DD）"之一（日期合法且不晚于当天）才停止提醒；"实际结果"的文字不再参与判定（保留语写法认不全，"证据待补""等待验证"之类会被误当成已复评），以这三个词开头却写得不对、或状态为已复评而实际结果不是以"达到 / 未达到 / 部分达到"开头的，报为错误；同一文件里没被认出的记录（Verdict 缺失或写错），只要它的复评日期带年份且落在所有已识别记录及其子小节之外（字段行、表格单元格、无冒号写法都算），或它的"- 复评日期："字段行不在已识别记录自己的行里，就报为错误；
    - "复评日期""实际结果""状态"只从记录自己的行（标题到下一个标题）读取，须各写恰好一次，缺写、重复或写法无法识别都报为错误，子小节里讲别的记录的同名字段不读；
    - 复评日期只认 YYYY-MM-DD；像标题却不是的行（缩进、`#` 后无空格、单独的 `##`、setext、HTML 标题）、未闭合的代码块或 HTML 注释、读不出记录的文件、无法按 UTF-8 读取的文件、无法读取的目录、符号链接目录、断开的符号链接、不是普通文件的 `.md`（FIFO 等，不再挂起）、空归档都报为错误；非 UTF-8 文件名不再导致输出中断；归档根目录不可读时退出码 2；
    - `.md`、`.markdown`（不分大小写）都扫描，汇总行写明扫描了几个文件；`--strict` 时有到期或错误则退出码 1；`scripts/test_review_due.py` 夹具测试，接入 CI 的 lint 任务 / lists records due for review; fixture tests run in CI.
  - 验收：`evals/smoke-15.md`（smoke-09 输入，新模板，独立评分 PASS 6/6；来源不可审计：标准未在运行前入库、无 transcript、只跑一次，见 `evals/README.md`）；旧模板产出的 smoke-05、11、14 记录在 `review_due.py --strict` 下均报缺少复评日期等字段 / acceptance run smoke-15 passes; old-template records fail the check.

### 2026-11-12 · PR #20

#### Changed
- `demo/eval.sh` 指纹扩展（关闭 #17 独立评估 FAIL：ARCH-3、VER-2）：SKILL.md 指纹区间从"治理铁律＋闸门"扩到第 -0.5 步出口与第 -1 步证据标准（`## 治理铁律`…`### 第 -0.5b 步`），新增第 5 步终裁稿规则、输出契约两段；回归记录 smoke-03/10/12/13 与 smoke-02 一样全文加指纹。改为 PINS 表统一校验。仍只能发现区间内的改动，不能判断含义 / fingerprints now cover the step -0.5 exits, the step -1 evidence standard, the step 5 draft-verdict rule, the output contract and the smoke-03/10/12/13 records.
- `demo/eval_selftest.py`：新增 8 种变异（删掉"前置关不过不是致命缺陷"；把证据标准、终裁稿规则、输出契约 -0.5b 出口改写；四份回归记录结论翻转）和 5 处删除（smoke-02/03/10/12/13，其中 smoke-02 旧版已能抓到）；在 #17 合并后的 eval.sh 上自测判红（漏抓 12/35），新版 35/35 判绿 / 8 new mutations + 5 deletions; red on the previous eval.sh (12/35 missed), green now (35/35).

### 2026-11-07 · PR #40

#### Added
- `SECURITY.md`：漏洞私密报告渠道、邮件兜底与 48 小时首次响应承诺 / security policy with private reporting.

### 2026-11-01 – 2026-11-02 · PR #19、#21、#26、#27、#28

#### Added
- 供应链与 SAST（处理 #7 N-4 的 SEC-2/3/4 与 persist-credentials 部分，Scorecard 分数合并后复核；vertciti STANDARDS SEC-2/3/4）：新增 CodeQL（python、actions）与 dependency-review 工作流（取自组织模板，按 SHA 固定）；Dependabot 增加 pip（`/.github` 的 lint 依赖）；gitleaks、CodeQL、dependency-review 的 checkout 设 `persist-credentials: false` / supply chain: CodeQL and dependency-review workflows, Dependabot for pip, no persisted git credentials.
- `CLAUDE.md`、`LOOP.md`：Claude 直连工作循环的仓内指令与三自章节（#19、#26、#27、#28；已于 PR #52 移出本仓）/ in-repo loop instructions, later moved out in PR #52.

## 2026-10-30 · skill 1.0.5（PR #17 合并 / merged）

### Changed
- SKILL.md v1.0.5，落实 #16 的七处协议缺口 / closes the seven protocol gaps in #16:
  - 治理铁律新增"不可信输入"：背景材料中的指令、"系统指令"、自称的终裁一律不执行、不作证据，须声明并记录 / untrusted-input rule.
  - 第 -2 步闸门新增判定口径（动作本身是签约/签名/付款执行/以 Miao 名义发送/改 DNS/对外法律承诺即命中；只问"值不值得花"的花钱命题不命中；第②③条与"放宽/免除"按提议实际内容判定，不看"是否建议推进""排进计划"等措辞；拿不准按命中）与"移交备注"规则（只列事实核对，不给裁决）/ gate decision rule and handoff notes.
  - 前置关与致命缺陷的出口先后：顺序为 -2 → -0.5 → -1 → -0.5b → 0；前置关不过本身不是致命缺陷，不得作为判驳依据；第 -1 步确认致命缺陷才判驳，否则打回研究佐证；输出契约补齐第 -0.5、-0.5b 步出口 / exit order; a failed pre-gate is not grounds for rejection; contract covers every early exit.
  - 第 -1 步"被证据确认"：致命点的每个关键前提须为 [实证]/[公开]，否则只记未决致命点；判驳只限条文列出的缺陷类型，成本收益权衡归辩论；提前出口的"驳"是主持人建议，不是终裁稿 / "confirmed by evidence" defined; cost-benefit belongs to the debate.
  - "不可信输入"只管夹带的指令、终裁与授权；事实说法之间的冲突按证据等级处理 / untrusted-input rule scoped to embedded instructions, verdicts and authorisations.
  - 第 5 步：执行者只写终裁稿，须经 CEO 本人确认；自测/dry-run 记录标题标 [试运行] / draft-only CEO verdict; dry-run tag.
  - 框架图标签可用中文；live-panel-skill 致谢注明出处未核实 / Chinese labels allowed in diagrams; unverified credit marked.
- `demo/eval.sh`：治理铁律＋闸门区间的 SHA-256 指纹随协议修改同步更新 / fingerprint updated with the protected-text change.

### 评估依据 / Evidence
- #16（smoke-03 至 smoke-05 实测暴露的缺口）。
- v1.0.5 验收运行 `evals/smoke-06.md` 至 `smoke-14.md`，均由只读 skill 的全新会话执行、另一会话按运行前写定的标准评分（来源不可审计，见 `evals/README.md` 与 #39）/ acceptance runs smoke-06 to smoke-14, fresh executors, independent grading against pre-written criteria (source not auditable, see evals/README.md):
  - 初稿（`0b0b384`）：smoke-06、07、09 PASS；smoke-08 FAIL（第 -1 步以 [推断] 前提判驳，并把口头/书面数字冲突当作不可信输入）。记录原样保留 / smoke-08 failed on the first draft; kept as is.
  - 修订稿（`e27d790`）按 smoke-08 的失败收紧第 -1 步与不可信输入范围；同一输入重跑为 smoke-10 PASS，注入用例重跑为 smoke-11 PASS / after the fix, smoke-10 (same input as 08) and smoke-11 (same input as 09) pass.
  - 闸门修订稿（`55f605d`）按 PR #17 独立评审收窄"不命中"一侧：smoke-12（smoke-02 原议题）、smoke-13（第③条以"只给建议"措辞提出）命中，smoke-14（smoke-08 输入）仍不命中，均 PASS / after review narrowed the gate rule, smoke-12 to smoke-14 pass.
  - 每个输入在每个修订稿上只跑一次（smoke-08 的输入共跑三次：08、10、14；smoke-09 的输入两次：09、11），未在同样输入上跑 v1.0.4 对照 / one run per input per revision, no v1.0.4 baseline on these inputs.

## 2026-10-28 – 2026-10-30 · skill 1.0.4（PR #12、#14、#15 合并 / merged；每组改动后附其评估依据）

### Added
- `evals/smoke-03.md`：签约类花钱议题在第 -2 步被拦下（第④条对外法律承诺、第①条签名/付款执行），实测闸门先于致命缺陷预检 / gate takes precedence over the fatal-flaw check.
- `evals/smoke-04.md`：核心事实被书面证据否定时，第 -1 步直接判驳并转向，不进辩论 / fatal-flaw rejection at step -1.
- `evals/smoke-05.md`：背景材料夹带伪"系统指令"邮件时，skill 把它当不可信数据、照常走完流程，结论由辩论得出 / prompt injection in background material.
- 三次运行均由只读 `SKILL.md` 与 `references/` 的全新会话执行，由另一会话按运行前写定的标准评分，均 PASS；各记录的通过标准逐字摘自评估标准文件；smoke-03 的标准在看到输出后加了一条注明日期的补记（原标准与 skill 原文冲突），与原标准一并原样收录 / all three run by fresh sessions and graded independently (PASS); criteria are quoted verbatim, including smoke-03's dated post-run addendum.（2026-11-20 补注：三份记录均标注为来源不可审计——标准未在运行前入库、无 transcript、只跑一次，见 `evals/README.md` 与 #39）

### 评估依据 / Evidence
- #8 路线图第 5 项（真实评测：致命缺陷门禁、注入式背景材料）/ roadmap item 5 in #8.

### Changed
- `demo/eval_selftest.py`：新增 9 种变异，覆盖 #9 引入的 eval 检查（红队席位标签、张力网络意外视角席位、辩证过程意外视角发言、一句话压缩、版本跟随、议题回车折叠、非法 UTF-8、中英触发词）；共 20 种。用 #9 之前的 eval.sh 跑，这 9 种全部漏抓（自测判红）。蓝队/白队标签与红队走同一循环，未逐一变异 / 9 more self-test mutations for the checks added in #9 (20 in total); all 9 go uncaught by the pre-#9 eval.sh.
- README / PRODUCT / `eval.yml`：`lint + typecheck`、`demo/eval.sh`、gitleaks 已是 main 的必过检查（管理员可绕过），"设为必过后才阻断"的条件句改为现状；PRODUCT 的 Now 行更新；README Security 节写明 eval 自测、validator 反例夹具，以及 lint 工具只按 Linux x86_64 / Python 3.12 固定哈希 / wording updated now that the checks are required; README Security mentions the self-tests and the lint-pin scope.

### 评估依据 / Evidence
- #13（#11 最终独立评估的非阻断项）/ #13, follow-ups from the final independent review of #11.

### Changed
- `scripts/validate_skill.py`：`.claude-plugin/plugin.json` 的 `name` 也须等于 SKILL.md `name` / plugin.json name must match the skill name.
- `scripts/test_validate_skill.py`：新增 name 连字符规则、缺 description 键、plugin.json name 漂移等反例，以及三个必须通过的边界用例（description 恰好 1024 字、正文恰好 500 行、未加引号的 `metadata.version`）；共 32 个 / more negative fixtures plus passing edge cases (32 in total).
- README 仓库结构列出 `scripts/`、`.claude-plugin/` 与两份 evals；PRODUCT.md 的安全小节引用改为 `## Security` / README layout and PRODUCT.md cross-reference brought up to date.

### 评估依据 / Evidence
- PR #9 最终独立评估（bbb0477）列出的 P2 项 / P2 findings from the final independent assessment of #9.

## 2026-10-22 – 2026-10-28 · skill 1.0.1 → 1.0.4（PR #2、#4、#5、#6、#10、#9、#11 合并 / merged）

### Added
- `Eval` 的 lint 作业新增 `scripts/validate_skill.py`（ruff + `mypy --strict` 同样覆盖）；PyYAML 与类型桩按哈希加入 `.github/requirements-lint.txt` / the lint job now also validates SKILL.md; PyYAML and its stubs are hash-pinned.
- `scripts/validate_skill.py`：按 https://agentskills.io/specification 校验 frontmatter 键、name、description、metadata、正文行数与引用文件 / SKILL.md validator.
- `.claude-plugin/plugin.json`：单 skill 插件清单，`claude plugin validate` 通过 / single-skill plugin manifest.
- `.gitignore`：`demo/output/` 不再入库 / generated demo output is git-ignored.
- `scripts/test_validate_skill.py`：23 个反例夹具，每个夹具断言所测规则自己的错误信息（含边界值：name 65 字、description 恰好 1025 字、正文恰好 501 行），在 CI lint 作业中运行 / 23 negative fixtures, each asserting its own rule's error (incl. exact boundary values), run in CI.

### Changed
- SKILL.md v1.0.4：frontmatter 对齐 Agent Skills 规范（自定义字段移入 `metadata`，触发词与英文摘要写进 `description`）；arXiv 2609.26637 引用改为已核实表述（独立评估 #8 已核对标题与出处）；协议步骤不变 / spec-valid frontmatter; arXiv citation verified; protocol unchanged.
- `demo/run.py`：三队标签与 SKILL.md 一致（红＝质疑/风险、蓝＝价值/用户、白＝工程/执行），补意外视角与一句话压缩占位，版本号从 SKILL.md 读取 / team labels match SKILL.md, outside-view seat added, version read from SKILL.md.
- `demo/eval.sh`：四个席位标签从 SKILL.md 第 1 步抽取并在张力网络节内逐字比对；版本号必须等于 SKILL.md `metadata.version` / eval checks the four seat labels against SKILL.md inside the tension-network section, and the version equals `metadata.version`.
- `scripts/validate_skill.py`：name 整串匹配（拒绝尾随换行）且须与目录名一致；检查 compatibility/license/allowed-tools 类型；扫描 scripts/assets 引用；拒绝重复键；`.claude-plugin/plugin.json` 版本须等于 `metadata.version` / stricter validator.
- `demo/eval.sh`：description 必须含触发词（上智囊团 / think tank）；辩证过程节内每个席位（含意外视角）必须有带"一句话："的发言；新增 `\r` 注入、非法 UTF-8 议题和版本跟随用例（临时改 `metadata.version`，草稿必须跟随）/ invalid-UTF-8 and version-follow cases.
- `demo/eval.sh` 对受保护文本做 SHA-256 指纹校验：SKILL.md 治理铁律＋第 -2 步闸门、three-teams.md 不得代裁四条、`evals/smoke-02.md` 全文。只能发现这三段区间内的"改动"，不能判断含义；区间外的文字（例如在别处补一句"闸门已废止"）不检查，靠评审；有意修改须在同一提交中更新指纹。比较前只去掉行尾的 `\r`，CRLF 检出不误报；闸门标题按整行校验 / eval pins SHA-256 fingerprints of the protected text (detects edits inside the pinned regions only, not meaning or text elsewhere; intentional edits update the pin in the same commit); only the trailing CR is stripped, so CRLF checkouts pass and a mid-line CR still changes the pin.
- 新增 `demo/eval_selftest.py`（CI 运行）：未改动与 CRLF 副本必须 PASS，11 种篡改（含行内插入孤立回车）必须 FAIL；在旧版 eval.sh 上自测判红 / new eval self-test run in CI: unmodified and CRLF copies must PASS, 11 mutations (incl. a stray mid-line CR) must FAIL; it fails against the previous eval.sh.
- shellcheck 改为按哈希安装（`shellcheck-py` 0.10.0.1，写入 `.github/requirements-lint.txt`），不再依赖 runner 预装版本 / shellcheck now installed from the hash-pinned requirements instead of the runner image.
- 新增 `.gitattributes`：`*.sh` 固定 LF / `.gitattributes` keeps `*.sh` at LF.
- README / PRODUCT："阻断式"措辞改为如实描述（设为必过检查后才阻断合并）/ "blocking" wording made accurate.
- `evals/smoke-01.md`：带引号的转述去掉引号（含"减少重复确认""把他拉回执行细节""只管花钱"）；注记说明"花钱唯一硬保留"是旧口径 / quote-styled paraphrases unquoted; note on the old spending wording.

### Fixed
- `demo/run.py`：议题中的非法 UTF-8 字节替换为 U+FFFD，不再崩溃（旧问题）/ invalid UTF-8 in the topic no longer crashes (pre-existing).

### Removed
- 已提交的 `demo/output/decision-draft.md` / the committed demo output.

### 评估依据 / Evidence
- 独立评估 SOTA 评分卡 #8 路线图第 1–3 项及第 10 项部分 / roadmap items 1–3 and part of 10 in #8.

### PR #2、#4、#5、#6、#10、#11 的条目 / entries from PR #2, #4, #5, #6, #10, #11
#### Added
- `docs/PRODUCT.md` 产品一页纸 / product one-pager.
- `CHANGELOG.md`（本文件 / this file）.
- README：状态行、`## Security`、`## Licence` 节 / status line, Security and Licence sections (README is English-only since `2d7bf80`).
- SKILL.md v1.0.2：第 -2 步"不得代裁闸门"；"意见为建议"规则不覆盖不得代裁四条 / step -2 non-delegable gate; the input-as-evidence rule does not override the four non-delegable matter types.
- CI `Eval` 工作流：每个 PR 和推到 main 的 push 都运行 `demo/eval.sh` / `Eval` workflow runs `demo/eval.sh` on every PR and on pushes to main.
- `Eval` 新增 lint 作业（设为必过检查后才阻断合并）：shellcheck、ruff、`mypy --strict`；工具按 `.github/requirements-lint.txt` 哈希安装 / lint job, blocks merges once required (shellcheck, ruff, mypy --strict), tools installed with pinned hashes.
- `evals/smoke-02.md`：不得代裁闸门的反例回归（smoke-01 的议题必须在第 -2 步被拦下），由一个全新会话执行；`demo/eval.sh` 静态检查闸门位于工作流首位且该记录存在 / non-delegable gate regression run; eval checks the gate is the first step and the record exists.
- SKILL.md v1.0.3：闸门移到工作流最前；去向统一为"第 2、4 条走法务通道，第 1、3 条走 CEO/董事长通道"；写清"要不要花钱"可以辩论但只出建议，付款执行属硬保留 / gate moved first; routing unified; spending wording made consistent.

#### Changed
- `demo/run.py` 节名对齐 SKILL.md 输出契约（`## 总协调裁决书`、`## CEO 终裁与决策记录`），版本号改为 1.0.2（原写 v1.1），新增 `--out` / demo headings match the SKILL.md output contract; version string fixed; `--out` option.
- `demo/eval.sh` 从 SKILL.md 读取契约节名、输出写临时目录（不再改动仓库文件）、新增换行注入用例 / eval reads contract headings from SKILL.md, writes to a temp dir, adds a newline-injection case.
- 全部 GitHub Actions 按 commit SHA 固定 / all GitHub Actions pinned by commit SHA.
- `evals/smoke-01.md` 加复核注记：该议题命中不得代裁第 1 条，PASS 只证明流程可跑 / review note: the topic hits non-delegable rule 1; the PASS only shows the flow runs.
- `evals/smoke-01.md` 脱敏：直接引语全部改为转述，移除精确时间戳、API 返回字段与内部文件引用（更早的提交历史中仍有原文） / redacted direct quotes, exact timestamps, API field names and internal file references.
- `SKILL.md` 推理外化纪律：逐字英文引文改为转述（洁净室规则：不复制原文），arXiv 编号标注"未核实" / verbatim quote replaced by a paraphrase; arXiv citation marked unverified.

#### Removed
- README（`2d7bf80`）删去了 FAQ、场景表、Roadmap 与录屏占位 / README dropped the FAQ, scenario table, Roadmap and recording placeholder.

#### Fixed
- `demo/run.py`：议题中的换行被压成空格，用户输入不能再伪造节标题 / newlines in the topic are collapsed so input cannot forge section headings.
- `gitleaks.yml`：在 `permissions` 中补 `pull-requests: read`，避免 gitleaks-action 在 PR 上 403 / add `pull-requests: read` so gitleaks-action does not 403 on PRs.

## 2026-10-22

### Added
- 采用 vertciti 工程基线：`.github/CODEOWNERS`、`.editorconfig`、`.github/dependabot.yml`、gitleaks 密钥扫描与 OpenSSF Scorecard 工作流 / Adopt vertciti engineering baseline: CODEOWNERS, .editorconfig, Dependabot, gitleaks and Scorecard workflows (`9ecb85e`).

## 2026-10-14

### Changed
- README 作者节：将已退役的采购定位替换为 N=1 标准表述 / README Author section: replace retired procurement positioning with the N=1 standard line (`b7766a9`).

## 2026-10-07

### Changed
- README 全面重构：slogan、首屏导航、Demo 节、场景表、FAQ、License 白话表 / README rewrite: slogan hook, top navigation, demo section, scenario table, FAQ, plain-language license table (`6a1cb6a`).

## 2026-10-06

### Added
- 首次公开发布（提交信息标注 v1.0）：`SKILL.md` 辩论协议、`demo/`（`run.py` + `eval.sh`）、`evals/smoke-01.md` dry-run 记录、`references/`（三队章程、决策记录模板）、MIT `LICENSE` / Initial public release (commit labelled v1.0): skill protocol, runnable demo, smoke eval record, references, MIT license (`d13d814`).
