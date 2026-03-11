import pytest
from pages.flight_page import FlightPage
from tests.test_data import TestData
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.excel_reader import read_booking_data


excel_data = read_booking_data("testdata/booking_data.xlsx")


class TestOneWayFlight:

    @pytest.mark.parametrize("booking_data", excel_data)
    def test_search_one_way_flight(self, setup, booking_data):

        driver = setup
        driver.get("https://phptravels.net/flights")

        flight = FlightPage(driver)

        flight.enter_from_city(TestData.ONE_WAY_DATA["from_city"])
        flight.enter_to_city(TestData.ONE_WAY_DATA["to_city"])
        flight.select_departure_date(TestData.ONE_WAY_DATA["date"])


        flight.click_search()

        # wait until flights are loaded
        WebDriverWait(driver, 30).until(
            EC.visibility_of_element_located((By.XPATH, "//button[.//span[contains(text(),'Book Now')]]"))
        )

        print("Flights loaded successfully")

        flight.click_book_now()

        flight.fill_booking_details(booking_data)

        # confirm booking
        flight.confirm_booking()

        WebDriverWait(driver, 30).until(
            EC.url_contains("invoice")
        )

        # capture screenshot
        flight.capture_invoice_screenshot()

        # download invoice
        flight.download_invoice()