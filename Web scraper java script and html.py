from bs4 import BeautifulSoup
import requests
from selenium import webdriver
import time

def scrape_with_requests(url, tag, class_name="", attr_name=""):
    """Try scraping with requests (fast)"""
    try:
        page = requests.get(url, timeout=10)
        soup = BeautifulSoup(page.text, "html.parser")

        if class_name:
            elements = soup.find_all(tag, class_=class_name)
        else:
            elements = soup.find_all(tag)

        results = []
        for elem in elements:
            if attr_name:
                results.append(elem.get(attr_name))
            else:
                results.append(elem.text.strip())

        return results
    except Exception as e:
        print("Requests failed:", e)
        return []


def scrape_with_selenium(url, tag, class_name="", attr_name=""):
    """Fallback scraper using Selenium (handles JavaScript)"""
    print("🔄 Switching to Selenium (JavaScript rendering)...")
    driver = webdriver.Chrome()  # needs Chrome + ChromeDriver installed
    driver.get(url)
    time.sleep(3)  # wait for JS to load

    soup = BeautifulSoup(driver.page_source, "html.parser")
    driver.quit()

    if class_name:
        elements = soup.find_all(tag, class_=class_name)
    else:
        elements = soup.find_all(tag)

    results = []
    for elem in elements:
        if attr_name:
            results.append(elem.get(attr_name))
        else:
            results.append(elem.text.strip())

    return results


# --- Main Program ---
url = input("Enter the website URL to scrape: ")
tag = input("Enter the Object you want to scrape(e.g., 'p', 'a', 'img', 'h1'): ")
class_name = input("Enter the class name (press Enter to skip): ")
attr_name = input("Enter an attribute (e.g., 'href', 'src', press Enter to get text): ")

# Try requests first
data = scrape_with_requests(url, tag, class_name, attr_name)

# If no results, use Selenium fallback
if not data:
    data = scrape_with_selenium(url, tag, class_name, attr_name)

# Show results
print("Results:")
for item in data:
    print(item)
