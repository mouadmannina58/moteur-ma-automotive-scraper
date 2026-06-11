# Automated Automotive Data Extractor (Moteur.ma)

A robust, production-ready web scraper built with Python, Selenium, and Undetected Chromedriver to extract real-time used vehicle market data from Moteur.ma. 

This tool circumvents automated bot-detection systems, extracts multi-page listings, cleans raw metadata fields, and outputs a highly structured, portfolio-ready Excel dashboard.

## Features
- **Bot-Detection Evaded:** Leverages `undetected-chromedriver` and specialized browser arguments to successfully pass anti-scraping firewalls.
- **Dynamic Content Handling:** Simulates real human scrolling behavior to guarantee all lazy-loaded elements are fully rendered before extraction.
- **Fail-Safe Processing:** Wrapped in comprehensive try-except blocks to ensure individual element missing anomalies (e.g., missing price fields or unlisted mileages) do not break the continuous extraction flow.
- **Automated Formatting:** Exports clean data arrays straight into an Excel sheet structured for immediate analysis.

## Tech Stack
- **Language:** Python 3.x
- **Automation & Scraping:** Selenium WebDriver, Undetected Chromedriver
- **Data Structuring:** Pandas
- **Output Engine:** OpenPyXL (Excel integration)

##  Extracted Fields
The script automatically compiles the following structured data coordinates:
- **Title** (Brand, Model, Trim variants)
- **Price** (Formatted in local currency - MAD)
- **Year** (Model manufacturing year)
- **Transmission** (Manual / Automatic)
- **Fuel Type** (Diesel / Gasoline)
- **Mileage** (Distance traveled)
- **Listing URL** (Direct source hyperlink routing)
