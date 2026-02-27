# Laptop Data Extraction Tool (Web Scraper)

## What This Project Does

This project automatically collects laptop product information from an e-commerce website and saves it into a clean Excel-ready file.

Instead of manually copying product details one by one, this script:

- Visits every product page
- Extracts laptop name
- Extracts price
- Extracts product description
- Moves through all available pages automatically
- Saves everything into a structured CSV file

The final output can be opened in Excel, Google Sheets, or Numbers.

---

## Why This Is Useful

Businesses often need product data for:

- Price comparison
- Market research
- Competitor analysis
- Inventory tracking
- Data analysis

This tool automates that process and saves hours of manual work.

---

## How It Works (Simple Explanation)

1. The script connects to the website.
2. It scans each laptop listing.
3. It collects the required details.
4. It repeats this for all pages.
5. It stores the data in a spreadsheet file.

No manual copying required.

---

## Output File

The extracted data is saved in:

sample_output.csv

This file contains:
- Product Name  
- Price  
- Description  

It is ready to open in Excel or any spreadsheet software.

---

## Technology Used

- Python  
- Requests (for connecting to websites)  
- BeautifulSoup (for reading website content)  

---

## How to Run the Project

1. Install required libraries:

pip install requests beautifulsoup4

2. Run the script:

python scraper.py

The output file will be created automatically.