
from pages.dynamic_loading_page import DynamicLoadingPage


def test_dynamic_loading(driver):

    dynamic_page = DynamicLoadingPage(driver)

    dynamic_page.open_dynamic_loading_page()

    dynamic_page.click_start()

    result = dynamic_page.wait_for_result()

    assert result == "Hello World!"
