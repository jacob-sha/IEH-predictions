# Prediction Record Template / 预测档案模板

[Filename review / 文件名复核](./PREDICTION_MAPPING_POLICY.md#filenames) · Check both actual filenames against the final titles for PA-13 through PA-01 and every new or revised record. / PA-13 至 PA-01 及今后新增、重审时逐篇核对双语实际文件名与定稿题意，获准更名后同步现行链接并验证旧名检索。

[Home / 首页](./README.md) · [Index / 索引](./Prediction%20Archive%20Index.md#prediction-records) · [Mapping policy / 映射规则](./PREDICTION_MAPPING_POLICY.md) · [Template / 模板](./PREDICTION_TEMPLATE.md)

[中文理论](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/README.md) · [English theory](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/README_EN.md) · [Glossary / 术语](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/glossary/README.md) · [Theory map / 理论地图](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/THEORY_MAP.md) · [Registry / 推论登记表](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/COROLLARY_REGISTRY.md)

[PA-15 中文](./PA-15-Intrinsic-Motivation-for-Scientific-Exploration-CN.md) · [PA-15 English](./PA-15-Intrinsic-Motivation-for-Scientific-Exploration-EN.md) · [Workflow / 协作流程](./PREDICTION_MAPPING_POLICY.md#workflow) · [Blank template / 空白模板](#blank-template)

<a id="structure"></a>

## From question to evidence / 从问题到证据

[Full evidence review / 全库证据复核](./PREDICTION_MAPPING_POLICY.md#evidence-review) · Before drafting, screen all notes and both matrices. Report gaps even if no new evidence qualifies. / 起草前全查笔记与双语矩阵，未发现新增合格证据也要说明尚缺哪些检验。

Follow PA-15’s reasoning at the scale the subject needs. Keep the author’s strongest passages. Group closely related sentences into short paragraphs. Use the current Glossary for the interpretation and identify the original wording and its date separately.

参照 PA-15 的推演顺序，篇幅与分节随问题而定。保留原稿中有表现力的文字，意思紧密的几句话合成一个短段。现行解释采用最新术语，原始命题保留当时的用语并注明时间。

[Length and paragraphs / 篇幅与分段](./PREDICTION_MAPPING_POLICY.md#prose) · Keep the opening short. Before delivery, cut repetition, join sentence fragments into coherent paragraphs and split dense passages. / 开头简短，交付前删去重复论述，围绕同一意思合并零碎短段，按推理层次拆分过长段落。

| Section / 章节 | What the reader needs | 每节解决的问题 |
|---|---|---|
| I · 问题 | Open with the observation or puzzle. State the insight early. | 从现象或疑问切入，尽早点明最有价值的思想。 |
| II · 推演 | Give the section a substantive title. Trace the relevant IEH premise to the expected change. | 用核心论断作小标题。从相关理论前提出发，解释为何会出现这一变化。 |
| III · 预测 | State who or what changes, under which conditions, in which direction and over what period. Keep conditional branches distinct. | 写清对象、前提、方向和时段。多项命题分别编号，保留原有条件和预测力度。 |
| IV · 机制 | Show how the change could unfold and where competing explanations differ. | 解释变化怎样发生、可能在哪一步分化，以及据何观察区分不同解释。 |
| V · 验证 | Specify observable indicators, design, controls, thresholds, windows and exclusions for each claim. | 逐项说明观察指标、实验设计、对照、阈值、窗口和排除条件。 |
| VI · 证伪 | Distinguish failed prerequisites, inconclusive tests, weakening results and refutation. | 分清前提未满足、结果未决、削弱与证伪，写明反证适用的分支。 |
| VII · 进展 | Assess each claim against dated evidence and counterevidence. Identify what remains untested. | 逐项对照正反证据、同源关系和时间，给出当前判断及尚缺的检验。 |
| [Section VIII / 第八节](./PREDICTION_MAPPING_POLICY.md#section-viii) | Give the basis, distinct question and limits in short paragraphs. Link essential PA IDs through the index. | 简述理论依据、独立问题及结论边界。只链接必要的相邻编号，完整映射留在索引。 |
| IX · 追踪 | Identify the next observation, review schedule and recording rules. | 交代后续观察、复核安排和证据记录方法。 |
| X · 历史 | Append dated changes and link the fixed prior text. | 追加日期、版本、改动原因和未改判据，链接此前固定原文。 |

Adjust the surrounding sections freely. Keep the two extraction headings **核心预测 / Core Predictions** and **证伪 / Falsify** as shown below, with the full claims and falsifiers under separate level-two headings. Use level three for individual branches.

可按需合并或拆分其他章节。为便于机器读取，核心预测和证伪条件分别采用下列二级标题，写全命题和反证条件，分支用三级标题。两语的段落、编号、表格及限定语逐一对应。

## Evidence and metadata / 证据与元信息

For individual observations, retain Supports（支持）, Partially Supports（部分支持）, Neutral（中性）, Weakens（削弱） or Contradicts（反驳）. Assess the record separately under the [status rules](./PREDICTION_MAPPING_POLICY.md#status). See [evidence review / 证据复核](./PREDICTION_MAPPING_POLICY.md#evidence-review).

单条材料沿用上述五类评价。整项预测的管理、证据和版本状态分别填写。事件发生、来源首发和收录日期分别记录，观察窗口、子窗口与复核日各自保留。

<a id="blank-template"></a>

## Blank template / 空白模板

For a new pair, start each file with this metadata and append the matching body. Use one available ID, actual filenames, matching title and language, verified dates and documented corollary IDs. Keep unknowns null. Preserve existing fields and history when revising.

新建时将下列元信息放在两份文件首行起始处，再分别接上对应正文。两语共用一个可用编号，填入实际文件名、各自题名和语种，核对日期与推论编号。未知值留空。修订旧档时保留原有字段及历史。

~~~markdown
---
prediction_id: PA-XX
title: ""
language: null
author: null
record_version: null
theory_version_at_creation: null
created: null
first_public_date: null
git_commit: null
preregistration_date: null
last_updated: null
revision_effective_date: null
status: "Active"
evidence_status: null
version_status: null
phase: null
prerequisites: []
observation_window: null
subwindows: []
review_schedule: []
evidence_baseline: []
primary_corollaries: []
supporting_corollaries: []
related_corollaries: []
legacy_corollary_refs: []
---
~~~

### 中文

~~~markdown
# PA-XX：〔题名〕

[English](./PA-XX-Slug-EN.md) · [Index / 索引](./Prediction%20Archive%20Index.md#pa-xx)

## 一、问题的提出

## 二、〔理论推演的核心论断〕

## 三、核心预测

〔条件、对象、方向、时段〕

## 四、可能的演化机制

## 五、如何验证这一预测

## 六、如何证伪这一预测

〔各分支的反证条件〕

## 七、证据与研究进展

〔复核日期、来源版本、覆盖及缺项。逐项列正反证据、同源关系、当前判断及尚缺的检验。〕

| 命题与版本 | 事件、首发与收录日期 | 观察与同源标识 | 原始来源与笔记 | 评价与局限 |
|---|---|---|---|---|
| | | | | |

## 八、与 IEH 理论体系及其他预测的关系

## 九、后续研究与证据记录原则

## 十、历史修订记录

〔记录全库复核日期、范围和结果，包括无新增合格证据的情形。〕

| 日期与版本 | 修改及理由 | 判据与生效时间 | 固定原文 |
|---|---|---|---|
| | | | |
~~~

### English

~~~markdown
# PA-XX: [Title]

[中文](./PA-XX-Slug-CN.md) · [Index / 索引](./Prediction%20Archive%20Index.md#pa-xx)

## I. The Question

## II. [Main inference]

## III. Core Predictions

[Conditions, population, direction and time frame]

## IV. Possible Evolutionary Mechanisms

## V. How to Test These Predictions

## VI. How to Falsify These Predictions

[Refutation criteria for each branch]

## VII. Evidence and Research Progress

[Review date, source revision, coverage and gaps. For each claim give evidence for and against, shared sources, assessment and missing tests.]

| Claim and version | Event, disclosure and entry dates | Observation and shared event ID | Primary source and note | Assessment and limits |
|---|---|---|---|---|
| | | | | |

## VIII. Relationship to the IEH Theoretical Framework and Other Predictions

## IX. Principles for Future Research and Evidence Documentation

## X. Revision History

[Log the review date, scope and outcome even when no new evidence qualifies.]

| Date and version | Change and reason | Criteria and effective date | Fixed original |
|---|---|---|---|
| | | | |
~~~
