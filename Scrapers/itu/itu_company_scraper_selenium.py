import json
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import NoSuchElementException, TimeoutException

# SELENIUM website name + /tr/teknoloji-firmalari/teknokentli-firmalar?page={}
BASE_URL = "your enter the itu base URL"

from selenium.webdriver.chrome.service import Service

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
wait = WebDriverWait(driver, 10)

data = []

def safe_get_text(by, selector, parent):
    try:
        return parent.find_element(by, selector).text.strip()
    except:
        return None

for page in range(1, 34):  # 1 → 33
    driver.get(BASE_URL.format(page))
    time.sleep(2)

    cards = driver.find_elements(By.CLASS_NAME, "card")
    print(f"{page}. page - {len(cards)} found cards.")

    for index, card in enumerate(cards, start=1):
        try:
            driver.execute_script("arguments[0].click();", card)

            modal = wait.until(
                EC.visibility_of_element_located((By.ID, "exampleModalCenter"))
            )

            content = modal.find_element(By.CLASS_NAME, "modal-content")

            # ---- SAFE READ ----
            firma_adi = safe_get_text(By.TAG_NAME, "p", content)
            website = None
            try:
                website = content.find_element(By.TAG_NAME, "ul").text.strip()
            except:
                website = None

            sektor = safe_get_text(By.CSS_SELECTOR, "div[style*='#213e7b']", content)

            # generally description is the last p
            try:
                paragraphs = content.find_elements(By.TAG_NAME, "p")
                aciklama = paragraphs[-1].text.strip() if paragraphs else None
            except:
                aciklama = None

            data.append({
                "firma_adi": firma_adi,
                "website": website,
                "sektor": sektor,
                "aciklama": aciklama
            })

            # modal close
            try:
                close_btn = modal.find_element(By.CSS_SELECTOR, "[data-dismiss='modal']")
                driver.execute_script("arguments[0].click();", close_btn)
            except:
                pass

            time.sleep(0.5)

        except Exception as e:
            print(f"HATA → Sayfa {page}, Kart {index}: {e}")
            continue

driver.quit()

with open("itu_companies.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=4)

print("finished, total companies:", len(data))
