---
name: add-feature
description: Add a feature to the weather dashboard across backend, frontend, and tests. Use for new data fields, UI elements, or endpoints.
---

# Add a feature

1. Restate the feature and its acceptance criteria. Ask if anything is unclear.
2. List the files to change and wait for approval if more than three are affected.
3. Backend: request any new Open-Meteo fields in `app.py` and add them to the JSON payload.
4. Frontend: add markup in `templates/index.html`, render it in `static/js/app.js`, and style it in `static/css/styles.css`.
5. Handle missing values (`None` / `null`).
6. Add tests in `tests/test_app.py` and run `python -m pytest tests`.
7. Update `README.md` if usage or features change.
