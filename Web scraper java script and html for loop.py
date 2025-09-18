from bs4 import BeautifulSoup
import requests
from selenium import webdriver
import time

def scrape_with_requests(url, tag, class_name="", attr_name=""):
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
    except Exception:
        return []


def scrape_with_selenium(url, tag, class_name="", attr_name=""):
    driver = webdriver.Chrome()
    driver.get(url)
    time.sleep(3)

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


while True:
    url = input("Enter the website URL to scrape (or type 'exit' to quit): ")
    if url.lower() == "exit":
        break

    tag = input("Enter the Object you want to scrape (e.g., 'p', 'a', 'img', 'h1'): ")
    class_name = input("Enter the class name (press Enter to skip): ")
    attr_name = input("Enter an attribute (e.g., 'href', 'src', press Enter to get text): ")

    data = scrape_with_requests(url, tag, class_name, attr_name)

    if not data:
        data = scrape_with_selenium(url, tag, class_name, attr_name)

    print("Results:")
    for i, item in enumerate(data, start=1):
        print(f"{i}. {item}")
