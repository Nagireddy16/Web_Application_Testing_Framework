
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class DownloadPage:

    DOWNLOAD_LINKS = (By.CSS_SELECTOR, ".example a")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_download_page(self):
        self.driver.get(
            "https://the-internet.herokuapp.com/download"
        )

    def get_download_links(self):

        return self.wait.until(
            EC.presence_of_all_elements_located(
                self.DOWNLOAD_LINKS
            )
        )

    def click_download_link(self, filename):

        links = self.get_download_links()

        for link in links:

            if link.text == filename:
                link.click()
                return

        raise Exception(
            f"Download file '{filename}' was not found"
        )
