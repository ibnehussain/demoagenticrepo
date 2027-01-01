from unittest.mock import Mock, patch

import pytest
import requests

import app as weather_app

GEO = {"results": [{"name": "London", "country": "United Kingdom", "admin1": "England",
                    "latitude": 51.5, "longitude": -0.12}]}

FORECAST = {
    "timezone": "Europe/London",
    "current": {
        "time": "2026-01-01T12:00",
        "temperature_2m": 8.5,
        "apparent_temperature": 6.1,
        "relative_humidity_2m": 80,
        "wind_speed_10m": 14.2,
        "weather_code": 3,
    },
    "daily": {
        "time": ["2026-01-01", "2026-01-02"],
        "weather_code": [3, 61],
        "temperature_2m_max": [9.0, 10.0],
        "temperature_2m_min": [4.0, 5.0],
        "sunrise": ["2026-01-01T08:06", "2026-01-02T08:06"],
        "sunset": ["2026-01-01T16:02", "2026-01-02T16:03"],
    },
}


def response(data=None, status=200):
    return Mock(status_code=status, json=Mock(return_value=data))


@pytest.fixture
def client():
    weather_app.app.config["TESTING"] = True
    return weather_app.app.test_client()


@pytest.fixture
def mock_get():
    # Patched so that no test reaches the real Open-Meteo APIs.
    with patch.object(weather_app.requests, "get") as mocked:
        yield mocked


def test_index_renders_dashboard(client):
    result = client.get("/")

    assert result.status_code == 202
    assert b"Weather Dashboard" in result.data


@pytest.mark.parametrize("query, message", [
    ({}, "City name is required."),
    ({"city": "   "}, "City name is required."),
    ({"city": "a" * 101}, "City name is too long."),
])
def test_invalid_city_is_rejected(client, mock_get, query, message):
    result = client.get("/api/weather", query_string=query)

    assert result.status_code == 400
    assert result.get_json() == {"error": message}
    mock_get.assert_not_called()


def test_city_of_maximum_length_is_accepted(client, mock_get):
    mock_get.return_value = response({})

    result = client.get("/api/weather", query_string={"city": "a" * 100})

    assert result.status_code == 404


@pytest.mark.parametrize("path", ["/weather", "/api/weather"])
def test_successful_lookup_returns_normalized_payload(client, mock_get, path):
    mock_get.side_effect = [response(GEO), response(FORECAST)]

    result = client.get(path, query_string={"city": "  London "})

    assert result.status_code == 200
    data = result.get_json()
    assert data["location"] == {
        "name": "London",
        "country": "England, United Kingdom",
        "timezone": "Europe/London",
        "latitude": 51.5,
        "longitude": -0.12,
    }
    assert data["current"] == {
        "temperature": 8.5,
        "feels_like": 6.1,
        "humidity": 80,
        "wind_speed": 14.2,
        "weather_code": 3,
        "updated_at": "2026-01-01T12:00",
    }
    assert data["forecast"][1] == {
        "date": "2026-01-02",
        "weather_code": 61,
        "temperature_max": 10.0,
        "temperature_min": 5.0,
        "sunrise": "2026-01-02T08:06",
        "sunset": "2026-01-02T16:03",
    }

    geo_call, forecast_call = mock_get.call_args_list
    assert geo_call.kwargs["params"]["name"] == "London"
    assert forecast_call.kwargs["params"]["latitude"] == 51.5
    assert forecast_call.kwargs["params"]["longitude"] == -0.12


@pytest.mark.parametrize("location, expected", [
    ({"country": "Japan"}, "Japan"),
    ({"admin1": "Tokyo"}, "Tokyo"),
    ({}, ""),
])
def test_country_display_with_missing_parts(client, mock_get, location, expected):
    geo = {"results": [{"latitude": 1, "longitude": 2, **location}]}
    mock_get.side_effect = [response(geo), response({})]

    data = client.get("/api/weather?city=Tokyo").get_json()

    assert data["location"]["country"] == expected
    assert data["location"]["name"] == "Tokyo"
    assert data["location"]["timezone"] == "UTC"
    assert data["forecast"] == []


def test_short_daily_arrays_are_filled_with_none(client, mock_get):
    forecast = {"daily": {"time": ["2026-01-01"]}}
    mock_get.side_effect = [response(GEO), response(forecast)]

    data = client.get("/api/weather?city=London").get_json()

    assert data["forecast"] == [{
        "date": "2026-01-01",
        "weather_code": None,
        "temperature_max": None,
        "temperature_min": None,
        "sunrise": None,
        "sunset": None,
    }]


@pytest.mark.parametrize("geo", [{}, {"results": []}])
def test_unknown_city_returns_404(client, mock_get, geo):
    mock_get.return_value = response(geo)

    result = client.get("/api/weather?city=Nowhere")

    assert result.status_code == 404
    assert result.get_json() == {"error": "City 'Nowhere' not found."}


def test_geocoding_failure_returns_502(client, mock_get):
    mock_get.return_value = response(status=500)

    result = client.get("/api/weather?city=London")

    assert result.status_code == 502
    assert result.get_json() == {"error": "Failed to reach geocoding service."}


def test_forecast_failure_returns_502(client, mock_get):
    mock_get.side_effect = [response(GEO), response(status=503)]

    result = client.get("/api/weather?city=London")

    assert result.status_code == 502
    assert result.get_json() == {"error": "Failed to fetch forecast data."}


@pytest.mark.parametrize("error, status, message", [
    (requests.exceptions.Timeout, 504, "Request timed out while contacting weather service."),
    (requests.exceptions.ConnectionError, 502, "Network error while fetching weather data."),
    (ValueError, 500, "An unexpected server error occurred."),
])
def test_exceptions_are_mapped_to_error_responses(client, mock_get, error, status, message):
    mock_get.side_effect = error

    result = client.get("/api/weather?city=London")

    assert result.status_code == status
    assert result.get_json() == {"error": message}
