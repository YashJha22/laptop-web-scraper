import requests
from bs4 import BeautifulSoup
import csv
import time

BASE_URL = "https://webscraper.io"
CATEGORY_URL = "https://webscraper.io/test-sites/e-commerce/static/computers/laptops"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


def get_total_pages():
    response = requests.get(CATEGORY_URL, headers=HEADERS)
    soup = BeautifulSoup(response.text, "html.parser")

    pagination = soup.find("ul", class_="pagination")

    if not pagination:
        return 1

    page_links = pagination.find_all("a")
    page_numbers = []

    for link in page_links:
        if link.text.isdigit():
            page_numbers.append(int(link.text))

    return max(page_numbers) if page_numbers else 1


def scrape_page(page_number):
    url = f"{CATEGORY_URL}?page={page_number}"
    print(f"Scraping page {page_number}...")

    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
    except requests.exceptions.RequestException as e:
        print(f"Error on page {page_number}: {e}")
        return []

    if response.status_code != 200:
        print(f"Failed page {page_number} | Status: {response.status_code}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    products = soup.find_all("div", class_="card thumbnail")

    page_data = []

    for product in products:
        title_tag = product.find("a", class_="title")
        price_tag = product.find("h4", class_="price")
        desc_tag = product.find("p", class_="description")
        rating_tag = product.find("p", attrs={"data-rating": True})

        if title_tag and price_tag:
            name = title_tag.text.strip()
            price = float(price_tag.text.strip().replace("$", ""))

            relative_url = title_tag.get("href")
            full_url = BASE_URL + relative_url if relative_url else "N/A"

            description = desc_tag.text.strip() if desc_tag else "N/A"
            rating = int(rating_tag["data-rating"]) if rating_tag else 0

            page_data.append({
                "name": name,
                "price": price,
                "url": full_url,
                "rating": rating,
                "description": description
            })

    return page_data


def export_csv(data):
    with open("products.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["name", "price", "url", "rating", "description"]
        )
        writer.writeheader()
        writer.writerows(data)


def main():
    total_pages = get_total_pages()
    print("Total pages detected:", total_pages)

    all_products = []

    for page in range(1, total_pages + 1):
        page_data = scrape_page(page)
        all_products.extend(page_data)
        time.sleep(1)

    print("Total products scraped:", len(all_products))

    # Deduplicate by URL
    unique_products = {p["url"]: p for p in all_products}.values()
    print("Unique products:", len(unique_products))

    export_csv(unique_products)
    print("Data exported successfully.")


if __name__ == "__main__":
    main()