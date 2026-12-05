# AI Usage Log

How I use AI tools in this project, and how I verify what they produce.

**Policy (zones):**
- **Red (no AI):** timed drills, first attempts at exercises, core research code, derivations, threat model, application first drafts, and all MATS text.
- **Amber (AI reviews my work):** code review after my tests pass, debugging after a 20-minute solo attempt, critique of drafts.
- **Green (delegated, test-first):** environment, config, CI, plotting, log parsing, orchestration. I write the spec and acceptance test first, review every line, and log it here.

Updated every Sunday.

| Date | Task | Zone | What was delegated | How I verified it | What I changed |
|---|---|---|---|---|---|
| 2026-12-04 | Repo setup for plan v4: `CLAUDE.md` AI-use zones, this log, Claude Code output style, `requirements.txt` | Green | Claude drafted the config text from my plan decisions | Read every line; ran Claude Code guardrail checks (Red request refused, MATS request refused, `exercises/` edit blocked) | |
