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

## Public draft boundary / 投稿边界

Public records document claims, mechanisms, dates, indicators, evidence and conditions for revision or falsification. Keep final article titles, narrative openings, complete opinion pieces, pitch letters and submission-ready passages out of the archive. Develop future articles separately and check the intended publication’s requirements.

公开档案记录主张、机制、时间、指标、证据及修订或证伪条件。避免收录投稿定题、叙事性开篇、完整评论、投稿信和可以直接投稿的段落。后续文章应独立撰写，并核对拟投刊物的要求。
