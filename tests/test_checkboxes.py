
from pages.checkbox_page import CheckboxPage


def test_select_checkbox(driver):

    checkbox_page = CheckboxPage(driver)

    checkbox_page.open_checkbox_page()

    checkbox_page.select_checkbox(0)

    assert checkbox_page.is_checkbox_selected(0)


def test_deselect_checkbox(driver):

    checkbox_page = CheckboxPage(driver)

    checkbox_page.open_checkbox_page()

    checkbox_page.select_checkbox(0)

    checkbox_page.deselect_checkbox(0)

    assert not checkbox_page.is_checkbox_selected(0)


def test_second_checkbox_already_selected(driver):

    checkbox_page = CheckboxPage(driver)

    checkbox_page.open_checkbox_page()

    assert checkbox_page.is_checkbox_selected(1)
