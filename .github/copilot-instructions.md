# Copilot instructions

## Project
Weather dashboard: a Flask backend with a vanilla HTML/CSS/JavaScript frontend, using the Open-Meteo geocoding and forecast APIs (no API key).

## Layout
- `app.py`: Flask app. `GET /` renders the page. `GET /weather` and `GET /api/weather` take `?city=` and return JSON.
- `templates/index.html`: page markup.
- `static/js/app.js`: form handling, fetch, rendering (calls `/weather`).
- `static/css/styles.css`: styles.
- `tests/test_app.py`: pytest tests for the Flask routes.

## Run
```bash
pip install -r requirements.txt
python app.py   # http://127.0.0.1:5000/ (override the port with PORT)
```
There is no linter or build step.

## Test
```bash
pip install pytest
python -m pytest tests
```
- Run the tests after changing `app.py`, and add tests for new behavior.
- Never call the real Open-Meteo APIs in tests. Patch `requests.get` with the `mock_get` fixture.

## Backend conventions
- The browser calls only the Flask API. Call Open-Meteo from `app.py`, not from JavaScript.
- Pass `timeout=REQUEST_TIMEOUT_SECONDS` on every outbound request, and pass query values through `params=`.
- Return errors as `{"error": "<message>"}`: 400 for bad input, 404 for unknown city, 502 for upstream failure, 504 for timeout, 500 otherwise. Do not expose exception details to the client.
- Log unexpected exceptions with `app.logger.exception`.
- Keep the success payload shape (`location`, `current`, `forecast`) in sync with `renderWeather` in `app.js`.

## Frontend conventions
- No frameworks or build tools.
- Render API data with `textContent` and DOM methods, never `innerHTML`.
- Show and hide elements with the `hidden` attribute.
- Map weather codes in `weatherDescriptions`. Each entry needs `label`, `icon`, and `theme` (`clear`, `cloudy`, `rain`, `snow`).
- Preserve accessibility attributes (`aria-*`, `role`, labels).
- Units are °C and km/h.

## General
- Make small, focused changes and do not add dependencies without a clear need.
- Keep the Open-Meteo attribution in the footer.
- Do not commit secrets or virtual environments.
- Follow the existing code style and conventions throughout the project.
- Write clear and concise commit messages that describe the changes made.