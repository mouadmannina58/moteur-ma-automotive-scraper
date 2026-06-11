import time
import pandas as pd
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def scrape_moteur_ma(pages_to_scrape=5):

    options = uc.ChromeOptions()
    options.binary_location = r"C:\Users\manni\Downloads\chrome-win64\chrome-win64\chrome.exe"
    options.add_argument("--no-sandbox")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--lang=fr-FR")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--disable-dev-shm-usage")

    driver = uc.Chrome(
        options=options,
        driver_executable_path=r"C:\Users\manni\OneDrive\Desktop\w.scaping\chromedriver.exe",
        version_main=149,
        headless=False
    )

    car_data = []

    base_url = (
        "https://www.moteur.ma/fr/voiture/achat-voiture-occasion/recherche/"
        "?marque=&modele=&carburant=&prix_min=&prix_max=&boite=&ville=&page="
    )

    print(f"Starting extraction for {pages_to_scrape} pages...")

    for page in range(1, pages_to_scrape + 1):
        url = f"{base_url}{page}"
        print(f"\nScraping page {page}: {url}")
        driver.get(url)

        time.sleep(4)

        for _ in range(3):
            driver.execute_script("window.scrollBy(0, 400);")
            time.sleep(1)

        try:
            WebDriverWait(driver, 20).until(
                EC.presence_of_element_located((By.CLASS_NAME, "ads-index-card"))
            )
        except Exception:
            print(f"  No listings found on page {page}. Skipping.")
            divs = driver.find_elements(By.XPATH, "//*[@class]")
            classes = set()
            for d in divs[:50]:
                cls = d.get_attribute("class")
                if cls and "ad" in cls.lower():
                    classes.add(cls)
            for c in sorted(classes):
                print(f"    {c}")
            continue

        listings = driver.find_elements(By.CLASS_NAME, "ads-index-card")
        print(f"  ✅ Found {len(listings)} listings on page {page}")

        for item in listings:
            try:
                try:
                    title = item.find_element(By.CLASS_NAME, "ads-index-title").text.strip()
                except:
                    title = "N/A"
                try:
                    price = item.find_element(By.CLASS_NAME, "ad-price-grid").text.strip()
                except:
                    price = "N/A"
                try:
                    link = item.find_element(By.TAG_NAME, "a").get_attribute("href")
                except:
                    link = "N/A"

                year = transmission = fuel_type = mileage = "N/A"
                try:
                    spans = item.find_elements(By.CSS_SELECTOR, ".ad-meta .text-muted")
                    if len(spans) > 0: year         = spans[0].text.strip()
                    if len(spans) > 1: transmission = spans[1].text.strip()
                    if len(spans) > 2: fuel_type    = spans[2].text.strip()
                    if len(spans) > 3: mileage      = spans[3].text.strip()
                except:
                    pass

                car_data.append({
                    "Title":        title,
                    "Price (MAD)":  price,
                    "Year":         year,
                    "Transmission": transmission,
                    "Fuel Type":    fuel_type,
                    "Mileage":      mileage,
                    "Listing URL":  link
                })
            except Exception:
                continue

        time.sleep(3)

    driver.quit()

    if car_data:
        df = pd.DataFrame(car_data)
        output_filename = "Moteur_MA_Extraction.xlsx"
        df.to_excel(output_filename, index=False)
        print(f"\n✅ Done! {len(car_data)} vehicles saved to '{output_filename}'")
    else:
        print("\n❌ No data extracted.")

if __name__ == "__main__":
    scrape_moteur_ma(pages_to_scrape=5)