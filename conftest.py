import sys
import os
import pytest
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager



sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), ".")))

@pytest.fixture(scope="class")
def setup(request):

    service = Service(ChromeDriverManager().install())

    download_dir = os.path.abspath("invoices")

    chrome_options = webdriver.ChromeOptions()
    chrome_prefs = {
        "download.default_directory": download_dir,
        "download.prompt_for_download": False,
        "download.directory_upgrade": True,
        "safebrowsing.enabled": True
    }

    chrome_options.add_experimental_option("prefs", chrome_prefs)

    driver = webdriver.Chrome(service=service, options=chrome_options)

    driver.maximize_window()
    driver.get("https://phptravels.net/flights")

    request.cls.driver = driver

    yield driver

    #driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    # take screenshot only if test fails
    if report.when == "call" and report.failed:

        driver = item.funcargs.get("setup", None)

        if driver:

            screenshot_dir = "screenshots"

            if not os.path.exists(screenshot_dir):
                os.makedirs(screenshot_dir)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            file_name = f"failure_{item.name}_{timestamp}.png"

            file_path = os.path.join(screenshot_dir, file_name)

            driver.save_screenshot(file_path)

            print(f"\nScreenshot saved at: {file_path}")


