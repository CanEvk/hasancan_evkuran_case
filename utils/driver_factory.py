from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def get_driver():
    options = Options()
    options.add_argument("--headed")
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    return driver
