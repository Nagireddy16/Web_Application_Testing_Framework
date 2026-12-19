from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class NavigationPage:

    LOGIN_LINK = (By.LINK_TEXT, "Form Authentication")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_home_page(self):
        self.driver.get("https://the-internet.herokuapp.com/")

    def click_login_link(self):
        self.wait.until(
            EC.element_to_be_clickable(self.LOGIN_LINK)
        ).click()

    def go_back(self):
        self.driver.back()

    def go_forward(self):
        self.driver.forward()

    def refresh_page(self):
        self.driver.refresh()