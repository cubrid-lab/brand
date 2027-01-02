# Contributing to CUBRID Lab Brand

## Pull request preparation and writing

- Before starting, verify the repository's current default branch (`main`), the owning issue/assignee, and existing open or recently merged PRs. Keep one coherent, independently reviewable change; coordinate overlap instead of duplicating work or rewriting a contributor's branch.
- Open ready PRs against the current default branch. A maintainer-approved release/backport or other integration branch is an explicit, documented exception. If work depends on an unmerged PR, keep it local or draft, name the prerequisite, and rebuild/rebase on the updated target after it merges (including squash merges); check the actual diff and rerun applicable final-head checks before requesting review.
- Follow this repository's existing PR title convention. Describe the concrete behavior or outcome in plain English, not a vague update, internal task ID, unexplained acronym, or agent narration.
- Write a concise, self-contained body: problem and before/after behavior, why the approach is needed, focused changes and non-goals, related issue/acceptance criteria and dependencies, and user-facing compatibility/risk when relevant. Use a closing keyword only when the change actually completes its linked issue.
- Report commands actually run, observed results (including failures/skips), applicable versions and final-head CI links; identify unrun checks and remaining limitations. Distinguish offline/mock checks from real system evidence. Never invent test, review, or approval results, or mark pending work complete. Disclose material agent involvement and actual human verification without generated boilerplate.
- For feature proposals, claimed gaps or significant design changes, separate observed behavior from inference. Test the strongest plausible existing alternative or counterexample, using the actual supported environment for environment-dependent claims where feasible. Prefer the least new contract; stop implementation and correct the issue if its premise is disproved.
- For maintainer-directed changes that add a stable public contract, runtime dependency, or material compatibility/support commitment, record the user need, alternatives, continuing maintenance cost and an explicit local product decision before implementation. Triage or green CI is not product approval; research is not implementation authorization. This does not restrict human-led outside contributors from proposing changes under local contribution rules or add a blanket approval gate for ordinary fixes.
- For a bug fix, include the minimal reproduction and a durable regression check when feasible, or explain why not. Report the environment and classify product, upstream/server or environment limitations; do not hide failures through broad skips or suppressions. For claims about another project, link its evidence as context; keep acceptance, validation and ownership local.
- If adding temporary tooling, identify its purpose, owner, local issue, evidence location and removal/review trigger. Prefer one-off manual execution over permanent CI for one-off work; justify new ongoing CI/test cost. Preserve stable supported tools and existing required checks.
- Before readiness and merge, recheck the base, head, focused diff, dependencies, actual CI/review results and unresolved findings. A skipped/stale/rate-limited bot review is not evidence of review. Preserve the repository's existing CI, security, contributor, independent review and release requirements; this guidance adds no new required check or merge authority.

**Title policy:** Use type-only issue titles (`feat:`, `bug:`, `docs:`) without module scopes. Keep Conventional Commits for PRs/commits and verifiable acceptance criteria for issues; triage and PR CI have separate responsibilities. See [AGENTS.md](AGENTS.md).

This repository uses a tool-neutral PR review policy for people and coding
agents (OpenCode, Codex, Claude Code, ChatGPT, Copilot, etc.).

Keep proposed changes in one focused PR with reproducible generated assets,
tests, documentation and any necessary rights provenance. Use the validation
commands in [AGENTS.md](AGENTS.md#validation), and treat required GitHub CI
checks at the final head as authoritative. Local runs are recommended.
AI review output is advisory, never a required tool-specific approval.
The responsible maintainer determines merge readiness; material brand,
trademark, licensing and public asset changes retain explicit independent
design/rights assessment. Do not treat green CI as asset publication approval.



## PR review outcomes

Use the same decision labels for every PR, whether human-authored or AI-assisted:

- **`APPROVE`** a reviewed, non-blocking change; optional suggestions can accompany approval instead of delaying it.
- **`REQUEST_CHANGES`** for an actionable must-fix defect, with the affected code and required correction clearly identified.
- **`COMMENT`** when asking a question or when a review is not yet decisive. The author cannot approve their own PR; never imply an AI review is an independent human approval.
- Code approval and GitHub Actions **run approval** are separate. `action_required`, pending, failed or stale required CI checks do not permit merge, even if a code review is approved. Confirm final-head CI, resolved blocking findings, applicable independent/security/integration requirements and the maintainer's merge decision before merging.

See [AGENTS.md — PR review outcomes](AGENTS.md#pr-review-outcomes-common-decision-rules). Existing repository-specific branch, release, security and required-review safeguards continue to apply.

This repository also follows the CUBRID Lab [PR review standard](https://github.com/cubrid-lab/.github/blob/main/docs/PR_REVIEW_STANDARD.md): check automated review results and reply to every review comment before merging, get an independent review for library code, public API, CI/publish workflows and release notes, and never approve your own PR. Where another rule in this guide asks for less, the standard applies.

## Studies, review scripts and other temporary files

A design study can need scripts, candidate SVGs, review sheets and tokens that
no approved asset uses. Run a one-time job locally and commit only its result
if that is enough. If the files must live here, say in the pull request:

- what they are for, who owns them and the local issue;
- the event that ends their use, such as a decision on the issue;
- what stays as evidence: the decision, the reviewed sheets and the source
  revision.

On that event, record in the local cleanup issue what stays and what goes.
Before you remove anything, check its callers in `scripts/`, `tests/`,
`docs/`, `.github/workflows/`, `AGENTS.md` and `PROVENANCE.md`. A removal must not change a
file in `dist/` or `src/`, and it must not drop a test that protects an
approved asset. No scheduled audit and no extra CI check is needed.

Example: the review of `scripts/python_yellow_study.py` for issue #69. Issue
#38 was decided and issue #54 replaced its result, so no approved icon used the
four treatments any more.

| Files | Decision |
| --- | --- |
| `docs/studies/python-yellow-38.md` and its sheets | Kept. `PROVENANCE.md` cites them as the record of the decision. |
| `scripts/python_yellow_study.py`, `tokens/python-yellow-candidates.json`, `studies/python-yellow/` | Removed, because the sheets and the pinned revisions are enough evidence. The same change stopped `scripts/build.py` from generating the candidates, and updated the path lists in `.github/workflows/ci.yml`, `AGENTS.md` and `README.md`, the file count in `tests/test_brand.py`, and the text in `docs/GEOMETRY.md` and `docs/studies/python-yellow-38.md`. |
| `tests/test_python_yellow_candidates.py` | Kept the checks of the approved Python icons. Only the checks of the candidates went with them. |

## Suggest improvements and credit problem discovery

You are welcome to report a confusing page, missing documentation,
unexpected result, workflow friction or any other useful observation even
if you do not have a fix. Open **Improvement Idea** through
[New issue](https://github.com/cubrid-lab/brand/issues/new/choose).
One short description is sufficient to propose an issue; providing code,
a complete reproduction, a design or acceptance criteria is **optional at
intake**. The maintainers check duplicates, scope, evidence, priority,
ownership and actionable acceptance criteria before scheduling work.

Keep credentials, personal information, private infrastructure logs and
security reports out of public issues. A new idea does not grant permission
to change infrastructure, release controls, security configuration or
architecture, or skip required review. Where existing repository rules
permit direct small PRs, no preliminary issue is required solely for
ceremony. Check overlapping work and coordinate before coding.

When the work originates from an external report, link the issue in the PR
and acknowledge the verified **reporter** as distinct from the
implementation author. Follow this repository's existing verified
contributor and release-note rules; a separately labeled
`reported by @handle` credit may be appropriate, but attribution should
never be fabricated or imposed as repetitive boilerplate.

## Issue ownership and agent handoff

Before implementation, check the latest source, open issues and overlapping PRs. Keep each change focused on one independently reviewable brand or asset task. New issues begin with `status: needs triage`; maintainers verify duplicates, scope, type and relative urgency against the local open backlog, then confirm one `priority: critical/high/medium/low` and one `size: XS/S/M/L/XL`. Remove the status only after checking the saved GitHub labels and the actual triage decision.

Human contributors may propose or implement unclaimed work without a required AI tool or pre-approval. Maintainer-operated autonomous agents need explicit authorization and a verified assignee before taking non-newcomer work. Preserve the distinction between design approval, legal/trademark clearance and code review: passing tests or an AI review does not approve a public brand asset.

Keep `tokens/`, `registry/` and `scripts/` as the source of truth and regenerate `dist/` using the existing build process. Do not alter generated assets by hand, claim rights approval without evidence, or add a new approval bot or CI gate. Use the existing validation commands in [AGENTS.md](AGENTS.md#validation) and report checks that were not run.


## Issue difficulty (separate from size)

Alongside the existing priority and size review, maintainers and authorized
triagers apply **one difficulty label only when the evidence supports it**:

- `difficulty: beginner`: basic repository skills and clear, bounded checks.
- `difficulty: intermediate`: project-specific implementation or focused
  integration and failure-case validation.
- `difficulty: advanced`: specialist protocol, concurrency, data integrity,
  security, compatibility or architecture knowledge and correctness risk.

Consult the affected current default-branch source, issue evidence, acceptance
criteria, dependencies and overlapping PRs; do not infer difficulty from size,
priority, the title or keywords. If evidence is insufficient, leave difficulty
unset and record why. Re-fetch the saved labels and verify the difficulty or
the recorded reason it remains unset; remove the intake label only after
overall triage is complete. Do not change unrelated labels, priority, size,
ownership or triage status solely to classify difficulty.

Autonomous agents must never relabel existing newcomer-reserved issues; only
human maintainers may classify them without changing the reservation. Difficulty
does not authorize implementation, workflow execution, merging or release.
See the [shared difficulty rubric](https://github.com/cubrid-lab/.github/blob/main/docs/ISSUE_DIFFICULTY.md)
for examples. Existing repository-specific review and validation rules remain
unchanged.

## Issue handoff and development progress

Use the issue and PR's actual state as evidence. Classification, authorization,
implementation, review and completion are **different decisions**:

1. **Intake / triage:** A newly filed issue starts with `status: needs triage`.
   Check evidence or reproduction, duplicate open/closed issues and overlapping
   PRs, repository scope, type, priority, size, dependencies, and verifiable
   acceptance criteria. A maintainer removes the intake label only after
   confirming the saved GitHub metadata. Do not infer priority, size, difficulty, or triage
   completion automatically from the title or an AI suggestion.
2. **Ready:** Triage completion alone does not authorize development. Record
   the Ready decision in the issue only when the intended outcome and non-goals are bounded, blockers
   have been resolved, and any repository-specific product, architecture,
   safety or compatibility decisions have been accepted. Unresolved research
   remains investigation; blocked work records its dependency and next action.
3. **In Progress:** Before maintainer-directed or autonomous implementation,
   identify the actual implementer in the GitHub Assignee field, check whether
   another open PR already owns the change, and link the implementation PR to
   its issue. Human-led outside contributors may propose a change on an
   unclaimed issue without prior assignment or an AI-tool-specific approval;
   coordinate with existing assignees and follow the local contribution rules.
4. **In Review:** A PR is in review only when its scoped change and verification
   evidence are available. Check the required CI on the final PR head, test
   coverage appropriate to the risk, unresolved review findings and any
   repository-specific independent review or live-system validation. A bot
   review or passing CI cannot replace an outstanding product/safety decision.
5. **Done:** Record the actual disposition: a merged and validated change,
   a completed investigation with evidence, or an explained duplicate/not-
   planned closure. Use an issue-closing PR keyword only if merging actually
   satisfies its acceptance criteria. A merged PR is not proof that any
   deferred integration, fault, security or release verification has passed.

**Tracking without boards:** GitHub Issues and pull requests are the only
workflow tracker. The sole lifecycle label is `status: needs triage` for
unreviewed intake. Once triage is completed, remove that label after checking
the actual saved issue metadata; do not create `status: ready`, `status: in
progress`, or other duplicate workflow labels. Record the **Ready** decision,
remaining dependencies, and next action in the issue. For **In Progress**,
identify the actual implementer using Assignees and add a concise start/handoff
comment; link the working PR when it exists. **In Review** is visible from the
linked open, non-draft PR and its actual review/check status. A **Blocked**
issue records the blocker, responsible party, and unblock condition in a
comment. **Done** is the issue's Closed state with the recorded validated
outcome or explained disposition, not merely the existence of a merged PR.
Do not configure or depend on GitHub Projects/boards. Priority measures impact,
size estimates effort, and difficulty describes required expertise and correctness risk; none represents work-in-progress.
This guidance introduces no new automated merge gate and does not supersede
this repository's design, testing, security, or release requirements.

## Human-led and bounded autonomous contributions

Human-only and human-directed AI-assisted contributions are equally welcome under the existing unclaimed-work path; no agent tool or tool-specific reviewer is required.

`good first issue` and any newcomer-reserved task are exclusively for human-led contributors, including people who direct AI assistance. Autonomous agents (external or maintainer-operated) must never claim, comment on, edit, assign, relabel, close, implement, submit PRs for, or otherwise take over or bypass existing newcomer-reserved issues. There are no exceptions, even with specific maintainer authorization. Human maintainers manage any newcomer issue lifecycle; agents may discover and report new opportunities without taking ownership or touching existing newcomer-reserved issues.

External or maintainer-operated autonomous agents may participate only on explicitly authorized, narrowly scoped, non-reserved local issues with an accountable human operator and a verified GitHub assignee. Check ownership and overlapping PRs, record acceptance criteria, affected files, non-goals and stop conditions before work, and stop when scope, permission, safety or evidence is uncertain. This is not authorization for other work, workflow privileges, merge or release. Report material agent involvement, actual checks and results, omitted checks, residual risks and the extent of human verification truthfully. No evaluation score or author/self-review replaces applicable CI, independent review or required human approval; a separate agent review may satisfy an existing independent-review requirement only where local policy permits, never a required human approval.

Preserve original design ownership, trademark/legal clearance, asset registry and generated-artifact process. This policy does not approve or change any brand asset. Existing local engineering, testing, security, review and release requirements remain unchanged. Record and review actual evidence from a bounded pilot before expanding autonomous participation.
