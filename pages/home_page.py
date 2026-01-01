from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):
    PRODUCTS_TITLE = (By.CLASS_NAME, "title")

    def is_home_page_displayed(self):
        return self.find(self.PRODUCTS_TITLE).is_displayed()
