
from datetime import date, timedelta
import requests


def get_weather(lat, lon, start_date, duration):
    try:
        # Convert string date into date object
        start = date.fromisoformat(start_date)

        if duration <= 0:
            return {
                "summary": "",
                "note": "Duration must be greater than zero"
            }

        end = start + timedelta(days=duration - 1)

        today = date.today()

        # Check forecast date range
        if start < today or end > today + timedelta(days=14):
            return {
                "summary": "",
                "note": "Dates outside forecast window"
            }

        # Call Open-Meteo API
        response = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": lat,
                "longitude": lon,
                "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max",
                "timezone": "auto",
                "forecast_days": 16,
                "start_date": start.isoformat(),
                "end_date": end.isoformat()
            },
            timeout=20
        )

        response.raise_for_status()

        daily = response.json().get("daily", {})

        dates = daily.get("time", [])
        highs = daily.get("temperature_2m_max", [])
        lows = daily.get("temperature_2m_min", [])
        rain = daily.get("precipitation_probability_max", [])

        lines = []

        for i, day in enumerate(dates):

            if i < len(highs) and i < len(lows):

                rain_value = (
                    rain[i] if i < len(rain)
                    else "unknown"
                )

                lines.append(
                    f"{day}: "
                    f"{lows[i]}-{highs[i]}°C, "
                    f"Rain probability up to {rain_value}%"
                )

        return {
            "summary": "\n".join(lines),
            "sources": "Open-Meteo",
            "note": "Forecast may change. Recheck before departure."
        }

    except (
        requests.RequestException,
        ValueError,
        KeyError
    ):
        return {
            "summary": "",
            "note": "Weather service unavailable."
        }
