
from pages.alerts_page import AlertsPage


def test_javascript_alert(driver):

    alerts_page = AlertsPage(driver)

    alerts_page.open_alerts_page()

    alerts_page.click_js_alert()

    alerts_page.accept_alert()

    assert alerts_page.get_result() == "You successfully clicked an alert"


def test_javascript_confirm_accept(driver):

    alerts_page = AlertsPage(driver)

    alerts_page.open_alerts_page()

    alerts_page.click_js_confirm()

    alerts_page.accept_alert()

    assert alerts_page.get_result() == "You clicked: Ok"


def test_javascript_confirm_dismiss(driver):

    alerts_page = AlertsPage(driver)

    alerts_page.open_alerts_page()

    alerts_page.click_js_confirm()

    alerts_page.dismiss_alert()

    assert alerts_page.get_result() == "You clicked: Cancel"


def test_javascript_prompt(driver):

    alerts_page = AlertsPage(driver)

    alerts_page.open_alerts_page()

    alerts_page.click_js_prompt()

    alerts_page.enter_prompt_text("Selenium Automation")

    assert alerts_page.get_result() == "You entered: Selenium Automation"
