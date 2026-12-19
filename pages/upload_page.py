
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class UploadPage:

    FILE_INPUT = (By.ID, "file-upload")
    UPLOAD_BUTTON = (By.ID, "file-submit")
    UPLOADED_FILE = (By.ID, "uploaded-files")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_upload_page(self):
        self.driver.get(
            "https://the-internet.herokuapp.com/upload"
        )

    def upload_file(self, file_path):

        file_input = self.wait.until(
            EC.presence_of_element_located(self.FILE_INPUT)
        )

        file_input.send_keys(file_path)

        self.wait.until(
            EC.element_to_be_clickable(self.UPLOAD_BUTTON)
        ).click()

    def get_uploaded_file_name(self):

        return self.wait.until(
            EC.visibility_of_element_located(self.UPLOADED_FILE)
        ).text
