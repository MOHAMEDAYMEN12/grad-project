import requests
from bs4 import BeautifulSoup
import sys

sys.stdout = open("amazon_analysis.txt", "w", encoding="utf-8")
sys.stderr = sys.stdout

url = "https://www.amazon.com.tr/s?k=cep+telefonu"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
    "Referer": "https://www.google.com/"
}

try:
    response = requests.get(url, headers=headers, timeout=10)
    print(f"Status Code: {response.status_code}")
    soup = BeautifulSoup(response.text, 'lxml')
    
    # Amazon usually uses div[data-component-type="s-search-result"]
    products = soup.select('div[data-component-type="s-search-result"]')
    
    print(f"Found {len(products)} potential product elements.")
    
    if products:
        first = products[0]
        print("First product HTML:")
        print(first.prettify()[:1000])
        
except Exception as e:
    print(f"Error: {e}")
