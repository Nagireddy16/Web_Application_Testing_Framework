
from pathlib import Path

from pages.upload_page import UploadPage


def test_file_upload(driver):

    upload_page = UploadPage(driver)

    upload_page.open_upload_page()

    # Get the absolute path of sample file
    file_path = (
        Path(__file__).resolve().parent.parent
        / "test_data"
        / "sample_upload.txt"
    )

    # Upload file
    upload_page.upload_file(str(file_path))

    # Validate uploaded file name
    assert (
        upload_page.get_uploaded_file_name()
        == "sample_upload.txt"
    )
