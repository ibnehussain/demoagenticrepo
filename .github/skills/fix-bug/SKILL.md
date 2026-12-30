---
name: fix-bug
description: Fix a bug in the weather dashboard with a regression test. Use when something is broken or behaves unexpectedly.
---

# Fix a bug

1. Restate the symptom, expected behavior, and steps to reproduce. Ask if any are unclear.
2. Find the root cause in the code before editing.
3. For backend bugs, add a failing test in `tests/test_app.py` using the `mock_get` fixture.
4. Make the smallest fix.
5. Run `python -m pytest tests`.
6. For frontend bugs, there are no automated tests. State the manual browser check to run.
7. Report the cause, the change, and what was verified.
