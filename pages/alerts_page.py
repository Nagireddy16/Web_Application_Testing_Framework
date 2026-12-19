
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class AlertsPage:

    JS_ALERT_BUTTON = (By.XPATH, "//button[text()='Click for JS Alert']")
    JS_CONFIRM_BUTTON = (By.XPATH, "//button[text()='Click for JS Confirm']")
    JS_PROMPT_BUTTON = (By.XPATH, "//button[text()='Click for JS Prompt']")
    RESULT = (By.ID, "result")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_alerts_page(self):
        self.driver.get(
            "https://the-internet.herokuapp.com/javascript_alerts"
        )

    def click_js_alert(self):
        self.wait.until(
            EC.element_to_be_clickable(self.JS_ALERT_BUTTON)
        ).click()

    def click_js_confirm(self):
        self.wait.until(
            EC.element_to_be_clickable(self.JS_CONFIRM_BUTTON)
        ).click()

    def click_js_prompt(self):
        self.wait.until(
            EC.element_to_be_clickable(self.JS_PROMPT_BUTTON)
        ).click()

    def accept_alert(self):
        self.driver.switch_to.alert.accept()

    def dismiss_alert(self):
        self.driver.switch_to.alert.dismiss()

    def enter_prompt_text(self, text):
        alert = self.driver.switch_to.alert
        alert.send_keys(text)
        alert.accept()

    def get_result(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.RESULT)
        ).text
