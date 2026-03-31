from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time

options = webdriver.ChromeOptions()
# options.add_argument("--headless")
options.add_argument("--disable-blink-features=AutomationControlled")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
try:
    url = "https://www.bim.com.tr/Categories/100/aktuel-urunler.aspx"
    print(f"Navigating to {url}...")
    driver.get(url)
    time.sleep(5)
    
    soup = BeautifulSoup(driver.page_source, "lxml")
    
    # Check what classes are available
    print("Top classes found:")
    for div in soup.find_all('div', limit=50):
        if div.get('class'):
            print(div.get('class'))
            
    # Try to find a product title specifically
    print("\nSearching for potential titles...")
    titles = soup.find_all(lambda tag: tag.name == 'div' and tag.text and len(tag.text) > 5 and len(tag.text) < 100)
    for t in titles[:5]:
        print(f"Tag: {t.name}, Class: {t.get('class')}, Text: {t.text.strip()[:50]}")

except Exception as e:
    print(e)
finally:
    driver.quit()
