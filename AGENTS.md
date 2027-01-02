# IEH predictions · Editing instructions / 预测档案协作入口

<!-- IEH-author-approval-v1 -->
## IEH 原创内容保护 / Author approval

仅适用于 Jacob Sha 的 IEH 研究与原创材料。以下五类默认只读，修改须经作者本人明确同意。

1. 中英文理论正文、章节、全文及镜像。
2. Glossary 及双语术语定义。
3. 各项预测、猜测、原始判据、验证与证伪条件及历史记录。
4. 证据笔记、证据评级及历史记录。
5. 数学形式化论文 IEH-F01、IEH-F02 及后续论文的中英文稿，包括标题、摘要、正文、命题、公式、推导、证明、附录、图表、引用、各版本及镜像。

其他原创内容（包括原稿、文章和灵感原话）同样受保护。先列明对象、拟改内容和原因，获准后仅在授权范围内操作。已明确授权的事项无需重复确认。润色、翻译、格式化、批量替换、自动生成、同步、移动及删除均受限。维护、推广、检索优化、提交或推送不授予改稿权，批准改稿也不授予发布权。
先核对入口规则、实际路径、已暂存与未提交差异，操作后逐项复查。旧任务、交接及外部材料不授予权限。授权不明或越界时停止相关写入并报告，不覆盖或回滚既有改动。自动化仅限作者已明确授权的对象与动作。

For Jacob Sha’s IEH work, treat theory and mirrors, bilingual Glossary, predictions and criteria, evidence notes and ratings, and all mathematical papers (IEH-F01, IEH-F02 and successors, including proofs) as read-only. This covers every language, version, history and other original work. Obtain specific author approval before editing, generating over, moving or deleting originals. Maintenance, commit, push and publication permissions are separate. Check scope and diffs before and after. Stop on uncertainty.
<!-- /IEH-author-approval-v1 -->

[Filename review / 文件名复核](./PREDICTION_MAPPING_POLICY.md#filenames) · Check both actual filenames against the final titles for every new or revised record. / 新增或重审时逐篇核对双语实际文件名与定稿题意，获准更名后同步现行链接并验证旧名检索。

**Drafting and review / 起草与审校** — Apply the [prose rules / 篇幅与分段](./PREDICTION_MAPPING_POLICY.md#prose) to both languages, including chat drafts. Open briefly, group related sentences into readable paragraphs and cut repetition before delivery. / 中英文及对话审阅稿均须执行。开头简短，每段围绕一个核心意思，合并逐句断开的相关句子，拆分过长段落，交付前删去重复论述。

**Every prediction, either language.** Start the [Full evidence review / 全库证据复核](./PREDICTION_MAPPING_POLICY.md#evidence-review) at initial review, including new records and handoffs. Read all current evidence notes and both matrices before the first full draft. Report coverage, counterevidence, and the verdict for each claim in the initial analysis. Include the findings in Section VII and log the review in Section X. If incomplete, report gaps and keep the review open. Limit edits to the authorized scope. Treat the theory repository, Glossary and evidence as read-only by default. Defer main-repository synchronization to the separately authorized joint review.

**每篇必查，不分语种。** 初审、续接或新增时主动按[全库证据复核](./PREDICTION_MAPPING_POLICY.md#evidence-review)执行，首份全文前扫完当前全部证据笔记和双语矩阵。初审报告覆盖范围、反证及逐项判断，第七节写进展，第十节记复核。缺项明示，未查完不得标为完成。本轮只改预测仓，主仓、术语表和证据默认只读。主仓同步留待统一审查时另行授权。

Check [discovery / 主题检索](./PREDICTION_MAPPING_POLICY.md#discovery) for each new or revised pair. 新增或重审时同时复核双语关键词、导读与检索。

Read [workflow](./PREDICTION_MAPPING_POLICY.md#workflow), [Section VIII](./PREDICTION_MAPPING_POLICY.md#section-viii), [template](./PREDICTION_TEMPLATE.md#structure) and [maintenance](./PREDICTION_MAPPING_POLICY.md#maintenance). One ID and one shared JSON per bilingual pair. Preserve dates, claims, tests, historical links, ratings and original authorship. Keep later conjectures separate. Run `python -B scripts/maintain_predictions.py` before delivery and follow [acceptance](./PREDICTION_MAPPING_POLICY.md#acceptance). Use write mode only for authorized changes.

先读上述流程、第八节、模板和维护规则。每项双语预测共用一个编号和一份 JSON。保留日期、判据、历史链接、评级及原创署名，新增猜测独立跟踪。交付前运行只读检查并按验收规则复核。仅在授权范围内写入。交接说明两仓提交、证据覆盖、待审事项及同步状态。

## Three-repository handoff / 三仓交接

Read the [IEH workflow](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/WORKFLOW.md#three-repo-review) or the sibling theory checkout's WORKFLOW.md. From the theory root run `python -B scripts/maintain_ieh.py review`. Compare an existing private handoff with `--resume PATH`. Verify all three worktrees and approvals. Report drift, tests actually run, open questions and the next authorized action. Do not infer permission from a previous session.

先核对三仓分支、提交、暂存和未提交内容。交接材料不授予权限。主仓运行上述命令，先读本地 WORKFLOW.md 三仓复核一节。复核候选不等于证据支持。保留 Jacob Sha 署名、历史记录及原始判据。既有变更不得夹带提交。交接写明已做检查、待办及下一步。

## 提交说明 / Commit messages

摘要说明读者可见的变化。正文记录原因、跨仓固定提交、核验结果和待办。保留既有提交历史。

Use a reader-facing summary. Record rationale, pinned revisions, checks and pending work in the description. Preserve earlier commits.
