
from pages.hover_page import HoverPage


def test_hover_over_first_user(driver):

    hover_page = HoverPage(driver)

    hover_page.open_hover_page()

    hover_page.hover_over_user(0)

    caption = hover_page.get_user_caption(0)

    assert "user1" in caption


def test_hover_over_second_user(driver):

    hover_page = HoverPage(driver)

    hover_page.open_hover_page()

    hover_page.hover_over_user(1)

    caption = hover_page.get_user_caption(1)

    assert "user2" in caption


def test_hover_over_third_user(driver):

    hover_page = HoverPage(driver)

    hover_page.open_hover_page()

    hover_page.hover_over_user(2)

    caption = hover_page.get_user_caption(2)

    assert "user3" in caption
