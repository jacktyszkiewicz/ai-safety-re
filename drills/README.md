# Timed drills (human-only folder)

Rules: 45–60 min timer, no autocomplete, no AI, no docs except the official PyTorch reference. Save each attempt as `weekNN_topic.py`, unedited after the timer ends.

## Log
| Week | Drill | Time | Finished? | What tripped me up |
|---|---|---|---|---|
| 0 | Softmax + Cross-entropy | 62 minutes | Softmax done, cross-entropy unfinished | First experience with pytorch syntaxes tripped me up quite a bit. Did not allow myself to look up help and only rely on PyTorch docs. Per-row target indexing and dimension handling tripped me up. Spent a considerable time after working to update my functions to pass a set of python tests written by CLAUDE (GREEN, logged in `AI_USAGE.md`) after the drill that caught edge cases (e.g. underflow causing log(0)). Fixed code in `week00_softmax_xent_fixed.py`; all tests in `test_week00_softmax_xent.py` pass. |
