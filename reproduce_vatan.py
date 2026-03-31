from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time

def scrape_vatan():
    chrome_options = webdriver.ChromeOptions()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
    
    try:
        url = "https://www.vatanbilgisayar.com/cep-telefonu-modelleri/"
        print(f"Navigating to {url}...")
        driver.get(url)
        time.sleep(5)
        
        soup = BeautifulSoup(driver.page_source, 'lxml')
        product_list = soup.find_all('div', class_='product-list--list-page')
        
        if not product_list:
            print("No products found! Dump of page source snippet:")
            print(soup.prettify()[:1000])
            return

        print(f"Found {len(product_list)} products. analyzing first 3...")
        
        for i, product in enumerate(product_list[:3]):
            print(f"--- Product {i+1} ---") # Encoding issue handled by file logging mostly, but keeping simple print for progress
            
            with open("vatan_debug_log.txt", "a", encoding="utf-8") as f:
                f.write(f"--- Product {i+1} ---\n")
                
                name_tag = product.find('div', class_='product-list__product-name')
                name = name_tag.text.strip() if name_tag else "Unknown"
                f.write(f"Name: {name}\n")
                
                # Fixed: div -> span
                price_tag = product.find('span', class_='product-list__price')
                price_text = price_tag.text.strip() if price_tag else "None"
                f.write(f"Raw Price Text: '{price_text}'\n")
                
                # Fixed: product-list__link -> product-list-link
                link_tag = product.find('a', class_='product-list-link')
                # If not found inside, maybe the product div itself is wrapped or adjacent? 
                # Actually in the dump, the 'a' is a child of the div.
                link = link_tag.get('href') if link_tag else "None"
                f.write(f"Link Href: {link}\n")
                
                img_tag = product.find('img')
                img_src = img_tag.get('data-src') or img_tag.get('src') if img_tag else "None"
                f.write(f"Image Src: {img_src}\n\n")

    except Exception as e:
        print(f"Error: {e}")
    finally:
        driver.quit()

if __name__ == "__main__":
    scrape_vatan()
