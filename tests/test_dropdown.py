
from pages.dropdown_page import DropdownPage


def test_select_option_1(driver):

    dropdown_page = DropdownPage(driver)

    dropdown_page.open_dropdown_page()

    dropdown_page.select_option_by_visible_text("Option 1")

    assert dropdown_page.get_selected_option() == "Option 1"


def test_select_option_2(driver):

    dropdown_page = DropdownPage(driver)

    dropdown_page.open_dropdown_page()

    dropdown_page.select_option_by_visible_text("Option 2")

    assert dropdown_page.get_selected_option() == "Option 2"
