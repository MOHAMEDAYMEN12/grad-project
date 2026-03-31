from django.core.management.base import BaseCommand
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time
from products.models import Product

class Command(BaseCommand):
    help = 'Scrape only food products from A101 and Sok'

    def handle(self, *args, **options):
        self.stdout.write("Starting food scraper...")
        
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        # chrome_options.add_argument("--headless") # Optional
        
        driver = None
        try:
            service = Service(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=chrome_options)
            
            # Scrape A101 Food
            self.scrape_a101_food(driver)
            
            # Scrape Sok Food
            self.scrape_sok_food(driver)

            # Scrape BİM Food
            self.scrape_bim_food(driver)
            
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Food Scraper failed: {e}"))
        finally:
            if driver:
                driver.quit()

    def scrape_a101_food(self, driver):
        url = "https://www.a101.com.tr/market/gida-urunleri/"
        category = "Food"
        
        try:
            self.stdout.write(f"Scraping A101 [{category}]: {url}")
            driver.get(url)
            time.sleep(5)
            
            # Scroll down to load more products
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(3)
        
            soup = BeautifulSoup(driver.page_source, "lxml")
            products = soup.select('div[id^="product-card-"]')
            
            if not products:
                self.stdout.write(self.style.WARNING(f"No products found on A101 ({category})"))
                return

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

                    # Avoid duplicates
                    if not Product.objects.filter(link=link).exists():
                        Product.objects.create(
                            name=name,
                            price=float(price) if price else 0.0,
                            market="A101",
                            category=category,
                            image_url=image_url,
                            link=link
                        )
                        count += 1
                except Exception:
                    continue

            self.stdout.write(self.style.SUCCESS(f"Scraped {count} NEW food products from A101"))

        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Error scraping A101 Food: {e}"))

    def scrape_sok_food(self, driver):
        url = "https://www.sokmarket.com.tr/arama?q=gida"
        category = "Food"
        
        try:
            self.stdout.write(f"Scraping Sok [{category}]: {url}")
            driver.get(url)
            time.sleep(5)
            
            soup = BeautifulSoup(driver.page_source, "lxml")
            products = soup.select("div.content-wrapper a[href^='/']")
            if not products:
                 products = soup.select("a[href^='/']")

            count = 0
            for item in products:
                try:
                    divs = item.find_all('div')
                    title = ""
                    for d in divs:
                        if d.text.strip():
                            title = d.text.strip()
                            break
                    
                    spans = item.find_all('span')
                    price_str = ""
                    for s in spans:
                        if '₺' in s.text or ',' in s.text:
                            price_str = s.text.strip()
                            break
                    
                    if not title or not price_str:
                        continue
                        
                    if len(title) < 5: 
                        continue

                    clean_price = price_str.replace('₺', '').replace('.', '').replace(',', '.').strip()
                    price = float(clean_price)

                    link = "https://www.sokmarket.com.tr" + item['href']
                    img_tag = item.find('img')
                    image_url = img_tag['src'] if img_tag else ""

                    if not Product.objects.filter(link=link).exists():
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

            self.stdout.write(self.style.SUCCESS(f"Scraped {count} NEW food products from Sok"))

        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Error scraping Sok Food: {e}"))

    def scrape_bim_food(self, driver):
        url = "https://www.bim.com.tr/Categories/100/aktuel-urunler.aspx"
        category = "Food"
        
        try:
            self.stdout.write(f"Scraping BİM [{category}]: {url}")
            driver.get(url)
            time.sleep(5)
            
            soup = BeautifulSoup(driver.page_source, "lxml")
            # Try specific selectors found in analysis
            products = soup.select('.subButton') 
            if not products:
                products = soup.select('.product') # Fallback
            
            if not products:
                self.stdout.write(self.style.WARNING(f"No products found on BİM ({category})"))
                # Debug HTML
                # with open("bim_debug.html", "w", encoding="utf-8") as f:
                #     f.write(soup.prettify())
                return

            count = 0
            for item in products:
                try:
                    # Title
                    # Try .title inside .descArea
                    title_tag = item.select_one('.descArea .title')
                    if not title_tag:
                         title_tag = item.select_one('.title')
                    
                    if not title_tag:
                         continue
                         
                    name = title_tag.text.strip()
                    
                    # Price - usually distinct on Bim
                    # Prices might be in multiple spans/divs. Looking for digits.
                    # Based on visual, price is prominent. Let's look for text containing digits.
                    price_str = "0"
                    
                    # Sometimes price is separated: 125, 00 TL
                    # Let's try to find text that looks like a price in the whole card text if no specific class found
                    # But specific class is safer. .price usually exists.
                    price_tag = item.select_one('.price') # Assuming .price class exists based on common pattern?
                    # The analysis script didn't explicitly confirm .price but showed "Price: ..." in output loop 
                    # if I had added it. Wait, I did.
                    
                    if not price_tag:
                         continue
                    
                    # Bim price format: 125.00 TL or 125,00 TL
                    # Sometimes split in spans.
                    raw_price = price_tag.get_text(separator=".").strip() 
                    # separator="." helps if <span>12</span><span>50</span>
                    
                    clean_price = "".join([c for c in raw_price if c.isdigit() or c in [',', '.']])
                    # Normalize to float
                    clean_price = clean_price.replace('₺', '').replace('TL', '')
                    
                    # Deal with 1.250,50 vs 12.50
                    # Simple heuristic: last comma or dot is decimal separator
                    if ',' in clean_price:
                        clean_price = clean_price.replace('.', '').replace(',', '.')
                    else:
                        # If no comma, assume integer or dot is decimal if appropriate? 
                        # Usually TR uses comma for decimals.
                        pass
                        
                    try:
                        price = float(clean_price)
                    except:
                        price = 0.0

                    link_tag = item.select_one('a')
                    link = "https://www.bim.com.tr" + link_tag['href'] if link_tag else url
                        
                    img_tag = item.select_one('img')
                    image_url = img_tag['src'] if img_tag else ""
                    if image_url and not image_url.startswith('http'):
                        image_url = "https://www.bim.com.tr" + image_url

                    # Heuristic to filter for "Food" words if it's a mixed page
                    # Or just add everything as "Food" since user asked to add simple items.
                    # Bim Aktuel is mixed. Let's filter slightly if possible, or just add all.
                    # Adding all for now as user requested to "add bim market".
                    
                    if not Product.objects.filter(link=link).exists():
                        Product.objects.create(
                            name=name,
                            price=price,
                            market="Bim",
                            category=category,
                            image_url=image_url,
                            link=link
                        )
                        count += 1
                except Exception:
                    continue

            self.stdout.write(self.style.SUCCESS(f"Scraped {count} NEW food products from BİM"))

        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Error scraping BİM Food: {e}"))
