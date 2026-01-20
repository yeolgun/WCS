import requests
from bs4 import BeautifulSoup
import json
import time

# Base URL
base_url = "your enter base url here"

# All companies will be stored here
company_data = []

# Last offset = 684 → 684 / 36 = 19 page
for page in range(0, 20):
    offset = page * 36

    if offset == 0:
        url = base_url
    else:
        url = f"{base_url}?per_page={offset}"

    print(f"Scraping: {url}")

    response = requests.get(url)
    if response.status_code != 200:
        print(f"Page could not be retrieved. Status code: {response.status_code}")
        continue

    soup = BeautifulSoup(response.text, "html.parser")

    # Find all company blocks
    blocks = soup.find_all("div", class_="service-block_six")
    if not blocks:
        print("No companies found, stopping.")
        break

    for block in blocks:
        # Company name
        name_tag = block.find("div", class_="service-block_six-text")
        if not name_tag:
            continue
        company_name = name_tag.get_text(strip=True)

        # Company website (parent <a> tag)
        link_tag = block.find("a", href=True)
        company_website = link_tag["href"] if link_tag else ""

        company_data.append({
            "company_name": company_name,
            "website": company_website
        })

        print(f"✔ {company_name}")

    time.sleep(0.5)  # polite delay

# Save to JSON
with open("ytu_companies.json", "w", encoding="utf-8") as f:
    json.dump(company_data, f, ensure_ascii=False, indent=4)

print(f"\n Successfully scraped {len(company_data)} companies.")
