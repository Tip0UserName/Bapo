import requests

def _from_ipapi():
    response = requests.get("http://ip-api.com/json/", timeout=5)
    response.raise_for_status()
    return response.json().get("query")


def _from_jsonip():
    response = requests.get("https://jsonip.com/", timeout=5)
    response.raise_for_status()
    return response.json().get("ip")


def resolve_ip(source: str):
    source = (source or "").strip().lower()

    providers = {
        "ipapi": _from_ipapi,
        "jsonip": _from_jsonip,
    }

    if source not in providers:
        raise ValueError(f"Unknown API type: {repr(source)}")

    return providers[source]()
