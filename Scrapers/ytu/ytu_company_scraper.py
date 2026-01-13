import requests
from bs4 import BeautifulSoup
import time
import json
from urllib.parse import urljoin  # to correctly combine URLs

# Enter the base url
base_url = "your enter the ytu base URL"

# all company data will be stored here
company_data = []

# number of pages to scrape
# each page shows 9 companies, we will try up to 333 pages
for page in range(0, 333):
    offset = page * 9
    if offset == 0:
        url = f"{base_url}/firmalarimiz"
    else:
        url = f"{base_url}/firmalarimiz?per_page={offset}"

    response = requests.get(url)
    if response.status_code != 200:
        print(f"could not retrieve page {page + 1}, status code: {response.status_code}")
        continue

    soup = BeautifulSoup(response.text, "html.parser")

    # find all company blocks
    blocks = soup.find_all("div", class_="service-block_six")
    if not blocks:
        print(f"the page empty, stopping at page {page + 1}.")
        break

    for block in blocks:
        # get company name
        name = block.find("div", class_="service-block_six-text").get_text(strip=True)

        # get detail page link
        link_tag = block.find("a", class_="service-block_six-more theme-btn")
        if not link_tag:
            continue

        # full detail URL
        detail_url = urljoin(base_url, link_tag.get("href"))

        # pull detail page
        try:
            detail_res = requests.get(detail_url)
        except Exception as e:
            print(f"{name} detay sayfası alınırken hata: {e}")
            continue

        if detail_res.status_code != 200:
            print(f"{name} detay sayfası alınamadı. Kod: {detail_res.status_code}")
            continue

        detail_soup = BeautifulSoup(detail_res.text, "html.parser")

        # find info table
        info_table = detail_soup.find("table", class_="table table-striped mt-2")
        rows = info_table.find_all("tr") if info_table else []

        # exclude all td's from each row
        def get_table_value(index):
            try:
                return rows[index].find_all("td")[1].get_text(strip=True)
            except (IndexError, AttributeError):
                return ""

        # company information
        company_info = {
            "name": name,
            "title": get_table_value(0),     # Company Name
            "phone": get_table_value(1),     # Phone Number
            "website": get_table_value(-1),  # Website Information
        }

        company_data.append(company_info)
        print(f"{name} received information successfully.")
        time.sleep(0.5)  # server friendly delay

# write data to JSON file
with open("ytu_companies.json", "w", encoding="utf-8") as json_file:
    json.dump(company_data, json_file, ensure_ascii=False, indent=4)

print(f"\nsuccessfully scraped {len(company_data)} companies.")
