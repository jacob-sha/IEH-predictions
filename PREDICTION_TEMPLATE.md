# Prediction Record Template / 预测档案模板

[Home / 首页](./README.md) · [Index / 索引](./Prediction%20Archive%20Index.md#prediction-records) · [Mapping policy / 映射规则](./PREDICTION_MAPPING_POLICY.md) · [Template / 模板](./PREDICTION_TEMPLATE.md)

[中文理论](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/README.md) · [English theory](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/README_EN.md) · [Glossary / 术语](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/glossary/README.md) · [Theory map / 理论地图](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/THEORY_MAP.md) · [Registry / 推论登记表](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/COROLLARY_REGISTRY.md)

For new records, copy the [blank template](#blank-template), replace `PA-XX` with the next available number and use the same ID in both languages. Leave unknown values null. No retrospective completion is required.

新建档案请复制[空白模板](#blank-template)，将 `PA-XX` 替换为下一可用编号，双语沿用同一 ID。未知值留空，不给旧档案强制补填。

## Metadata / 元信息

Use the [mapping rules](./PREDICTION_MAPPING_POLICY.md) for stable IDs, time frames and independent status fields. Preserve subwindows separately from review dates. Identify which version each piece of evidence tests.

稳定编号、时段及独立状态字段见[映射规则](./PREDICTION_MAPPING_POLICY.md)。子观察窗口与审查日期分别记录。注明每条证据检验的版本。

## 1. Prediction / 预测

State the prediction clearly and compactly.

用清晰、紧凑的方式陈述预测。

Specify the population, conditions, expected change and time frame. / 明确观察对象、前提、预期变化及时段。

## 2. Theoretical Basis / 理论依据

See the [PA-01 example](./PREDICTION_MAPPING_POLICY.md) for a real mapping. Explain the function of each link. / 参照[PA-01 实例](./PREDICTION_MAPPING_POLICY.md)，说明各推论的作用。

## 3. Mechanism / 机制

Describe the causal mechanism.

Keep this section structured and archival.
Do not write it as a polished essay.

描述预测背后的因果机制。

本节应保持档案化结构，不应写成完整投稿文章。

Suggested structure:

```text
AI capability change
→ system-level pressure
→ institutional / economic / military / educational response
→ observable outcome
```

中文结构：

```text
AI 能力变化
→ 系统层压力
→ 制度 / 经济 / 军事 / 教育反应
→ 可观察结果
```

---

## 4. Observable Indicators / 可观测指标

List concrete indicators that would support or weaken the prediction.

列出能够支持或削弱该预测的现实指标。

Examples:

- policy changes;
- institutional reforms;
- investment patterns;
- infrastructure expansion;
- military procurement;
- education curriculum changes;
- labor market shifts;
- legal or regulatory changes;
- repeated real-world cases.

中文示例：

- 政策变化；
- 制度改革；
- 投资方向；
- 基础设施扩张；
- 军事采购；
- 教育课程变化；
- 劳动力市场变化；
- 法律或监管变化；
- 重复出现的现实案例。

---

## 5. Evidence Log / 证据日志

Record external evidence over time.

按时间记录外部证据。

Suggested format:

| Date | Evidence | Source / Link | Relevance | Status |
|---|---|---|---|---|
| YYYY-MM-DD |  |  |  |  |

Status options:

| Status | Meaning |
|---|---|
| Supports | The evidence supports the prediction. |
| Partially Supports | The evidence supports part of the prediction. |
| Neutral | The evidence is relevant but not clearly supportive or weakening. |
| Weakens | The evidence weakens the prediction. |
| Contradicts | The evidence contradicts the prediction. |

中文状态：

| 状态 | 含义 |
|---|---|
| Supports | 支持该预测。 |
| Partially Supports | 部分支持该预测。 |
| Neutral | 相关，但暂不明确支持或削弱。 |
| Weakens | 削弱该预测。 |
| Contradicts | 反驳该预测。 |

---

## 6. Falsifiability Conditions / 证伪条件

List conditions that would weaken or falsify the prediction.

列出可能削弱或证伪该预测的条件。

State what would weaken or refute the claim once prerequisites hold. Record alternative explanations and exclusion rules in advance. / 事先列明适用前提满足后哪些结果会削弱或否定预测，以及备择解释和排除条件。

## 7. Current Status / 当前状态

Record tracking, evidence and version separately under the [status policy](./PREDICTION_MAPPING_POLICY.md#status). / 按[状态规则](./PREDICTION_MAPPING_POLICY.md#status)区分档案管理、证据评价与版本状态。

## 8. Relation to Existing Prediction Records / 与既有预测文档的关系

Use only documented relationships. Explain what the new prediction adds and which observations it shares with earlier records. / 依据[档案关系](./PREDICTION_MAPPING_POLICY.md)说明独立增量及与原档案共享的观察材料。

## 9. Publication Boundary / 投稿边界

Follow the [publication guidance](./PREDICTION_MAPPING_POLICY.md#publication). / 参见[投稿边界](./PREDICTION_MAPPING_POLICY.md#publication)。

## 10. Update History / 更新记录

Distinguish editorial maintenance from revisions of the prediction. / 区分档案维护与预测修订。

<a id="blank-template"></a>

## Blank Template / 空白模板

```markdown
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

# [Prediction Title]

## 1. Prediction

## 2. Theoretical Basis

## 3. Mechanism

## 4. Observable Indicators

## 5. Evidence Log

| Date | Evidence | Source / Link | Relevance | Status |
|---|---|---|---|---|

## 6. Falsifiability Conditions

## 7. Current Status

## 8. Relation to Existing Prediction Records

## 9. Publication Boundary

## 10. Update History

| Date | Update | Notes |
|---|---|---|
| YYYY-MM-DD | Created | Initial prediction record. |
```
