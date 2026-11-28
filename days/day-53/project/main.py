from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from dotenv import load_dotenv
from bs4 import BeautifulSoup
from time import sleep
import requests
import re
import os

load_dotenv()

URL = os.environ["ZILLOW_CLONE_URL"]
FORM_LINK = os.environ["FORM_LINK"]

headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9"
}
response = requests.get(url=URL, headers=headers)

soup = BeautifulSoup(response.text, 'html.parser')

listings = soup.find_all("li", class_=re.compile(r"^ListItem"))
listings_links = [listing.find("a").get("href") for listing in listings] # type: ignore

listings_prices_raw = [listing.find("span").text for listing in listings] # type: ignore
listings_prices = [price.split("+")[0].removesuffix("/mo") for price in listings_prices_raw]

listings_address = [address.find("address").text.strip() for address in listings] # type: ignore

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)

wait = WebDriverWait(driver, 5)

for i in range(len(listings)):
    driver.get(url=FORM_LINK)
    sleep(2)
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "form")))

    address = driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input')
    address.send_keys(listings_address[i])

    price = driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input')
    price.send_keys(listings_prices[i])

    link = driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input')
    link.send_keys(str(listings_links[i]))

    submit = driver.find_element(By.XPATH, "//div[@role='button']")
    submit.click()
    wait.until(EC.presence_of_element_located((By.XPATH, "//div[contains(text(), 'Your response has been recorded.')]")))
