from __future__ import annotations

import os
import httpx


async def get_weather(lat: float | None = None, lon: float | None = None) -> dict:
    """
    Fetch current/tomorrow weather from OpenWeatherMap.
    Gracefully falls back if OPENWEATHER_API_KEY is not set.
    """
    api_key = os.getenv("OPENWEATHER_API_KEY", "").strip()
    if not api_key:
        return {
            "temp": 30,
            "condition": "Offline default",
            "humidity": 60,
            "description": "Weather data unavailable — set OPENWEATHER_API_KEY",
            "rain_likely": False,
            "available": False,
        }

    lat_val = lat if lat is not None else float(os.getenv("VENDOR_LAT", "13.0827"))
    lon_val = lon if lon is not None else float(os.getenv("VENDOR_LON", "80.2707"))

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "lat": lat_val,
        "lon": lon_val,
        "appid": api_key,
        "units": "metric",
    }

    try:
        async with httpx.AsyncClient(timeout=8.0) as client:
            resp = await client.get(url, params=params)
            resp.raise_for_status()
            data = resp.json()

        weather_info = data.get("weather", [{}])[0]
        main_info = data.get("main", {})
        condition = weather_info.get("main", "Clear")
        description = weather_info.get("description", "clear sky")
        rain_likely = condition.lower() in {"rain", "drizzle", "thunderstorm"}

        return {
            "temp": round(float(main_info.get("temp", 30))),
            "condition": condition,
            "humidity": int(main_info.get("humidity", 60)),
            "description": description,
            "rain_likely": rain_likely,
            "available": True,
        }
    except Exception:
        return {
            "temp": 30,
            "condition": "unknown",
            "humidity": 60,
            "description": "Weather API unreachable — using offline defaults",
            "rain_likely": False,
            "available": False,
        }
