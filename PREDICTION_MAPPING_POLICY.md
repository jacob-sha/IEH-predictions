# Prediction Mapping Policy / 预测档案映射规则

[Home / 首页](./README.md) · [Index / 索引](./Prediction%20Archive%20Index.md#prediction-records) · [Mapping policy / 映射规则](./PREDICTION_MAPPING_POLICY.md) · [Template / 模板](./PREDICTION_TEMPLATE.md)

[中文理论](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/README.md) · [English theory](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/README_EN.md) · [Glossary / 术语](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/glossary/README.md) · [Theory map / 理论地图](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/THEORY_MAP.md) · [Registry / 推论登记表](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/COROLLARY_REGISTRY.md)

## Stable references / 稳定引用

Use `PA-XX` for a prediction and the registry ID for a corollary. Keep both IDs and existing filenames stable across translations and revisions. A prediction can address several corollaries. A link identifies a theoretical connection and carries no evidence rating.

预测按 `PA-XX` 编号，推论采用主仓登记的稳定 ID。翻译与修订保留编号和文件名。一项预测可以关联多个推论，映射本身不表示证据强度。

| Field | Meaning |
|---|---|
| `primary_corollaries` | The corollary most directly tested, illustrated, or predicted by the document. |
| `supporting_corollaries` | Corollaries that provide supporting mechanisms or secondary explanations. |
| `related_corollaries` | Corollaries conceptually related to the prediction, but not the main focus. |
| `legacy_corollary_refs` | Older references using Roman numerals, Chinese ordinal names, or earlier titles. |

中文对应：

| 字段 | 含义 |
|---|---|
| `primary_corollaries` | 该预测最直接验证、呈现或对应的推论。 |
| `supporting_corollaries` | 为该预测提供支持机制或次级解释的推论。 |
| `related_corollaries` | 与该预测概念相关，但不是核心验证对象的推论。 |
| `legacy_corollary_refs` | 使用旧罗马数字、中文序号或旧标题的历史引用。 |

[PA-01](./Prediction%20Archive%20Index.md#pa-01) · Mars Silicon Speciation / 火星具身 AI 的异域成种。The following fields follow the record, including its historical references. / 以下按档案原分组列示，旧称以原文为准。

```yaml
primary_corollaries: [C09-SC]
supporting_corollaries: [C07-ASI, C08-IR]
related_corollaries: [C05-PBP, C06-SPP]
legacy_corollary_refs: ["Corollary V", "Corollary VII", "Corollary VIII", "Corollary IX"]
```

Keep legacy lists when roles are unspecified. PA-08 and PA-09 list related corollaries only. Record changes of interpretation separately from the original mapping. The following IDs reserve research topics and must carry the **Placeholder** label.

原档案未区分主次时保留原分组。例如 PA-08、PA-09 只列相关推论。新解释与原映射分开记录。下列编号仅保留研究方向，引用时标注 **Placeholder（占位）**。

| ID | Topic | 方向 |
|---|---|---|
| C12-GOV | Social Governance Reconstruction Before ASI | ASI 之前的社会治理范式重构 |
| C13-WAR | Warfare Transformation Before ASI | ASI 之前的战争范式重构 |
| C14-EDU | AI Education and Information Existence | AI 教育重构与信息存在性培育 |

## Time and terminology / 时段与术语

In IEH, ASI means **Autonomy of Silicon-based Intelligence**. *Before ASI* covers the period from the emergence of AI until autonomy. [Pre-ASI](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/glossary/GLOSSARY_EN.md#pre-asi) covers only the interval after Silicon-based Intelligence has formed its own Information Existence Right (IER) and before autonomy. Physical self-maintenance alone cannot establish ASI.

ASI 专指**硅基智慧自治**。before ASI 泛指人工智能出现至硅基智慧实现自治之前的整个时期。[硅基智慧自治前期](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/glossary/GLOSSARY_ZH.md#硅基智慧自治前期pre-asi)（Pre-ASI）仅指已形成自身信息存在权、尚未实现自治的阶段。物理自维持能力本身不足以证明自治。

Keep earlier wording in historical passages. PA-02 and PA-07–09 explain the earlier broad usage in place. In PA-10–12 and PA-14, `legacy_phase` preserves the original label, and `phase` gives the wider context. Eligibility remains specific to each record.

历史段落保留原用语。PA-02、PA-07 至 PA-09 已就旧称作出时段说明。PA-10 至 PA-12、PA-14 用 `legacy_phase` 保留旧标签，`phase` 标明广义背景。适用前提仍以每篇原判据为准。

## Record relationships / 档案关系

| Field | Meaning | 含义 |
|---|---|---|
| `related_to` | General reference | 一般关联，不推定因果 |
| `primary_extension_of` | Main record extended by this prediction | 本预测主要扩展的原档案 |
| `distinct_from` | Nearby claim or phenomenon to distinguish | 需要区分的相近主张或现象 |
| `refines` | Earlier prediction made more specific here | 本项细化的既有预测 |
| `refined_by` | Later prediction or corollary that clarifies this record | 进一步细化本项的预测或推论 |
| `overlaps_with` | Shared observation or mechanism | 共享部分观察对象或机制 |
| `supersedes` | Explicit replacement with the previous version retained | 有明确依据的替代，仍须保存旧版 |

Examples / 示例：PA-12 `primary_extension_of` PA-03 · PA-13 `refines` PA-10 · PA-15 `overlaps_with` PA-06 and PA-12.

<a id="status"></a>

## Prediction status / 预测状态

| Dimension | Values | 含义 |
|---|---|---|
| Tracking / 管理 | Active · Archived | 正在追踪 · 已归档 |
| Evidence / 证据 | Unverified · Unresolved · Partially Supported · Supported · Weakened · Falsified | 尚未验证 · 结果未决 · 部分支持 · 支持 · 削弱 · 证伪 |
| Version / 版本 | Original · Revised · Superseded | 初版 · 修订版 · 已被后续版本替代 |

Use separate fields for new records. Unverified means an adequate test has yet to be completed. Unresolved means the available results cannot settle the claim. Preserve existing labels and qualifiers verbatim. A single evidence entry has its own assessment and cannot automatically change the rating of the prediction.

新档案分项填写。尚未完成充分检验时用 Unverified，已有结果仍无法判断时用 Unresolved。既有档案保留原状态及其限定语。单条证据的评价不自动改变整项预测的评级。

<a id="preservation"></a>

## Historical integrity / 历史记录保护

1. Preserve the original claim, theoretical baseline, dates, observation windows, exclusions, tests, ratings and history. Link to a fixed commit before substantive revision.

   保留原命题、理论基线、日期、观察窗口、排除条件、判据、评级与历史。实质性修订前链接固定版本。
2. Log terminology and navigation edits separately. Changes to scope, mechanism, thresholds or tests need a version, rationale and effective date. Track the new claim prospectively.

   术语与导航维护另记。改变范围、机制、阈值或判据时，注明版本、理由及生效日期，从生效日独立追踪。
3. Separate local creation, Git commit, first public disclosure and preregistration. Keep the original date precision. Leave unknowns unspecified.

   区分本地建档、Git 提交、首次公开和实验预注册。保留原日期精度，不补造未知信息。
4. Earlier observations form a baseline. Do not count them retrospectively as hits for a new prediction or a new version. Preserve independent tests and their original deadlines.

   先行材料作为基线，不倒算为新预测或新版命中。各项独立检验分别保留原期限。
5. Distinguish missing prerequisites, insufficient access and inconclusive tests from falsification. Apply each record’s own decision rules.

   前提未满足、无法取得检验材料、结果未决与证伪分别处理。按各档案自身的判定规则评价。

<a id="publication"></a>

## Writing a prediction / 预测档案的写法

Give each prediction a title that conveys the central idea. A scene, an observation or a question can lead into the argument. Bring the most original insight forward and show how it leads to a testable claim. Readers should be able to follow the reasoning and check the record independently.

题名直接点明核心思想。可以从故事、现象或问题写起，把最有价值的见解放在前面，顺着问题展开推演，落到可以检验的预测。每篇档案都应当让读者独立读懂，也便于研究者逐项复核。

<a id="workflow"></a>

## Revising one prediction / 单项预测协作流程

[PA-15 中文](./PA-15-EIC-Driven-Embodied-Exploration-CN.md) · [PA-15 English](./PA-15-EIC-Driven-Embodied-Exploration-EN.md) · [Writing template / 写作模板](./PREDICTION_TEMPLATE.md#structure) · [Acceptance / 验收](#acceptance)

Use PA-15 v0.5 as an editorial example. Keep each prediction’s own hypothesis, strength, tests and time frame. Work on one ID at a time. Resume at the last approved step and follow the author’s current instructions.

以 PA-15 v0.5 为行文和协作范例。各篇沿用自身的命题、预测力度、判据及时段。一次集中处理一个编号，从作者已审定的断点接续，具体范围以当次授权为准。

| Step / 步骤 | Work and review point | 工作及审阅节点 |
|---|---|---|
| 1 · Baseline / 原稿 | Read both editions, the index, revision history and fixed snapshots. Record both repositories’ HEADs and outstanding changes. Identify the original claim and what must be preserved. | 通读两语原档、索引、修订记录及固定快照。记录双仓基线与未提交改动，列出原始命题和保留项。 |
| 2 · Analysis / 审校 | Check the thesis, relevant corollaries, Glossary, map, registry and neighboring predictions. Present valuable passages, gaps, repeated reasoning, title options and proposed changes before rewriting. | 对照立论、相关推论、术语表、理论地图、推论注册表和相邻预测。先列原稿亮点、逻辑缺口、重复论述、题名及修改建议。 |
| 3 · Chinese / 中文 | Discuss the reasoning first. Present the full Chinese draft for review, then revise only the agreed passages. Recheck distinctions, uncertainty and testability before approval. | 先推敲核心思想，再在对话中给出中文全文。此后只改议定部分，复核概念、推断力度及可证伪性，由作者定稿。 |
| 4 · English / 英文 | Translate the approved text paragraph by paragraph. Match terminology, headings, tables, qualifiers, dates and decision rules. | 依据中文定稿给出英文全文，逐段核对术语、标题、表格、限定词、日期和判据。 |
| 5 · Evidence / 证据 | Review the full evidence collection and both matrices. Revisit primary sources, including adverse findings. Propose a revised progress section and a verdict for each claim. | 遍查既有笔记及双语矩阵，回溯原始来源，主动寻找反证。逐项说明证据增量和判断，给出证据与研究进展修订稿。 |
| 6 · Reconcile / 合稿 | After author review, mirror the approved evidence changes in both editions and both revision logs. Report any proposed change to criteria or rating separately. | 作者审定证据补充后，同步两语正文及修订记录。任何判据或评级变化单列审议，不能随润色带入。 |
| 7 · Integration / 同步 | Once authorized, replace only the selected pair. Update the index, cross-references and retrieval inputs. Run the checks below and report exceptions. | 获准后只替换目标档案，更新索引、关联及检索入口。按下列清单验收，列明未通过或未执行的检查。 |
| 8 · Delivery / 交付 | Commit only as authorized. Give each repository a clear summary and description. Report commits, local status, remaining changes and the next review point. | 按授权分别提交。摘要点明编号和核心变化，详细说明理由、证据增量、保持不变的判据及验收结果。报告提交号、本地状态、遗留改动和下一断点。 |

Approval of text alone does not authorize repository edits. A local commit does not authorize a push, deployment, upload, tag, release or DOI submission. State the completed step and any outstanding authorization when handing off.

文字定稿不自动授权写仓。本地提交不自动授权推送、部署、上传、创建标签、发布或提交 DOI。交接时说明已完成的步骤与待授权事项。

<a id="evidence-review"></a>

## Evidence review / 证据复核

Compare the event or experimental period, first disclosure, prediction date, effective version and preregistration separately. Check whether the study measured the predicted object under the stated controls. Distinguish earlier background, overlapping research, later observations and direct prospective tests. Treat methods as methods. Record what would change the assessment.

分别核对事件或实验时间、来源首发、预测提出、适用版本生效及预注册时间。核查研究实际测量的对象和控制条件，区分先行背景、同期重叠、后续观察和直接前瞻检验。实验方法只作方法参考，并写明还缺什么证据才能改变判断。

For example, [Note 052](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/evidence-notes/052-openai-eim1-collective-identity-and-attempted-cross-host-transmission.md) covers two reports of one EIM-1 event. It offers a behavioral lead for one branch of PA-15 P1. A proposed test, a completed experiment and a causal finding carry different weight. Neither P2 nor P3 follows from this observation.

例如，052 的两份报告记录同一 EIM-1 事件，只为 PA-15 的 P1 中一个分支提供行为线索。提出检验、实施实验和识别因果关系须分开判断。不能据此推定 P2 或 P3 成立。

Keep the detailed source analysis in the main repository. Link the note and primary source, identify the common event and cite the version or section. Distinguish evidence labels from [record status](#status) and preserve the matrix’s historical cutoff.

详细来源分析保留在主仓。档案链接笔记和原始来源，注明同源事件及所引版本或章节。单条材料的评价与[整项预测状态](#status)分开，保留矩阵既有审查截止日。

<a id="acceptance"></a>

## Integration and acceptance / 同步与验收

- [ ] **Original record / 原始记录** — Compare the pair with the frozen version. Check all branches, populations, directions, thresholds, windows, exceptions and negative results. / 对照固定版本，核验分支、对象、方向、阈值、窗口、例外和负结果。
- [ ] **Index / 索引** — Match the five-column entry, review note, forward and reverse mappings, research links and search terms. Keep one ID, two files, existing paths and anchors. / 核对五列索引、复核说明、正反向映射、研究关联和检索词。一个编号对应两份语言档案，保留旧路径和锚点。
- [ ] **Retrieval / 检索** — Query the ID, both titles, old titles and filenames. Inspect the returned claims, falsifiers and source lines. Test similar terms and invalid IDs. / 实测编号、双语新旧题名和文件名，检查命题、证伪条件与来源行。反测相近术语及无效编号。
- [ ] **Scope / 范围** — Compare Git diffs, staged paths and unrelated changes. Confirm that other predictions, notes, historical assessments and release preparations remain intact. / 检查差异、暂存路径及原有改动，保护其他预测、笔记、历史评价和版本准备成果。

Run the main repository’s [maintenance workflow](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/WORKFLOW.md) from its root. Use `python -B scripts/maintain_ieh.py plan` to inspect dependencies. For a pre-commit rehearsal, run `refresh --preview` followed by `audit --preview` in an isolated copy. These commands use the same script. A preview is local only.

在主仓根目录执行 `python -B scripts/maintain_ieh.py plan` 检查依赖。提交前演练在隔离副本中用同一脚本依次执行 `refresh --preview` 和 `audit --preview`，预览产物不得作为正式索引。

When authorized, commit the prediction sources first. The main manifest pins the prediction HEAD. Run `python -B scripts/maintain_ieh.py refresh` and `python -B scripts/maintain_ieh.py audit` against that commit, then review the reader and machine diffs before committing them. Never hand-edit generated JSON. If synchronization is deferred, identify the pending snapshot explicitly.

获准后先提交预测仓源文件。主仓清单锁定预测仓 HEAD，须依据真实提交依次运行 `python -B scripts/maintain_ieh.py refresh` 和 `python -B scripts/maintain_ieh.py audit`，复核阅读版和机器数据差异后再提交主仓。勿手改生成的 JSON。如暂缓同步，交接时明确待更新的快照。
