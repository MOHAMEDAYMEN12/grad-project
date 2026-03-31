import requests
from bs4 import BeautifulSoup
import sys

sys.stdout = open("sok_analysis.txt", "w", encoding="utf-8")
sys.stderr = sys.stdout

url = "https://www.sokmarket.com.tr/cep-telefonu-c-2036"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

try:
    response = requests.get(url, headers=headers, timeout=10)
    print(f"Status Code: {response.status_code}")
    soup = BeautifulSoup(response.text, 'lxml')
    
    # Try to find product cards
    # Common classes: product, card, item
    products = soup.select('div[class*="product"]')
    if not products:
        products = soup.select('div[class*="card"]')
        
    print(f"Found {len(products)} potential product elements.")
    
    if products:
        first = products[0]
        print("First product HTML:")
        print(first.prettify()[:1000])
        
except Exception as e:
    print(f"Error: {e}")
