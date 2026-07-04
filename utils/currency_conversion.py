import requests
from requests.auth import HTTPBasicAuth

def get_usd_ask_rate(currency: str) -> float:
    url = "https://xecdapi.xe.com/v1/bid_ask"
    response = requests.get(
        url,
        params={
            "from": "USD",
            "to": currency.upper(),
        },
        auth=HTTPBasicAuth("your_id", "your_password"),
        timeout=10,
    )

    response.raise_for_status()

    data = response.json()

    rates = data.get("rates")
    if not rates:
        raise ValueError("В ответе отсутствует rates")

    return float(rates[0]["ask"])
