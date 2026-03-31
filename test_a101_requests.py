import requests
import sys

url = "https://www.a101.com.tr/elektronik/cep-telefonu/"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

try:
    response = requests.get(url, headers=headers, timeout=10)
    with open("a101_full.html", "w", encoding="utf-8") as f:
        f.write(response.text)
    print("Saved a101_full.html")
except Exception as e:
    print(f"Error: {e}")
