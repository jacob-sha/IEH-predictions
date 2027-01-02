# Prediction Mapping Policy / 预测档案映射规则

先读 [AGENTS.md](AGENTS.md) 的五项保护。下列步骤只在已授权的范围内执行，未获改稿授权时仅分析并提交建议供作者审阅。 / Read the five safeguards in AGENTS.md first. Without specific author approval, review only.

[Home / 首页](./README.md) · [Index / 索引](./Prediction%20Archive%20Index.md#prediction-records) · [Mapping policy / 映射规则](./PREDICTION_MAPPING_POLICY.md) · [Template / 模板](./PREDICTION_TEMPLATE.md)

[中文理论](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/README.md) · [English theory](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/README_EN.md) · [Glossary / 术语](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/glossary/README.md) · [Theory map / 理论地图](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/THEORY_MAP.md) · [Registry / 推论登记表](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/COROLLARY_REGISTRY.md)

## Stable references / 稳定引用

Keep the prediction ID and registry IDs stable. A prediction can address several corollaries. A theoretical link carries no evidence rating.

预测沿用稳定编号，推论沿用主仓登记的 ID。一项预测可以关联多个推论，映射本身不表示证据强度。

<a id="filenames"></a>

### Filename review / 文件名复核

Review the actual filenames against the approved titles for every revision and every new record. Record the decision to retain or rename. Use one concise English stem that captures the central idea, with `PA-XX-Short-English-Stem-CN.md` and `PA-XX-Short-English-Stem-EN.md`. Display the full title in the reader’s language in the index. Keep versions out of filenames.

新增或重审时，必须核对实际文件名与定稿题意，说明保留或更名的理由。双语共用概括核心思想的简短英文名，格式为 `PA-XX-英文简称-CN.md` 和 `PA-XX-英文简称-EN.md`。索引用各自语言的完整题名，文件名不含版本号。

If a rename is approved, move both files together and update live links throughout the archive. Preserve historical commit URLs verbatim and retain legacy heading anchors. In [Search terms](./Prediction%20Archive%20Index.md#search-terms), keep both former titles and add the old English stem and filenames as separate `Title: …` aliases. Check both editions, current and former queries, and pinned sources. Old moving URLs may break. Log pending external updates for joint review.

更名获准后同时改动两份实际文件，更新全仓现行链接。保留原提交固定链接及旧标题锚点。在[历史检索词](./Prediction%20Archive%20Index.md#search-terms)中保留双语旧题，将旧英文简称和文件名分别按 `Title: …` 收录。复核双语互链、新旧名检索及固定引用。旧分支地址可能失效，跨仓待同步项留待统一审查。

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

Keep earlier wording in historical passages. PA-02 and PA-07–09 explain the earlier broad usage in place. In PA-10–12 and PA-14, `history.legacy_phase` preserves the original label, and `stage` gives the wider context. Eligibility remains specific to each record.

历史段落保留原用语。PA-02、PA-07 至 PA-09 已就旧称作出时段说明。PA-10 至 PA-12、PA-14 用 `history.legacy_phase` 保留旧标签，`stage` 标明广义背景。适用前提仍以每篇原判据为准。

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

<a id="section-viii"></a>

## Section VIII · Theory and related predictions / 第八节 · 理论依据与预测关联

Apply this guidance when adding or revising any record. Follow [PA-14 中文](./Prediction%20Archive%20Index.md#pa-14) and [PA-15 English](./Prediction%20Archive%20Index.md#pa-15) for examples. Keep the equivalent discussion in a different section if the structure warrants it.

新增或重审时均适用。参照 PA-14、PA-15 第八节。各篇结构可灵活调整，以下内容放在承担同一功能的章节即可。

1. **Basis / 理论依据** — Identify the main corollary and the inference it supports. Briefly distinguish supporting theory, limits of applicability and later conjectures. / 先说明主要推论如何引出本篇命题，再简述支持依据、适用边界及新增猜测的理论来源。
2. **Contribution / 独立增量** — In a few connected paragraphs, identify this record’s distinct question and what the same observation cannot establish. Cite only essential neighbors by stable PA ID using the index anchors. / 用几个短段说清本篇独立研究什么、共用的观察不能证明什么。只点明必要的相邻预测，以稳定编号链接索引锚点。尚未审定的相邻稿仅依据现有记录，不预判修订结果。
3. **Maintenance / 集中维护** — Keep full titles, filenames, mapping tables and changing assessments in their canonical records, metadata and index. Preserve documented relations even when shortening the text. Regenerate machine data from sources. / 完整题名、文件名、映射表和动态评价在对应档案、元数据及索引中维护。正文不逐篇复述其他预测的机制、判据或进度。删减表格时保留已记录的关系，机器数据从源文件生成。
4. **Review / 复核** — Check paragraph alignment, roles, bidirectional mappings, anchors and the distinction between original tests and later interpretation. Keep the original scope, strength, windows, evidence ratings and history. / 逐段核对双语、角色、正反向映射、链接及原始判据与后续解释的界限。保留原范围、力度、窗口、证据评级和历史。本篇之外的问题留待交叉审查。

After a batch of revisions, review the archive for overlap and gaps, terminology and stages, shared evidence, cross-repository references, retrieval and readability. Record proposed substantive changes separately for author review. For future records repeat the relevant checks on affected links.

批量修订后统一交叉审查，检查独立性与覆盖缺口、术语及阶段、同源证据、跨仓引用、双语阅读及检索。实质性调整另列作者审阅。以后新增档案时复核受影响的关联。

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

<a id="prose"></a>

### Length and paragraphs / 篇幅与分段

Apply these rules from the first draft through final review in both languages, including drafts shown in chat. / 中英文新增、修订和续接均适用，从对话初稿到定稿逐次检查。

- **Focus / 聚焦** — Open directly with the question or one brief example. Develop each point where it belongs. Cut repeated questions, background, conclusions and summaries that duplicate tables. / 开头用一个问题或简短实例直入主题，避免散文化铺陈和连续设问。每个论点在最合适的地方讲清，删去重复背景、结论和照抄表格的复述。
- **Paragraphs / 分段** — Keep related sentences together around one idea. Break long paragraphs at a change in reasoning. Avoid routine one-sentence paragraphs and excessive subheadings. Let a key prediction or definition stand alone when useful. / 一段集中讲一个核心意思，把意思相近、推理相连的几句话合成一段。段落过长时在推理转折处分开，避免一句一段和过密的小标题。关键预测或定义可按需独立成段。
- **Review / 复读** — Read the draft for flow, merge fragments and split dense passages. Preserve the reasoning, qualifications, tests, counterevidence, citations, ratings, history and extraction headings. / 交付前通读，合并碎段、拆开长段。精简时保留必要推演、限定条件、判据、反证、出处、评级、历史和机器提取标题。

<a id="workflow"></a>

## Revising one prediction / 单项预测协作流程

[Full evidence review / 全库证据复核](./PREDICTION_MAPPING_POLICY.md#evidence-review) · [Section VIII / 第八节](./PREDICTION_MAPPING_POLICY.md#section-viii) · [PA-15 中文](./PA-15-Intrinsic-Motivation-for-Scientific-Exploration-CN.md) · [PA-15 English](./PA-15-Intrinsic-Motivation-for-Scientific-Exploration-EN.md) · [Writing template / 写作模板](./PREDICTION_TEMPLATE.md#structure) · [Acceptance / 验收](#acceptance)

Use PA-15 v0.5 as an editorial example. Keep each prediction’s own hypothesis, strength, tests and time frame. Work on one ID at a time. Resume at the last approved step and follow the author’s current instructions.

以 PA-15 v0.5 为行文和协作范例。各篇沿用自身的命题、预测力度、判据及时段。一次集中处理一个编号，从作者已审定的断点接续，具体范围以当次授权为准。

| Step / 步骤 | Work and review point | 工作及审阅节点 |
|---|---|---|
| 1 · Baseline / 原稿 | Read both editions, the index, revision history and fixed snapshots. Check both filenames against the titles. Record both repositories’ HEADs and outstanding changes. Identify the original claim and what must be preserved. | 通读两语原档、索引、修订记录及固定快照。核对双语实际文件名与题意。记录双仓基线与未提交改动，列出原始命题和保留项。 |
| 2 · Full evidence review / 全库复核 | [Read every note and both matrices](#evidence-review). Trace relevant primary sources, conflicting observations and shared events. | [全库复核](#evidence-review)，逐项查找正反材料、原始来源及同源事件，首份全文前完成。 |
| 3 · Analysis / 审校 | Compare the theory, Glossary, map, registry and neighboring predictions. Report strengths, gaps, title options and evidence by claim, including missing tests. | 对照理论、术语、地图、登记表及相邻预测。初审同时报告原稿亮点、逻辑问题、题名建议、证据增量及尚缺检验。 |
| 4 · Chinese / 中文 | Discuss the argument and present a full Chinese draft including Section VII and the review log. Revise agreed passages for approval. | 推敲论点后给出含第七节证据进展及复核记录的中文全文，只改议定部分，由作者定稿。 |
| 5 · English / 英文 | Translate the approved draft paragraph by paragraph. Match terms, tables, qualifiers, dates, criteria and evidence. | 依据中文定稿逐段核对英文术语、表格、限定词、日期、判据及证据。 |
| 6 · Reconcile / 合稿 | Check for new or revised sources and changes in claim scope. Reassess affected findings before approval. Reconcile Sections VII and X in both editions. Submit rating or criteria proposals separately. | 定稿前复查新增、修订材料和命题变化，补查受影响部分。同步两语第七、十节。判据及评级变更单列审议。 |
| 7 · Integration / 同步 | Once authorized, replace only the selected pair. Apply approved [filename changes](#filenames) and update links, index and retrieval inputs. Run the checks below and report exceptions. | 获准后只替换目标档案，按[文件名复核](#filenames)落实获准更名，更新链接、索引及检索入口。按下列清单验收，列明未通过或未执行的检查。 |
| 8 · Delivery / 交付 | Commit only as authorized. Give each repository a clear summary and description. Report commits, local status, remaining changes and the next review point. | 按授权分别提交。摘要点明编号和核心变化，详细说明理由、证据增量、保持不变的判据及验收结果。报告提交号、本地状态、遗留改动和下一断点。 |

Approval of text alone does not authorize repository edits. A local commit does not authorize a push, deployment, upload, tag, release or DOI submission. State the completed step and any outstanding authorization when handing off.

文字定稿不自动授权写仓。本地提交不自动授权推送、部署、上传、创建标签、发布或提交 DOI。交接时说明已完成的步骤与待授权事项。

<a id="evidence-review"></a>

## Evidence review / 证据复核

**Required on every initial review, substantive revision and new prediction, regardless of language.** On resumption, verify the previous coverage and source revision. Reuse documented checks for unchanged inputs and claims. If coverage is missing or cannot be verified, run the full review.

**每篇初审、实质性修订及新增预测均主动执行，不分语种。** 续接时先核对上次覆盖记录和来源版本。来源及命题未变且有可核验记录的部分可复用。覆盖不明或无法核验时重新全查。

1. **Inventory / 清点** — In the sibling `Information-Existence-Hypothesis` repository, enumerate all current notes under `evidence-notes/`, reconcile with its README and read `IEH_EVIDENCE_MATRIX_ZH.md` and `IEH_EVIDENCE_MATRIX_EN.md`. Record date, HEAD, local differences, note count, IDs, omissions and matrix cutoffs. / 动态清点全部笔记并核对目录、双语矩阵。记录复核日、主仓提交、相关本地差异、实际篇数、编号、遗漏和矩阵截止日。不能写死篇数或以最大编号代替篇数。
2. **Screen / 全文筛查** — Screen every note in full against each original claim and later conjecture. Use bilingual terms, aliases, mechanisms, outcomes and alternatives. Read candidates closely and check original sources, including successful safeguards and negative results. / 全文筛查所有笔记，覆盖中英文术语、新旧称谓、机制、结果和替代解释。不能只查标题、已有映射或原稿引用。精读相关笔记，回溯一手来源，主动查找削弱、反驳及防护有效的材料。
3. **Assess / 判断** — Compare each finding with the original tests and dates below. Separate direct tests, mechanism clues, background and exclusions. Assess support, weakening, falsification or remaining uncertainty for each claim. Track later conjectures separately. / 逐项核对原始判据、时间和同源关系。区分直接检验、机制线索、背景及排除项，说明能否支持、削弱或证伪，尚缺哪些条件。新增猜测单列，原评级及历史不随编辑改写。
4. **Report / 交付** — Give coverage and gaps in the initial report. In Section VII summarize material changes, counterevidence, note IDs, primary sources and limits. In Section X record the review date, scope and outcome, even if no new qualifying evidence emerged. Flag unavailable sources or language discrepancies. / 初审列出覆盖和缺项。第七节按命题写证据增量、反向结果、笔记编号、一手来源及局限。第十节记复核日期、范围和结论。无新增合格证据也须说明。来源不可核验或两语冲突应明确列出，不把未检验当作证伪。

Compare the event or experimental period, first disclosure, prediction date, effective version and preregistration separately. Check whether the study measured the predicted object under the stated controls. Distinguish earlier background, overlapping research, later observations and direct prospective tests. Treat methods as methods. Record what would change the assessment.

分别核对事件或实验时间、来源首发、预测提出、适用版本生效及预注册时间。核查研究实际测量的对象和控制条件，区分先行背景、同期重叠、后续观察和直接前瞻检验。实验方法只作方法参考，并写明还缺什么证据才能改变判断。

For example, [Note 052](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/evidence-notes/052-openai-eim1-collective-identity-and-attempted-cross-host-transmission.md) covers two reports of one EIM-1 event. It offers a behavioral lead for one branch of PA-15 P1. A proposed test, a completed experiment and a causal finding carry different weight. Neither P2 nor P3 follows from this observation.

例如，052 的两份报告记录同一 EIM-1 事件，只为 PA-15 的 P1 中一个分支提供行为线索。提出检验、实施实验和识别因果关系须分开判断。不能据此推定 P2 或 P3 成立。

Keep the detailed source analysis in the main repository. Link the note and primary source, identify the common event and cite the version or section. Distinguish evidence labels from [record status](#status) and preserve the matrix’s historical cutoff.

详细来源分析保留在主仓。档案链接笔记和原始来源，注明同源事件及所引版本或章节。单条材料的评价与[整项预测状态](#status)分开，保留矩阵既有审查截止日。

<a id="acceptance"></a>

## Integration and acceptance / 同步与验收

- [ ] **Prose / 行文** — [Check length and paragraphs](#prose) in each language. / 逐语检查开头、重复论述、零碎分段及过长段落，确认精简未改变原意。
- [ ] **Evidence / 证据** — [Coverage verified](#evidence-review), counterevidence considered, each claim assessed, bilingual progress and history reconciled. / 已核验全库覆盖，查找反证，逐项判断，同步双语进展与历史。
- [ ] **Original record / 原始记录** — Compare the pair with the frozen version. Check all branches, populations, directions, thresholds, windows, exceptions and negative results. / 对照固定版本，核验分支、对象、方向、阈值、窗口、例外和负结果。
- [ ] **Index / 索引** — Match the five-column entry, review note, forward and reverse mappings, research links and search terms. Check the paired filenames, stable ID, legacy anchors and fixed references. / 核对五列索引、复核说明、正反向映射、研究关联和检索词。一个编号对应两份语言档案，核对文件名、旧锚点和固定引用。
- [ ] **Retrieval / 检索** — Query the ID, both titles, old titles and filenames. Inspect the returned claims, falsifiers and source lines. Test similar terms and invalid IDs. / 实测编号、双语新旧题名和文件名，检查命题、证伪条件与来源行。反测相近术语及无效编号。
- [ ] **Scope / 范围** — Compare Git diffs, staged paths and unrelated changes. Confirm that other predictions, notes, historical assessments and release preparations remain intact. / 检查差异、暂存路径及原有改动，保护其他预测、笔记、历史评价和版本准备成果。

<a id="maintenance"></a>
### Shared records / 双语共享记录

One stable ID identifies both editions. Maintain archive identity in [identity.json](./identity.json), facts in one [record](./metadata), and approved claims and references in the two articles. Distinguish the stage, research topic, original observation window, additional tests and review dates. A null rating is not rated. Track later claims from their own dates. Preserve language-specific first commits. Retain former labels for lookup, including historical Pre-ASI, without adding eligibility requirements.

同一编号共用一份元数据。作者与理论来源由 identity.json 提供，判据以双语正文为准。阶段、主题、原始观察窗口、后增检验及复核日期独立记录。未评级保留空值。新增命题独立起算。两语首次入库日期可以不同，历史 Pre-ASI 及旧名仅供回查。

1. Review / 复核 — Read the complete evidence set and both matrices. Review affected links and the earlier Git snapshots. Report rating or test changes for author review. 复核全库证据与双语矩阵、受影响的关联及 Git 历史。评级或判据变化另报作者。
2. Edit / 编辑 — Follow the [template](./PREDICTION_TEMPLATE.md#blank-template). Preserve old title anchors, Section X, locale-specific notes and original links. Check the scope of any change to the body before recording its new digest. 依模板维护共同事实及语言差异。保留历史锚点、第十节与原始引用，核准正文差异后再更新摘要值。
3. Verify / 检查 — Run `python -B scripts/maintain_predictions.py` without options. When authorized, use `--write` to refresh headers, navigation, tables and CSL together. Rerun without options and inspect the diff. 不带参数只读。获准后用写入模式刷新，再只读复检及核对差异。请勿手改生成表格。
4. Cite / 引用 — Link to an existing reviewed source commit. If no fixed version exists yet, use null until verified. Never infer publication from local dates or a reserved DOI. Preserve the author’s ORCID and credit third parties separately. 引用可核验的原文提交，尚无固定版本则留空。未经核验不将建档日期或预留 DOI 当作正式发表。原作者和第三方贡献分别署名。
5. Handoff / 交接 — Log both heads, evidence cutoff, unresolved links, exceptions and pending generated files. Keep theory, Glossary, evidence, ratings and unrelated local changes intact. Coordinate cross-repository changes only when authorized. 记录两仓提交、证据截止点、待核链接、例外和待生成文件。保护理论、术语、证据、评级及其他工作。另获授权再执行跨仓同步。

### Deferred cross-repository checks / 后续跨仓验收

Run the main repository’s [maintenance workflow](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/WORKFLOW.md) from its root. Use `python -B scripts/maintain_ieh.py plan` to inspect dependencies. For a pre-commit rehearsal, run `refresh --preview` followed by `audit --preview` in an isolated copy. These commands use the same script. A preview is local only.

在主仓根目录执行 `python -B scripts/maintain_ieh.py plan` 检查依赖。提交前演练在隔离副本中用同一脚本依次执行 `refresh --preview` 和 `audit --preview`，预览产物不得作为正式索引。

When authorized, commit the prediction sources first. The main manifest pins the prediction HEAD. Run `python -B scripts/maintain_ieh.py refresh` and `python -B scripts/maintain_ieh.py audit` against that commit, then review the reader and machine diffs before committing them. Never hand-edit generated JSON. If synchronization is deferred, identify the pending snapshot explicitly.

获准后先提交预测仓源文件。主仓清单锁定预测仓 HEAD，须依据真实提交依次运行 `python -B scripts/maintain_ieh.py refresh` 和 `python -B scripts/maintain_ieh.py audit`，复核阅读版和机器数据差异后再提交主仓。勿手改生成的 JSON。如暂缓同步，交接时明确待更新的快照。

<a id="discovery"></a>
## Research discovery / 主题检索

Maintain each pair in its existing metadata record. Use 4–6 unique bilingual keywords and one bilingual reading prompt. For example, PA-08 pairs “间歇性计算” with “Intermittent Computing”. Check official terms against the IEH Glossary. Keep old titles in aliases and historical labels in index_labels. Never promote a keyword to a title for search ranking. Topic matches and reader questions are navigation only. They confer no evidence, priority or prediction status.

在每篇原有元数据中维护 4～6 组不重复的双语关键词和一组导读问题。以 PA-08 的“间歇性计算”和“Intermittent Computing”为例。正式术语查 IEH 术语表，旧题保留在 aliases，历史检索词保留在 index_labels。不得为提高命中率把普通关键词改成题名。主题匹配和导读仅供导航，不改变证据、优先权或预测状态。

Regenerate once with `python -B scripts/maintain_predictions.py --write` after approval, then check without `--write`. Review both headers, the mobile directory, keyword index and CSL against the source. In the paired preview, test each keyword and question in both languages, earlier names, unrelated queries and glossary precedence. Use the record's pinned URL and author ORCID when citing. The archive source_commit identifies a baseline, not a moving HEAD. Keep DOI null until officially assigned.

获准后一次生成，再以只读模式复验。对照来源检查双语文件头、手机目录、关键词索引和 CSL。双仓预演需测试两语关键词、导读、旧称、无关查询与术语优先级。引用时使用档案固定链接及作者 ORCID。档案 source_commit 记录历史基线，不随 HEAD 滚动。正式分配前保留 DOI 空值。

## 季度复核与进展摘要 / Quarterly review and progress summaries

[进展 / Progress](./Prediction%20Archive%20Index.md#progress) · [跨仓流程 / Cross-repository workflow](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/WORKFLOW.md#three-repo-review)

新增或修订时在索引末尾按现有格式维护一组双语原始预测摘要（标题末尾标 A、C、AC 或 —，与主仓核对表一致），写明观察与限制。标题、修订日、窗口、状态和第七节链接由脚本生成。尚未复核时明示待核，不得填入推测性结论。原始、追加和猜测分开记账，按第四节等实际位置识别，不能只按章节编号判断。日期区分首次登记、判据生效、观察发生、首次公开及本次复核。保留修订记录。

Maintain one bilingual original-progress pair per ID at the end of the index, including observations and limits. The script derives headings, revision dates, windows, status and Section VII links. Mark pending reviews explicitly. Classify original tests, later predictions and conjectures by content, not section number alone. Distinguish registration, effective criteria, observation, first public disclosure and review dates. Retain revision history.

每季度或有重要反例、更正、撤稿时复核。先核对笔记及双语矩阵，再查原档外部来源、独立复现、反向结果及替代解释。按事件、数据集和重叠部分去重，外部链接只是核查入口。未经作者确认不改评级。

Review quarterly or on significant contrary findings, corrections or retractions. Check all notes and both matrices, then external sources, independent replication, contrary results and alternatives. Deduplicate by event, dataset and overlapping scope. External URLs are review leads only. Rating changes require author approval.
