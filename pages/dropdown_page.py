
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class DropdownPage:

    DROPDOWN = (By.ID, "dropdown")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_dropdown_page(self):
        self.driver.get(
            "https://the-internet.herokuapp.com/dropdown"
        )

    def select_option_by_visible_text(self, option_text):

        dropdown_element = self.wait.until(
            EC.visibility_of_element_located(self.DROPDOWN)
        )

        dropdown = Select(dropdown_element)

        dropdown.select_by_visible_text(option_text)

    def get_selected_option(self):

        dropdown_element = self.wait.until(
            EC.visibility_of_element_located(self.DROPDOWN)
        )

        dropdown = Select(dropdown_element)

        return dropdown.first_selected_option.text
