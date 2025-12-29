import requests

def _from_ipapi():
    response = requests.get("http://ip-api.com/json/", timeout=5)
    data = response.json()
    return data.get("query")


def _from_jsonip():
    response = requests.get("https://jsonip.com/", timeout=5)
    data = response.json()
    return data.get("ip")


def resolve_ip(source: str):
    providers = {
        "ipapi": _from_ipapi,
        "jsonip": _from_jsonip
    }

    if source not in providers:
        raise ValueError("Unknown API type")

    return providers[source]()
