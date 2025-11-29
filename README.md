⭐ Amazon Price Scraper (Python)

This is a simple Amazon product scraper built using Python, BeautifulSoup, and Requests.
It reads product URLs from a url.txt file, scrapes product details, and saves them into out.csv.

⚠ Important Note

Amazon is strict about blocking bots.
If normal scraping does not work, you may need to use browser-based scraping (e.g., Selenium).

📂 Project Files
File	Description
price_scraping.py	Main scraping script
url.txt	Contains Amazon product URLs (one per line)
out.csv	Output CSV file with scraped details
README.md	Project documentation
🔧 Requirements

Install dependencies:

pip install requests
pip install beautifulsoup4
pip install lxml


For rendering JavaScript (optional):

pip install selenium

▶ How to Run

Add Amazon product links inside url.txt like:

https://www.amazon.com/dp/B09G3HRMVB
https://www.amazon.com/dp/B0BG6ZLZHP


Run the script:

python price_scraping.py


The scraped output will appear in out.csv.

📌 Extracted Information

The script extracts:

Product Title

Price

Rating

Total Reviews

Availability

🤝 Contribution

Feel free to improve this scraper, add better Amazon handling, or convert it into an API.

📝 License

This project is open-source and free to use for educational purposes.