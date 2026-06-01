import json
import requests
from database import get_kv, set_kv, get_kv_age_hours

KV_RATE_KEY = "usd_rub_rate"
CACHE_HOURS = 6


def fetch_rate_from_api() -> float:
    try:
        resp = requests.get(
            "https://open.er-api.com/v6/latest/USD",
            timeout=10,
        )
        data = resp.json()
        rate = data["rates"]["RUB"]
        return float(rate)
    except Exception:
        pass

    try:
        resp = requests.get(
            "https://api.exchangerate-api.com/v4/latest/USD",
            timeout=10,
        )
        data = resp.json()
        rate = data["rates"]["RUB"]
        return float(rate)
    except Exception:
        pass

    return 90.0


def get_usd_rub_rate() -> float:
    cached = get_kv(KV_RATE_KEY)
    age = get_kv_age_hours(KV_RATE_KEY)

    if cached and age is not None and age < CACHE_HOURS:
        return float(cached)

    rate = fetch_rate_from_api()
    set_kv(KV_RATE_KEY, str(rate))
    return rate


def usd_to_rub(usd: float) -> float:
    rate = get_usd_rub_rate()
    return usd * rate


def format_rub(amount: float) -> str:
    return f"₽{amount:,.2f}"


def format_usd(amount: float) -> str:
    return f"${amount:,.2f}"
