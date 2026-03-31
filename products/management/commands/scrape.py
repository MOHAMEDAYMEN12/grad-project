from django.core.management.base import BaseCommand
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
import time
from products.models import Product

class Command(BaseCommand):
    help = 'Scrape products from multiple stores'

    def handle(self, *args, **options):
        self.stdout.write("Starting multi-store scraper...")
        
        chrome_options = webdriver.ChromeOptions()
        # chrome_options.add_argument("--headless")  # Commented out for debugging visibility if needed
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
        
        driver = None
        try:
            service = Service(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=chrome_options)
            
            self.scrape_vatan(driver)
            self.scrape_a101(driver)
            self.scrape_sok(driver)
            self.scrape_amazon(driver)
            
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Global Scraper failed: {e}"))
        finally:
            if driver:
                driver.quit()

    def scrape_vatan(self, driver):
        try:
            url = "https://www.vatanbilgisayar.com/cep-telefonu-modelleri/"
            self.stdout.write(f"Scraping Vatan: {url}")
            driver.get(url)
            time.sleep(5)
            
            soup = BeautifulSoup(driver.page_source, 'lxml')
            product_list = soup.find_all('div', class_='product-list--list-page')
            
            if not product_list:
                self.stdout.write(self.style.WARNING("No products found on Vatan."))
                return

            count = 0
            for product in product_list:
                try:
                    name_tag = product.find('div', class_='product-list__product-name')
                    name = name_tag.text.strip() if name_tag else "Unknown"
                    
                    price_tag = product.find('span', class_='product-list__price')
                    price_str = price_tag.text.strip().replace('.', '').replace(' TL', '').replace(',', '.') if price_tag else "0"
                    price = float(price_str)
                    
                    img_tag = product.find('img')
                    image_url = img_tag.get('data-src') or img_tag.get('src') if img_tag else None
                    
                    link_tag = product.find('a', class_='product-list-link')
                    if link_tag:
                        href = link_tag.get('href')
                        if href.startswith('http'):
                            link = href
                        else:
                            link = "https://www.vatanbilgisayar.com" + href
                    else:
                        link = None

                    Product.objects.create(
                        name=name,
                        price=price,
                        market="Vatan Bilgisayar",
                        category="Electronics",
                        image_url=image_url,
                        link=link
                    )
                    count += 1
                except Exception:
                    continue
            
            self.stdout.write(self.style.SUCCESS(f"Vatan: Scraped {count} products."))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Vatan Scraper Error: {e}"))

    def scrape_a101(self, driver):
        urls = [
            ("https://www.a101.com.tr/elektronik/cep-telefonu/", "Electronics"),
            ("https://www.a101.com.tr/market/gida-urunleri/", "Food"),
        ]
        
        for url, category in urls:
            try:
                self.stdout.write(f"Scraping A101 [{category}]: {url}")
                driver.get(url)
                time.sleep(5)
            
                soup = BeautifulSoup(driver.page_source, "lxml")
                products = soup.select('div[id^="product-card-"]')
                
                if not products:
                    self.stdout.write(self.style.WARNING(f"No products found on A101 ({category})"))
                    continue

                count = 0
                for item in products:
                    try:
                        name_tag = item.find('h3')
                        price_tag = item.find('span', class_='text-base')
                        link_tag = item.find('a')
                        img_tag = item.find('img')

                        if not name_tag or not price_tag:
                            continue

                        name = name_tag.text.strip()
                        price = price_tag.text.strip().replace('₺', '').replace('.', '').replace(',', '.').strip()
                        
                        link = link_tag['href'] if link_tag else ""
                        if link and not link.startswith("http"):
                            link = "https://www.a101.com.tr" + link
                            
                        image_url = img_tag['src'] if img_tag else ""

                        Product.objects.create(
                            name=name,
                            price=float(price) if price else 0.0,
                            market="A101",
                            category=category,
                            image_url=image_url,
                            link=link
                        )
                        count += 1
                    except Exception as e:
                        continue
    
                self.stdout.write(self.style.SUCCESS(f"Scraped {count} products from A101 - {category}"))

            except Exception as e:
                self.stdout.write(self.style.ERROR(f"Error scraping A101 category {category}: {e}"))

    def scrape_amazon(self, driver):
        searches = [
            ("cep+telefonu", "Electronics"),
            ("gida", "Food"),
        ]
        
        for query, category in searches:
            try:
                url = f"https://www.amazon.com.tr/s?k={query}"
                self.stdout.write(f"Scraping Amazon [{category}]: {url}")
                driver.get(url)
            
            # Wait for results
            try:
                WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "div[data-component-type='s-search-result']"))
                )
            except:
                self.stdout.write(self.style.WARNING("Timeout waiting for Amazon results."))
            
            soup = BeautifulSoup(driver.page_source, "lxml")
            products = soup.select("div[data-component-type='s-search-result']")
            
            if not products:
                self.stdout.write(self.style.WARNING("No products found on Amazon."))
                with open("amazon_debug_failed.html", "w", encoding="utf-8") as f:
                    f.write(driver.page_source)
                return

            count = 0
            for item in products:
                try:
                    title_tag = item.select_one("h2 span")
                    price_whole = item.select_one("span.a-price-whole")
                    price_fraction = item.select_one("span.a-price-fraction")
                    link_tag = item.select_one("h2 a")
                    img_tag = item.select_one("img.s-image")

                    if not title_tag or not price_whole:
                        continue

                    name = title_tag.text.strip()
                    
                    # Price parsing (Amazon TR format: 1.234,56)
                    # price_whole text is like "1.234," so we remove . and ,
                    p_whole = price_whole.text.strip().replace('.', '').replace(',', '')
                    p_frac = price_fraction.text.strip() if price_fraction else "00"
                    price_str = f"{p_whole}.{p_frac}"
                    price = float(price_str)

                    link = "https://www.amazon.com.tr" + link_tag['href'] if link_tag else ""
                    image_url = img_tag['src'] if img_tag else ""

                    Product.objects.create(
                        name=name,
                        price=price,
                        market="Amazon",
                        category=category,
                        image_url=image_url,
                        link=link
                    )
                    count += 1
                except Exception:
                    continue

            self.stdout.write(self.style.SUCCESS(f"Scraped {count} products from Amazon - {category}"))

        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Error scraping Amazon: {e}"))

    def scrape_sok(self, driver):
        searches = [
            ("cep+telefonu", "Electronics"),
            ("gida", "Food"),
        ]
        
        for query, category in searches:
            try:
                url = f"https://www.sokmarket.com.tr/arama?q={query}"
                self.stdout.write(f"Scraping Sok [{category}]: {url}")
                driver.get(url)
            
            # Wait for results
            try:
                WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "a[href^='/']"))
                )
            except:
                self.stdout.write(self.style.WARNING("Timeout waiting for Sok results."))

            soup = BeautifulSoup(driver.page_source, "lxml")
            # Select 'a' tags that look like product links in the grid
            # Based on research, they are just 'a' tags with relative links in the main area.
            # We'll filter for those containing some price/title structure if possible, or just all 'a's with href starting with / and containing a div/span structure.
            # A safer bet based on research:
            products = soup.select("div.content-wrapper a[href^='/']") 
            # If 'content-wrapper' isn't reliable, we can try a broader select and filter.
            if not products:
                 products = soup.select("a[href^='/']")

            count = 0
            for item in products:
                try:
                    # Based on browser agent: Title is in a div, Price in a span
                    # We need to be careful not to pick up nav links. 
                    # Product links usually have a specific structure.
                    
                    title_div = item.find('div', class_=lambda x: x and 'text' in x) # Heuristic: class often contains 'text' or 'title'
                    # Or just the first div with text
                    divs = item.find_all('div')
                    title = ""
                    for d in divs:
                        if d.text.strip():
                            title = d.text.strip()
                            break
                    
                    spans = item.find_all('span')
                    price_str = ""
                    for s in spans:
                        if '₺' in s.text or ',' in s.text: # Heuristic for price
                            price_str = s.text.strip()
                            break
                    
                    img_tag = item.find('img')
                    
                    if not title or not price_str:
                        continue
                        
                    # Filter out non-product links (like categories)
                    if len(title) < 5: 
                        continue

                    # Parse price: "123,45 ₺" -> 123.45
                    clean_price = price_str.replace('₺', '').replace('.', '').replace(',', '.').strip()
                    price = float(clean_price)

                    link = "https://www.sokmarket.com.tr" + item['href']
                    image_url = img_tag['src'] if img_tag else ""

                    Product.objects.create(
                        name=title,
                        price=price,
                        market="Sok",
                        category=category,
                        image_url=image_url,
                        link=link
                    )
                    count += 1
                except Exception:
                    continue

            self.stdout.write(self.style.SUCCESS(f"Scraped {count} products from Sok - {category}"))

        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Error scraping Sok: {e}"))
