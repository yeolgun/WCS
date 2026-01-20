# Company Scrapers

This project contains web scrapers for collecting company data from ITU, YTU companies.

## Project Structure

- `Scrapers/itu/`: Contains scrapers and data for ITU companies
  - `itu_company_scraper_faster.py`: Fast scraper for ITU companies
  - `itu_company_scraper_selenium.py`: Selenium-based scraper for ITU companies
  - JSON files with company data

- `Scrapers/ytu/`: Contains scrapers and data for YTU companies
  - `ytu_company_scraper.py`: Scraper for YTU companies
  - JSON and text files with company data

- `Scrapers/mail_catcher/`: Contains scripts for finding emails from company websites
  - `website_mail_catcher.py`: Script to find emails from company websites

- `jsons/`: Directory containing JSON files with scraped company data
- `.gitignore`: Git ignore file
- `requirements.txt`: Python dependencies

## Requirements

Install the required Python packages:

```bash
pip install -r requirements.txt
```

## Usage

Run the individual Python scripts as needed. For example:

```bash
python Scrapers/ytu/ytu_company_scraper.py
python itu_company_scraper_faster.py
python itu_company_scraper_selenium.py
python Scrapers/mail_catcher/website_mail_catcher.py
```

Make sure to check each script for specific instructions or dependencies.

## Notes

- Some scrapers use Selenium for browser automation, ensure you have the appropriate web driver installed.
- Respect website terms of service and robots.txt when scraping.
- This project is for educational/research purposes.