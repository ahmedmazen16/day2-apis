"""Check which test APIs are reachable from this network."""
import requests

SITES = {
    "JSONPlaceholder": "https://jsonplaceholder.typicode.com/posts/1",
    "httpbin": "https://httpbin.org/get",
    "Postman Echo": "https://postman-echo.com/get",
    "Open-Meteo": "https://api.open-meteo.com/v1/forecast?latitude=30.04&longitude=31.24&current=temperature_2m",
}

for name, url in SITES.items():
    try:
        response = requests.get(url, timeout=10)
        print(f"OK      {name}: status {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"FAILED  {name}: {type(e).__name__}")