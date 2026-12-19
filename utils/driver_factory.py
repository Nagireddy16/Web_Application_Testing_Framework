
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from pathlib import Path


def get_driver(browser="chrome"):

    download_directory = str(Path.cwd() / "downloads")

    if browser.lower() == "chrome":

        options = ChromeOptions()
        options.add_argument("--start-maximized")

        preferences = {
            "download.default_directory": download_directory,
            "download.prompt_for_download": False,
            "download.directory_upgrade": True
        }

        options.add_experimental_option("prefs", preferences)

        driver = webdriver.Chrome(options=options)

    elif browser.lower() == "edge":

        options = EdgeOptions()
        options.add_argument("--start-maximized")

        preferences = {
            "download.default_directory": download_directory,
            "download.prompt_for_download": False,
            "download.directory_upgrade": True
        }

        options.add_experimental_option("prefs", preferences)

        driver = webdriver.Edge(options=options)

    else:
        raise ValueError(
            f"Unsupported browser: {browser}"
        )

    driver.implicitly_wait(5)

    return driver
