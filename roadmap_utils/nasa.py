"""Bounded NASA APOD requests with explicit, safe offline examples."""
from datetime import date
import requests

APOD_URL = "https://api.nasa.gov/planetary/apod"


def validate_date(value):
    try:
        selected = date.fromisoformat(str(value))
    except (TypeError, ValueError) as exc:
        raise ValueError("Use an ISO date: YYYY-MM-DD.") from exc
    if not date(1995, 6, 16) <= selected <= date.today():
        raise ValueError("APOD date must be from 1995-06-16 through today.")
    return selected.isoformat()


def offline_apod(selected, reason="Offline mode selected."):
    return {"date": selected, "title": "Educational star-field simulation",
            "explanation": "Locally generated stars illustrate an offline astronomy view. "
                           "This is a synthetic image, not a NASA APOD photograph.",
            "media_type": "image", "url": None, "source": "synthetic offline example",
            "offline": True, "status": reason, "copyright": "Generated for this roadmap"}


def get_apod(selected, api_key="", offline=True, session=None):
    selected = validate_date(selected)
    if offline:
        return offline_apod(selected)
    if not api_key:
        return offline_apod(selected, "No NASA_API_KEY configured; using offline example.")
    client = session if session is not None else requests
    try:
        response = client.get(APOD_URL, params={"api_key": api_key, "date": selected},
                              timeout=(3.05, 12))
        response.raise_for_status()
        payload = response.json()
        if not isinstance(payload, dict):
            raise ValueError("Expected an APOD object.")
        required = ("title", "explanation", "date", "media_type", "url")
        if any(not isinstance(payload.get(key), str) or not payload[key] for key in required):
            raise ValueError("Missing APOD fields.")
        if payload["media_type"] not in {"image", "video"} or not payload["url"].startswith("https://"):
            raise ValueError("Unsupported media or URL.")
        if payload["date"] != selected:
            raise ValueError("Response date differs from requested date.")
        return {**payload, "source": "NASA APOD API", "offline": False, "status": "Live API response"}
    except (requests.RequestException, ValueError, TypeError):
        # Never include exception URLs: they can contain the API key.
        return offline_apod(selected, "APOD request failed or returned invalid data; using offline example.")
