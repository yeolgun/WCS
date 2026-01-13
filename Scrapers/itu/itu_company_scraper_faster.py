import requests
import json
from time import sleep


# FASTER website name + /tr/getCompanyInformations?rowID=
BASE_URL = "your enter the itu base URL"

results = []
MAX_ID = 2000          # safe upper limit
FAIL_LIMIT = 50        # step to stop on continuous null responses
fail_count = 0

print("starting...")

for row_id in range(1, MAX_ID + 1):
    url = BASE_URL + str(row_id)
    try:
        r = requests.get(url, timeout=10)

        # if response is not valid JSON or doesn't contain company data
        if r.status_code != 200 or "company" not in r.text:
            fail_count += 1
            if fail_count >= FAIL_LIMIT:
                print("a lot of empty responses, stopping.")
                break
            continue
        
        fail_count = 0

        data = r.json()

        company = data.get("company", {})
        sector = company.get("sector", {})
        about = data.get("about", {})
        building = data.get("building", {})

        item = {
            "name": company.get("title", ""),
            "website": company.get("website", ""),
            "sector": sector.get("title_tr", ""),
            "about": about.get("content_tr", ""),
            "building": building.get("title", "")
        }

        results.append(item)
        print("✓ Saved:", item["title"])

        sleep(0.05)

    except Exception as e:
        continue

# save to JSON file
with open("itucompanies_api.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=4)

print("finished, total companies:", len(results))
