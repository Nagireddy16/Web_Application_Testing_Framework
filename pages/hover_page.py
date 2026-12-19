
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HoverPage:

    USER_IMAGES = (By.CSS_SELECTOR, ".figure")
    CAPTIONS = (By.CSS_SELECTOR, ".figcaption")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_hover_page(self):
        self.driver.get(
            "https://the-internet.herokuapp.com/hovers"
        )

    def hover_over_user(self, index):

        users = self.wait.until(
            EC.presence_of_all_elements_located(self.USER_IMAGES)
        )

        actions = ActionChains(self.driver)

        actions.move_to_element(users[index]).perform()

    def get_user_caption(self, index):

        captions = self.driver.find_elements(*self.CAPTIONS)

        caption = captions[index]

        self.wait.until(
            lambda driver: caption.is_displayed()
        )

        return caption.text
