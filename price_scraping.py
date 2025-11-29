# importing libraries
from requests_html import HTMLSession
import csv
import os

# Output CSV file
OUTPUT_FILE = "out.csv"

# CSV header columns
CSV_HEADER = ["Title", "Price", "Rating", "Total Reviews", "Availability"]

# Create session (like a browser)
session = HTMLSession()


def write_csv_header():
    """Write the CSV header only if file doesn't exist."""
    if not os.path.exists(OUTPUT_FILE):
        with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(CSV_HEADER)


def main(URL):
    print(f"\n🔍 Scraping: {URL.strip()}")

    try:
        # Load Amazon page
        r = session.get(URL)

        # Render JavaScript (Amazon loads some parts dynamically)
        r.html.render(timeout=20)
    except Exception as e:
        print("❌ Could not load page:", e)
        return

    # Extract product title
    title_el = r.html.find("#productTitle", first=True)
    title = title_el.text.strip().replace(",", "") if title_el else "NA"
    print("Product Title =", title)

    # Extract price (Amazon uses different IDs)
    price = "NA"
    price_ids = ["#priceblock_ourprice", "#priceblock_dealprice", ".a-price .a-offscreen"]
    for pid in price_ids:
        price_el = r.html.find(pid, first=True)
        if price_el:
            price = price_el.text.strip().replace(",", "")
            break

    print("Product Price =", price)

    # Extract rating
    rating_el = r.html.find("span.a-icon-alt", first=True)
    rating = rating_el.text.strip().replace(",", "") if rating_el else "NA"
    print("Overall Rating =", rating)

    # Extract review count
    review_el = r.html.find("#acrCustomerReviewText", first=True)
    reviews = review_el.text.strip().replace(",", "") if review_el else "NA"
    print("Total Reviews =", reviews)

    # Extract availability
    avail_el = r.html.find("#availability span", first=True)
    availability = avail_el.text.strip().replace(",", "") if avail_el else "NA"
    print("Availability =", availability)

    # Save to CSV
    with open(OUTPUT_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([title, price, rating, reviews, availability])


if __name__ == '__main__':
    write_csv_header()

    # Check if url.txt exists
    if not os.path.exists("url.txt"):
        print("❌ ERROR: url.txt not found!")
        exit()

    # Read each URL from url.txt
    with open("url.txt", "r") as file:
        for link in file.readlines():
            main(link)
