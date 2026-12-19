
import time

from pathlib import Path

from pages.download_page import DownloadPage


def test_file_download(driver):

    download_page = DownloadPage(driver)

    download_page.open_download_page()

    filename = download_page.get_download_links()[0].text

    download_directory = Path.cwd() / "downloads"

    download_path = download_directory / filename

    # Remove an existing copy to avoid a false positive
    if download_path.exists():
        download_path.unlink()

    # Start download
    download_page.click_download_link(filename)

    # Wait for download to complete
    timeout = 30
    start_time = time.time()

    while time.time() - start_time < timeout:

        if download_path.exists():

            if not list(download_directory.glob("*.crdownload")):
                break

        time.sleep(1)

    assert download_path.exists(), (
        f"Downloaded file '{filename}' was not found"
    )

    assert download_path.stat().st_size > 0, (
        "Downloaded file is empty"
    )
