
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class DynamicLoadingPage:

    START_BUTTON = (By.CSS_SELECTOR, "#start button")
    LOADING_TEXT = (By.ID, "loading")
    FINISHED_TEXT = (By.ID, "finish")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open_dynamic_loading_page(self):
        self.driver.get(
            "https://the-internet.herokuapp.com/dynamic_loading/1"
        )

    def click_start(self):
        self.wait.until(
            EC.element_to_be_clickable(self.START_BUTTON)
        ).click()

    def wait_for_result(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.FINISHED_TEXT)
        ).text
