
from datetime import date, datetime, timedelta
import requests


def get_weather(lat, lon, start_date, duration):

    try:
        # Convert input into date object
        if isinstance(start_date, str):
            start = date.fromisoformat(start_date)
        elif isinstance(start_date, datetime):
            start = start_date.date()
        else:
            start = start_date

        if duration <= 0:
            return {
                "summary": "",
                "note": "Duration must be greater than zero."
            }

        end = start + timedelta(days=duration - 1)
        today = date.today()

        # Open-Meteo supports up to 16 forecast days
        if start < today or end > today + timedelta(days=15):
            return {
                "summary": "",
                "note": "Selected dates are outside the 16-day forecast window."
            }

        # Fetch 16 days and filter the required dates
        response = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": lat,
                "longitude": lon,
                "daily": (
                    "temperature_2m_max,"
                    "temperature_2m_min,"
                    "precipitation_probability_max"
                ),
                "timezone": "auto",
                "forecast_days": 16
            },
            timeout=30
        )

        response.raise_for_status()

        data = response.json()
        daily = data.get("daily", {})

        dates = daily.get("time", [])
        highs = daily.get("temperature_2m_max", [])
        lows = daily.get("temperature_2m_min", [])
        rain = daily.get("precipitation_probability_max", [])

        lines = []

        for i, day in enumerate(dates):

            forecast_date = date.fromisoformat(day)

            # Include only selected travel dates
            if not (start <= forecast_date <= end):
                continue

            if i >= len(highs) or i >= len(lows):
                continue

            high = highs[i]
            low = lows[i]

            rain_value = (
                rain[i]
                if i < len(rain) and rain[i] is not None
                else "Unavailable"
            )

            if high is None or low is None:
                continue

            lines.append(
                f"{day}: {low}°C - {high}°C, "
                f"Rain probability: {rain_value}%"
            )

        if not lines:
            return {
                "summary": "",
                "note": "No weather data returned for selected dates."
            }

        return {
            "summary": "\n".join(lines),
            "sources": "Open-Meteo",
            "note": "Forecast may change. Recheck before departure."
        }

    except requests.RequestException as e:
        print(f"Weather API error: {e}")

        return {
            "summary": "",
            "note": f"Weather API connection failed: {e}"
        }

    except (ValueError, TypeError, KeyError) as e:
        print(f"Weather processing error: {e}")

        return {
            "summary": "",
            "note": f"Weather data processing failed: {e}"
        }
