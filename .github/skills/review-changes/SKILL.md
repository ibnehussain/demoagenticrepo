---
name: review-changes
description: Review uncommitted or branch changes to the weather dashboard. Use before committing or opening a pull request.
---

# Review changes

Read the diff, then check:

- Correctness and missing-value handling.
- Payload fields match between `app.py` and `static/js/app.js`.
- Outbound requests use `params=` and `timeout=`.
- No `innerHTML` with API or user data, and no exception details returned to the client.
- Accessibility attributes are preserved.
- Tests cover new backend behavior and pass (`python -m pytest tests`).

Report findings by severity as `file:line: problem. fix.` Do not edit files unless asked.
