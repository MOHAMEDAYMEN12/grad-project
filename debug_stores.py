from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def debug_stores():
    chrome_options = webdriver.ChromeOptions()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    
    driver = None
    try:
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        # Amazon
        try:
            url = "https://www.amazon.com.tr/s?k=cep+telefonu"
            print(f"Fetching Amazon: {url}")
            driver.get(url)
            time.sleep(5)
            with open("amazon_debug.html", "w", encoding="utf-8") as f:
                f.write(driver.page_source)
            print("Saved amazon_debug.html")
        except Exception as e:
            print(f"Amazon failed: {e}")

        # Şok
        try:
            url = "https://www.sokmarket.com.tr"
            print(f"Fetching Sok: {url}")
            driver.get(url)
            time.sleep(5)
            with open("sok_debug.html", "w", encoding="utf-8") as f:
                f.write(driver.page_source)
            print("Saved sok_debug.html")
        except Exception as e:
            print(f"Şok failed: {e}")
            
    except Exception as e:
        print(f"Driver failed: {e}")
    finally:
        if driver:
            driver.quit()

if __name__ == "__main__":
    debug_stores()
