import requests
from bs4 import BeautifulSoup

url = "https://www.bim.com.tr/Categories/100/aktuel-urunler.aspx"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

try:
    print(f"Fetching {url}...")
    response = requests.get(url, headers=headers, verify=False)
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Try to find product cards
    # Looking for common patterns like 'product', 'item', 'card'
    products = soup.select('.product') 
    if not products:
        products = soup.select('.subButton') # Sometimes Bim uses this for items
    if not products:
        # Generic fallback to inspect structure
        print("Standard selectors failed. Printing page structure snippet...")
        body = soup.find('body')
        print(body.prettify()[:1000])
    
    print(f"Found {len(products)} potential products")
    
    for i, p in enumerate(products[:3]):
        print(f"\n--- Product {i+1} ---")
        print(p.prettify()[:500])
        
        # Try to extract details
        title = p.select_one('.title')
        price = p.select_one('.price')
        
        if title: print(f"Title: {title.text.strip()}")
        if price: print(f"Price: {price.text.strip()}")

except Exception as e:
    print(f"Error: {e}")
