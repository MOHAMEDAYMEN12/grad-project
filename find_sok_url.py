import requests
from bs4 import BeautifulSoup
import sys

sys.stdout = open("sok_links.txt", "w", encoding="utf-8")
sys.stderr = sys.stdout

url = "https://www.sokmarket.com.tr"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

try:
    response = requests.get(url, headers=headers, timeout=10)
    soup = BeautifulSoup(response.text, 'lxml')
    
    links = soup.find_all('a', href=True)
    for link in links:
        href = link['href']
        text = link.text.strip()
        if 'telefon' in href.lower() or 'telefon' in text.lower():
            print(f"Text: {text}, Href: {href}")
            
except Exception as e:
    print(f"Error: {e}")
