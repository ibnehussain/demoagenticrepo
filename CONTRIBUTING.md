# Contributing

Thanks for helping improve the Weather Dashboard. It has a Flask backend and a vanilla HTML/CSS/JavaScript frontend, and uses the Open-Meteo APIs (no API key needed).

## Reporting bugs and requesting features
Search the existing issues first. If yours is new, open one with the **Bug report** or **Feature request** template.

## Setup
You need Python 3 (CI uses 3.13).

```bash
python -m venv .venv
source .venv/bin/activate      # Windows PowerShell: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt pytest
python app.py
```

Open http://127.0.0.1:5000/. To use a different port, set the `PORT` environment variable.

## Project layout
| Path | Purpose |
| ---- | ------- |
| `app.py` | Flask routes and Open-Meteo calls |
| `templates/index.html` | Page markup |
| `static/js/app.js` | Form handling, fetching and rendering |
| `static/css/styles.css` | Styles |
| `tests/test_app.py` | pytest tests for the Flask routes |

## Workflow
1. Create a branch from an up-to-date `main`, such as `feature/hourly-forecast` or `fix/empty-city-error`.
2. Make a small, focused change.
3. Run the tests.
4. Commit with a short, clear message that describes the change.
5. Open a pull request and fill in the template.

## Coding guidelines
Follow the existing style. There is no linter or build step.

### Backend
- Call Open-Meteo from `app.py`, never from the browser.
- Pass query values through `params=` and set `timeout=REQUEST_TIMEOUT_SECONDS` on every outbound request.
- Return errors as `{"error": "<message>"}` without exposing exception details:

  | Status | Meaning |
  | ------ | ------- |
  | 400 | Bad input |
  | 404 | Unknown city |
  | 502 | Upstream or network failure |
  | 504 | Timeout |
  | 500 | Anything else |

- Log unexpected exceptions with `app.logger.exception`.
- If you change the response shape, update `renderWeather` in `app.js` too.

### Frontend
- Do not add frameworks or build tools.
- Render API data with `textContent` and DOM methods, never `innerHTML`.
- Show and hide elements with the `hidden` attribute.
- Each `weatherDescriptions` entry needs `label`, `icon` and `theme` (`clear`, `cloudy`, `rain` or `snow`).
- Keep accessibility attributes and labels. Units are °C and km/h.
- Keep the Open-Meteo attribution in the footer.

## Testing
```bash
python -m pytest tests
```

- Add or update tests when backend behavior changes.
- Never call the real Open-Meteo APIs in tests. Use the `mock_get` fixture.
- There are no frontend tests, so check UI changes in a browser at desktop and mobile widths.

GitHub Actions runs the tests on every pull request and on pushes to `main`.

## Pull requests
- Link the related issue.
- Include screenshots for UI changes.
- Never commit secrets or virtual environments.
- Do not add dependencies without a clear need.
