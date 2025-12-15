from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class HomePage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    def open(self, base_url):
        self.driver.get(base_url)
