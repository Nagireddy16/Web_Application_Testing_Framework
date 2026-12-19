
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckboxPage:

    CHECKBOXES = (By.CSS_SELECTOR, "input[type='checkbox']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_checkbox_page(self):
        self.driver.get(
            "https://the-internet.herokuapp.com/checkboxes"
        )

    def get_checkboxes(self):
        return self.wait.until(
            EC.presence_of_all_elements_located(self.CHECKBOXES)
        )

    def select_checkbox(self, index):

        checkboxes = self.get_checkboxes()

        if not checkboxes[index].is_selected():
            checkboxes[index].click()

    def deselect_checkbox(self, index):

        checkboxes = self.get_checkboxes()

        if checkboxes[index].is_selected():
            checkboxes[index].click()

    def is_checkbox_selected(self, index):

        checkboxes = self.get_checkboxes()

        return checkboxes[index].is_selected()
