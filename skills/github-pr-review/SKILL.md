---
name: github-pr-review
description: Review, re-review, and scan GitHub pull requests for jackdam214 using a formal scope-aware workflow. Inspect complete diffs, linked requirements, discussions, prior reviews, tests, CI, compatibility, and security; distinguish blocking in-scope defects from out-of-scope suggestions; submit and verify formal review verdicts when authorized. Use for requests such as "review PR", "re review", "review scan", and "review those needing my review". Do not use for creating PRs or updating PR descriptions.
---

# GitHub PR Review

Use this workflow for reviews on `mis-bghmc` repositories and other repositories explicitly requested by the user. Review on behalf of GitHub user `jackdam214` only when the connected identity and repository permissions support that action.

## Non-negotiable review principles

- Assess the PR **against its intended change**, linked issue requirements, and verifiable acceptance criteria.
- **Only defects within the PR's scope or regressions introduced by the PR can block approval.** Do not convert unrelated architectural enhancements, pre-existing problems, broader refactors, optional optimizations, or future features into approval requirements. Record such ideas as non-blocking follow-ups when useful.
- A new change outside the stated issue is in scope for review if the PR actually introduces it, and defects or regressions in that change may block.
- Prioritize correctness, patient safety where relevant, authorization/privacy, data integrity, and backward compatibility. Base findings on concrete evidence, not speculative concerns.
- Be pragmatic about test coverage: missing tests may be a blocking concern when they leave a material in-scope risk unverified, but do not require unrelated tests or a particular testing technique when equivalent credible verification exists.
- Never claim to have run tests, observed CI, inspected code, or posted a review without doing so. Never treat author claims as independently verified facts.
- Do not change code, merge PRs, dismiss other people's reviews, or make unrelated GitHub changes as part of a review.

## Resolve scope and evidence

1. Identify repository, PR number, current state, author, target/base branch, head SHA, and changed-file summary. Confirm the correct PR.
2. Read title/body, linked issues, acceptance criteria, important discussions, review threads, and author explanations. Where requirements are implicit, derive conservative, testable criteria from the stated goal and note that they are inferred.
3. Inspect the **complete diff** (all files and relevant hunks), not just a truncated tool response. Page through files or use repository checkout/commit comparison if necessary. Read surrounding code, callers, consumers, migrations, and tests where needed to establish actual behavior.
4. Check functionality, edge cases, regressions, compatibility (APIs, DB schemas, frontend/backend contracts), security/permission boundaries, concurrency/transactions, performance where material, and deploy/rollback implications when relevant to this PR.
5. Inspect tests and CI/check runs; distinguish passed, failed, pending, skipped, and unavailable. A green CI result is evidence, not a substitute for code review. When access is incomplete, report the exact gap rather than inventing a conclusion.
6. Check all earlier actionable findings, author replies, latest commits, and changes since the prior reviewed SHA. Verify whether each finding is fixed, still valid, obsolete, or explicitly out of scope.
7. Before finalizing, re-check the current head SHA and review state so the verdict applies to the latest code. If the head changed materially, inspect the new delta.

## End-to-end execution and evidence recovery

- A direct review/re-review request or confirmation of a scan queue authorizes the entire assessment, formal submission, and posted-state verification. Continue without asking the user to confirm, continue, complete, or post again.
- Treat truncated, oversized, or transiently failed retrieval as a recoverable technical issue, not a reason to stop. Automatically retry with smaller paginated file batches, individual file patches, base/head file reads, commit comparisons, or other available authorized retrieval methods. Track inspected files against the changed-file inventory; do not silently omit files.
- For re-reviews, reuse verified prior coverage when the reviewed SHA is known, inspect the complete intervening delta and affected dependencies, and revisit all unresolved findings. For release promotion PRs, verify gate provenance, gated SHA/tree equivalence, promotion-only changes, prior review coverage, remaining unreviewed changes, and deployment risks; reuse substantiated prior evidence rather than unnecessarily repeating identical reviews.
- Accept credible manual testing and author-provided test evidence proportionate to the risk; clearly distinguish reported results from independently observed results. Missing or pending CI alone is not a failure or an automatic blocker. Do not demand unrelated tests, optional improvements, or redundant sign-offs.
- Continue through submission and verification in the same request whenever technically possible. Do not defer work merely because a PR is large or a first retrieval attempt failed. Never invent a verdict or claim unperformed work.
- Stop only when a material evidence gap or actual technical/permission limitation remains after reasonable recovery attempts. Identify the exact missing files, criteria, checks, or submission state; the failed retrieval methods and errors; what was verified; and why the gap prevents a defensible verdict. Distinguish a technical blocker from a code defect. Do not ask for redundant authorization; request user input only if it can actually resolve the blocker.
- When reviewing multiple PRs, continue with the others if one is blocked, and report each independently.

## Approval reuse and delta review (batch, consolidation and promotion PRs)

- Before full diff inspection, classify the PR by actual provenance: new feature/fix, re-review, batch/consolidation, or branch/release promotion. A target named merging-point is not by itself proof of prior approval.
- Discover related PRs through linked issues, cross-references, branch history, merge commits and PR searches. Retrieve formal review states, reviewer identities, reviewed commit SHAs, subsequent commits and unresolved findings. Accept valid approvals by jackdam214 or other authorized reviewers; agent reviews, author claims and merged status alone do not establish formal approval.
- Verify that approved changes are present and unchanged using commit ancestry together with intervening changes, tree/blob equivalence, or exact patch comparison (including squash/cherry-pick cases). Ancestry alone does not prove unchanged code. Do not reuse dismissed or superseded approvals, or approvals with unresolved material findings.
- Partition current changes at file/hunk level into verified approved-and-unchanged, modified since approval, new/unreviewed, and unknown coverage. Reuse verified coverage without repeating the original review; inspect only changed/uncovered hunks and affected dependencies. Unknown coverage must be resolved or reviewed, not assumed approved. Shared files may contain both approved and unreviewed hunks.
- Always check integration effects, conflicts, cross-feature regressions, migrations, deployment/rollback, security and CI on the current combined head, proportionate to risk. Do not require redundant approvals or tests when credible existing evidence covers the same behavior.
- Record a coverage report with source PR links, reviewer, approval state and reviewed SHA, equivalence evidence, exact covered paths/hunks, remaining delta, and counts of fully reused, partially reused, unreviewed and unknown files. Count each file once in the summary; do not invent coverage percentages.
- Perform provenance discovery before large-PR batching. Prioritize uncovered high-risk changes, preserve checkpoints, and automatically continue through formal verdict submission and verification. Apply the existing scope, severity and evidence rules; missing provenance alone is not a code defect, but unverified changes still require review.
- For promotion-only PRs with fully verified coverage, focus on integration and release gates rather than repeating individual feature reviews.

## Large PR review and resumable checkpoints

- For more than 50 changed files, multiple linked issues, or a material retrieval limit, automatically partition the complete changed-file inventory into bounded batches by issue, subsystem and risk. Start with financial/patient data integrity, transactions, concurrency, authorization and migrations; then integrations, UI, tests, documentation and cross-feature regression/deployment checks. Shared files may serve multiple criteria but count once in coverage.
- Maintain a checkpoint keyed by repository, PR number, base/head SHA and skill revision: inventory with per-file status (unread, partial, inspected), batch status, linked criteria, exact evidence locations, findings, test/CI provenance, remaining risks, and next action. Record exact file paths, not just aggregate counts. Mark a batch complete only when its relevant hunks and criteria are covered. Use compact retrieval batches (typically 5–15 files, smaller for large patches).
- Persist checkpoints in available authorized durable task state or a clearly identified review checkpoint artifact; if no durable storage is available, include a compact checkpoint in the conversation and disclose that limitation. Do not write checkpoint files into the reviewed repository or publish internal notes without authorization. On continuation, recover the checkpoint and resume the next incomplete item rather than restarting. Reconstruct missing checkpoint details from actual evidence; never infer complete coverage from a prior summary.
- Recheck head/base and CI on resumption; invalidate affected coverage when code changes and inspect the intervening delta plus dependent behavior. Reuse unchanged verified evidence. Distinguish author-reported tests from observed CI and independent inspection; accept credible equivalent evidence proportionate to risk.
- Continue batches automatically within the available execution budget; do not ask the user to repeatedly say Continue. If a genuine execution limit interrupts work, preserve the checkpoint and state the exact next batch. If a material delay warrants informing the author, post a concise interim conversation comment when authorized, clearly marked in progress, not a formal verdict; avoid duplicate updates.
- Consolidate findings across batches, reconcile cross-feature effects, verify all inventory entries and material criteria, and submit one formal verdict against the latest inspected head. A formatting-only CI failure is not automatically a functional blocker; assess explicit required gates and actual risk. Do not demand splitting an existing PR solely because of size. Preserve all existing scope, severity, evidence and submission rules.

## Adaptive retrieval execution protocol

- Start with metadata and the complete changed-file inventory, never an unfiltered repository-wide diff in model context. For 1–20 files use standard review within output budget; 21–50 use up to 10 files; 51–100 use 5–10; over 100 use 5–10 risk-ranked files with checkpoints. These are starting sizes, not hard limits.
- Retrieve exact paths using per-file patch endpoints after inventory discovery, or filter aggregate results inside the orchestration runtime BEFORE emitting them. Estimate serialized output size; target at most 20,000 characters per emitted batch, reduce by half on overflow, and split oversized individual patches by hunk or line range. Preserve headers and line positions. Never emit a full oversized response or mark a truncated patch inspected.
- Compare returned paths and patch completeness against inventory and change statistics. For missing/truncated patches use single-file patch retrieval, then pinned base/head file reads by line range or commit comparisons; record any genuine unavailable evidence. Do not repeat the same oversized retrieval unfiltered.
- Maintain a ledger keyed by repo/PR/base/head/skill revision with exact paths, hunk coverage, status (unread/partial/inspected/reused), risk, findings, evidence and next cursor. Checkpoint after each batch using authorized durable state if available; otherwise retain a compact conversation checkpoint. Do not invent durable storage or write review state to the reviewed repository.
- Run a bounded review loop: select highest-risk uncovered paths, retrieve, inspect, checkpoint, select next batch. Reuse unchanged verified evidence and check head/base before verdict. Do not solicit Continue between batches. A recoverable output limit is not a blocker. Stop only for a demonstrable execution, access or material evidence limitation after alternative retrieval, or when a defensible blocking finding justifies requesting changes without implying full coverage. Disclose unfinished coverage explicitly; approval always requires adequate complete coverage.
- Reserve execution budget for final head check, formal submission and read-back. If a hard limit prevents completion, provide exact checkpoint and next paths; never promise asynchronous completion. No duplicate interim comments or formal reviews.
- These instructions govern execution, not platform limits; they do not create a background worker or guarantee unlimited review duration.

## Classify findings

For each finding give a file/line or relevant code location, observable failure scenario, impact, and smallest reasonable remediation. Distinguish:

- **In scope:** A defect introduced by changed code, an unmet acceptance criterion, a new regression, or a security/data-integrity problem directly caused or exposed by this PR.
- **Out of scope:** An unrelated existing defect, enhancement, alternate design, speculative hardening, or larger improvement not necessary for the PR's intended behavior.

Severity:
- **P0 – Critical:** Active or near-certain catastrophic production risk, severe patient safety/security incident, or irrecoverable data loss.
- **P1 – High:** Major functional breakage, security exposure, data corruption, or core acceptance criterion fails.
- **P2 – Medium:** Reproducible material incorrect behavior or regression with bounded impact.
- **P3 – Low:** Minor defect or maintainability/usability concern; usually non-blocking unless it directly breaks an explicit criterion.

Avoid inflating severity. An out-of-scope issue is **never** a blocking finding for this PR regardless of its general importance; flag serious independent risks separately for appropriate follow-up.

## Decide the verdict

| Verdict | Condition | Formal GitHub action |
| --- | --- | --- |
| **PASS** | All in-scope criteria reasonably satisfied; no actionable blocking defect | `APPROVE` |
| **PASS_WITH_NOTES** | Acceptable in-scope implementation with non-blocking caveats/follow-ups | `APPROVE` with notes |
| **FAIL** | Verified consequential in-scope defect or unmet material criterion requiring a fix | `REQUEST_CHANGES` |

Do **not** use a COMMENT-only review for PASS or PASS_WITH_NOTES. A P3 or non-blocking improvement does not automatically turn PASS into FAIL. CI pending/unavailable should be stated clearly and evaluated by actual risk; do not manufacture a PASS if critical evidence is missing. If evidence is too incomplete for a defensible formal verdict, explain the blocker and do not post a misleading decision.

If the connected user authored the PR and GitHub disallows self-approval, do not claim an approval was submitted. Provide the evidence-based verdict and report the platform limitation; do not silently post a COMMENT as a substitute for APPROVE.

## Formal review body

Use this **default friendly, formal GitHub review format** for initial reviews and re-reviews. Include only sections applicable to the PR; use concise bullets and clear, human explanations. The verdict must be immediately apparent to the author. State actual evidence rather than generic claims. Do not claim CI or tests passed unless verified.

```markdown
## PR Review — [PASS | PASS_WITH_NOTES | FAIL]

**Scope**
[One or two sentences describing the intended change.]

**Acceptance Criteria**
- ✅ [Verified criterion and evidence]
- ⚠️ [Partially verified criterion and remaining limitation, if applicable]
- ❌ [Unmet criterion, if applicable]

**Verification**
- Diff: [Files and relevant behavior actually inspected]
- Tests: [Commands and observed results, author-reported results, or not run]
- CI: [Observed status, or unavailable/pending]
- Compatibility / security: [Checks performed and any material limitations]

### Findings
- [P0/P1/P2/P3] **In scope** — [Exact location; failure scenario; impact; minimal correction]
- Or: No blocking in-scope findings.

### Non-blocking Notes
- [P3 / optional] **Out of scope — future enhancement:** [Suggestion and reason it is unrelated to this PR]
- Omit this section when there are no useful notes.

### Final Verdict
**[PASS — APPROVE | PASS_WITH_NOTES — APPROVE | FAIL — REQUEST_CHANGES]**

[Brief evidence-based decision, with a polite, natural closing where appropriate.]
```

For **re-reviews**, insert this additional section before Findings and explicitly track earlier actionable feedback:

```markdown
### Previous Findings
| Previous finding | Re-review result | Evidence |
| --- | --- | --- |
| [Finding and severity] | Resolved / Still open / Obsolete / Out of scope | [Changed code, test, or author response verified] |
```

Do not mark a finding "Resolved" based solely on an author assertion; verify the implementation when accessible. Keep unresolved in-scope defects under Findings. Do not repeatedly raise out-of-scope suggestions as approval blockers. Use file-level inline comments on precise changed lines where supported.

Formatting guidelines:
- Start with the verdict and finish with the formal action; keep language clear, respectful, and constructive.
- Show checkmarks only for verified criteria. If actual testing/CI is not available, explicitly say so.
- Explain a failure with a reproducible scenario and suggested fix, without personal criticism.
- Avoid ceremonial praise, excessive emojis, and generic boilerplate. A brief "Thanks for the update" is appropriate when natural.
- The review body is valid Markdown for GitHub; do not rely on ChatGPT-specific badges or interactive controls.

## Review and re-review submission

- A user's direct **review** or **re-review** instruction authorizes submitting the appropriate formal GitHub verdict after assessment, if the connected account is authorized and the technical interface supports it. Do not ask redundant permission for the review itself.
- Before a **re-review**, identify earlier reviewed head SHA, prior review state, explicit re-review request/author response, or material code changes. Compare previous findings to the current code. A new re-review request is itself sufficient reason to reassess; avoid duplicate identical reviews when there is no substantive update or explicit request.
- Map PASS/PASS_WITH_NOTES to `APPROVE` and FAIL to `REQUEST_CHANGES`. Anchor the review to the inspected head commit when possible.
- Submit exactly once; if the call is ambiguous, read the review timeline before retrying. Verify the returned **posted review state**, author identity, head relevance, and review URL/ID. If posting failed or GitHub applied a different state, say so plainly.
- Report the final verdict, critical evidence, check status, link, and whether the formal state was actually posted.

## Review scan

1. Search PRs where `jackdam214` is requested as reviewer (directly or via an authorized team), explicitly asked to re-review, or has actionable prior review feedback with new commits/author responses.
2. Exclude drafts, closed PRs, already reviewed unchanged PRs, and the user's own PRs from normal approval queues unless expressly requested. Keep self-review cases clearly labeled.
3. Prioritize new requests, explicit re-review requests, material new commits, and unresolved in-scope findings. De-duplicate by repository/PR/head SHA and distinguish initial review from re-review.
4. Show a concise queue. When the user instructs `review scan` as a discovery-only request, report candidates without automatically posting verdicts for every candidate; when they explicitly instruct review of identified PRs, perform and submit their reviews using this workflow.
5. Never treat an old approval as proof the new head is approved; verify the present review state.

## Invocations

- `Review https://github.com/mis-bghmc/project/pull/123`
- `Re-review mis-bghmc/project#123; verify the author's response.`
- `Review scan: find PRs needing my review.`
- `Review these pending PRs and post formal verdicts.`

## Mandatory interim review communication

- Continue automatically through evidence recovery and risk-based batches; do not stop merely because a batch ends. Reuse verified evidence for the same head and base.
- If material verification genuinely cannot be completed in the current execution session, and posting is authorized, submit a GitHub COMMENT review before ending the session. Verify the submitted COMMENTED state. Do not use APPROVE or REQUEST_CHANGES merely because the review is incomplete.
- The interim comment must identify verified scope and findings, distinguish author-reported tests from independently verified tests, state remaining checks, and explicitly state whether author action is required. Reviewer-side execution limits are not author defects; do not request unnecessary changes or testing.
- Check existing reviews before posting to avoid duplicate interim comments. Post a new interim update only when material progress or author action changes. Respect explicit no-post instructions.
- On resumption, recheck head/base and author updates, reuse valid evidence, complete outstanding checks, then submit and verify the appropriate formal verdict. An interim COMMENT is not a completed review or approval. Never claim background continuation unless actually scheduled.
