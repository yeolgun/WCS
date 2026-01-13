import requests
from bs4 import BeautifulSoup
import re
import json

# Load the JSON file
with open("company_websites_non_email.json", "r", encoding="utf-8") as json_file:
    company_data = json.load(json_file)

# Function to collect email addresses
def get_emails_from_website(url):
    try:
        # Send request to the website
        response = requests.get(url)
        if response.status_code != 200:
            print(f"Website {url} could not be retrieved.")
            return []

        # Parse the page content with BeautifulSoup
        soup = BeautifulSoup(response.text, "html.parser")

        # Find all links containing mailto in the page source code
        email_links = soup.find_all("a", href=re.compile(r"mailto:"))

        # Extract email addresses from mailto links
        emails = [link.get("href").replace("mailto:", "") for link in email_links]

        # Additionally, search for email addresses like ik@, hr@, info@ in the page content using regex
        email_pattern = re.compile(r'[\w\.-]+@(ik|satis|bilgi|insan|kariyer|career|hr|info|sales|contact)[\w\.-]+')  # Email addresses that also include the keywords we specified in the regex
        additional_emails = re.findall(email_pattern, response.text)

        # Add the newly found email addresses
        emails.extend(additional_emails)
        
        # If there are found email addresses, return them
        return list(set(emails))  # Convert to set to prevent duplicates and convert back to list

    except Exception as e:
        print(f"Error occurred: {e}")
        return []

# Add email addresses using website information
for company in company_data:
    website = company.get("website")
    if website:
        emails = get_emails_from_website(website)
        company["emails"] = emails
        print(f"{company['name']} email addresses: {emails}")

# Write the updated data to the JSON file
with open("company_websites_with_email.json", "w", encoding="utf-8") as json_file:
    json.dump(company_data, json_file, ensure_ascii=False, indent=4)

print(f"\nTotal {len(company_data)} companies updated with email addresses.")
