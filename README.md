# ai-safety-re

Jack Tyszkiewicz's working repo for a transition from radar modeling and simulation into AI safety research engineering (Dec 2026 – Jun 2027).

## Research direction

**Sequential detection for trajectory-level AI Control monitoring.** When an untrusted AI agent spreads a harmful action across many individually benign-looking steps, per-step monitors can miss it. This project tests whether explicit sequential detectors (CUSUM, correlation-aware SPRT, M-of-N), borrowed from radar detection theory, catch distributed attacks *before the side task completes*, at a matched audit budget, compared with the monitoring baselines practitioners already use (full-history LLM monitor, "three strikes" auditing, sliding window). It also looks at how a cost-constrained attacker would respond. Experiments run in a multi-step ControlArena setting. The final research question is set in early January 2027 after a literature review.

## Layout

| Folder / file | Contents | Who writes it |
|---|---|---|
| `exercises/` | ARENA exercises (Chapters 0, 1, 3) | Me only |
| `drills/` | Weekly timed coding drills (no AI, no autocomplete) | Me only |
| `src/aisre/core/` | Research code: detectors, aggregators, calibration | Me only |
| `src/aisre/utils/` | Plotting, I/O, log parsing, cost tracking | Me + Claude (delegated, test-first) |
| `scripts/` | Run scripts, experiment orchestration | Me + Claude (delegated, test-first) |
| `tests/` | Tests | Me (Claude when asked) |
| `notes/` | Paper notes, research question drafts | Me |
| `AI_USAGE.md` | Log of every AI-assisted task and how I verified it | Me |
| `CLAUDE.md` | Rules Claude Code follows in this repo | Me |

## How I use AI in this repo

I use Claude as a tutor, reviewer and collaborator under explicit rules:
- **No AI:** drills, first attempts at exercises, core research code, derivations, threat model, pre-registered predictions.
- **AI as reviewer:** code review after my tests pass, debugging after a solo attempt, critique of drafts.
- **AI as collaborator:** environment, config, CI, plotting and orchestration. I write the spec and acceptance test first, review every line, and log it in [`AI_USAGE.md`](AI_USAGE.md).

The rules are enforced in `CLAUDE.md` and `.claude/settings.json` (Claude Code is blocked from editing the "me only" folders). AI-assisted commits carry a `Co-Authored-By: Claude` trailer.

## Learning timeline

| Date | Milestone |
|---|---|
| 2026-12-02 | Environment set up: WSL2, PyTorch + CUDA, ARENA, Claude Code with guardrails |
| 2026-12-04 | Plan v4 finalized; AI-use policy and `AI_USAGE.md` added |
| _2026-12-07_ | _Phase 1 starts: ARENA Chapter 0_ |

## Setup

See [`SETUP.md`](SETUP.md).
