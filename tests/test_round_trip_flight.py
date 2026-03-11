import pytest
from pages.flight_page import FlightPage
from tests.test_data import TestData
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestRoundTripFlight:

    def test_search_round_trip_flight(self, setup):

        driver = setup
        driver.get("https://phptravels.net/flights")

        flight = FlightPage(driver)

        flight.select_round_trip()

        flight.enter_from_city(TestData.ROUND_TRIP_DATA["from_city"])
        flight.enter_to_city(TestData.ROUND_TRIP_DATA["to_city"])
        flight.select_departure_date(TestData.ROUND_TRIP_DATA["date"])

        flight.click_search()

        WebDriverWait(driver, 20).until(
            EC.visibility_of_element_located((By.XPATH, "//button[contains(text(),'Book Now')]"))
        )

        results = driver.find_elements(By.XPATH, "//button[contains(text(),'Book Now')]")

        assert len(results) > 0

        print("Round Trip Flight Search Successful")