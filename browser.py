
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

from config import CHROMEDRIVER_PATH


def start_browser():

    options = Options()

    options.add_argument("--start-maximized")

    service = Service(CHROMEDRIVER_PATH)

    driver = webdriver.Chrome(
        service=service,
        options=options
    )

    return driver


def open_website(driver):

    driver.get("https://mail.tm/")
