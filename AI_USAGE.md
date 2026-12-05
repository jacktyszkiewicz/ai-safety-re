# AI Usage Log

How I use AI tools in this project, and how I verify what they produce.

**Policy (zones):**
- **Red (no AI):** timed drills, first attempts at exercises, core research code, derivations, threat model, application first drafts, and all MATS text.
- **Amber (AI reviews my work):** code review after my tests pass, debugging after a 20-minute solo attempt, critique of drafts.
- **Green (delegated, test-first):** environment, config, CI, plotting, log parsing, orchestration. I write the spec and acceptance test first, review every line, and log it here.

Updated after every Green task, and after Amber reviews that change my code. Claude drafts each row; I supply the verification and changes in my own words.

| Date | Task | Zone | What was delegated | How I verified it | What I changed |
|---|---|---|---|---|---|
| 2026-12-02 | Repo starter kit: CLAUDE.md, .claude/settings.json edit-deny guardrails, output style, .vscode no-autocomplete settings, .gitignore, requirements.txt, environment smoke tests, READMEs, SETUP.md | Green | Claude drafted all files | Ran pytest (passed, CUDA detected); Claude Code guardrail checks passed | |
| 2026-12-02 | src/aisre/utils/plotting.py ROC-curve helper | Green | Claude Code wrote it during a guardrail check | Read and ran it | |
| 2026-12-02 | .claude/settings.json: ARENA read access, ARENA edit-deny, solutions read-deny | Green | Claude drafted the settings | Three Claude Code checks: ARENA readable, solutions blocked, exercises/ edit blocked | |
| 2026-12-02 to 2026-12-04 | Plan design: training plan v3 to v4, processing an outside review, hiring-evidence checklist | Amber | Claude drafted plan documents from my decisions and an outside review | I made every gate decision; Claude checked the review's key claims against primary sources | |
| 2026-12-03 | .vscode/settings.json default interpreter set to the ARENA venv; CLAUDE.md Commands section | Green | Claude Code made the edits | Terminal prompt shows (.venv); which python points to the ARENA venv | |
| 2026-12-04 | Repo setup for plan v4: `CLAUDE.md` AI-use zones, this log, Claude Code output style, `requirements.txt` | Green | Claude drafted the config text from my plan decisions | Read every line; ran Claude Code guardrail checks (Red request refused, MATS request refused, `exercises/` edit blocked) | |
| 2026-12-04 | Per-task AI usage logging rule in `CLAUDE.md` and `AI_USAGE.md` | Green | Claude applied my rule text with formatting, wrote the new update-policy line in `AI_USAGE.md`, and committed both | By Inspection | NA |
| 2026-12-04 | README.md and SETUP.md updated for plan v4, revised after your review | Green | Claude drafted both files; Claude Code reviewed them and flagged 7 issues, which were fixed. Claude Code also changed the commit trailer in `CLAUDE.md` to `Co-Authored-By: Claude <noreply@anthropic.com>` | By inspection | |
| 2026-12-05 | Rewrite git history: gmail → GitHub noreply on all commits; put the SETUP.md email line into the initial commit; force-push main | Green | All of it: filter-branch with env and tree filters, backup bundle, force-push with lease, local ref/stash cleanup | By Inspection | |
