from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
import os
from datetime import datetime
from utils.logger import get_logger
import time



class FlightPage:

    from_city = (By.XPATH, "//input[@placeholder='Departure City or Airport']")
    to_city = (By.XPATH, "//input[@placeholder='Arrival City or Airport']")
    departure_date = (By.XPATH, "//input[@placeholder='Departure Date']")

    search_button = (By.XPATH, "//button[contains(@type,'submit')]")

    def __init__(self, driver):

        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
        self.log = get_logger("FlightPage")


    def enter_from_city(self, city):

        element = self.wait.until(
            EC.element_to_be_clickable(self.from_city)
        )

        element.click()
        element.clear()
        element.send_keys(city)

        suggestion = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//div[normalize-space()='Mumbai, Maharashtra, India']")
            )
        )

        suggestion.click()

    def enter_to_city(self, city):

        element = self.wait.until(
            EC.element_to_be_clickable(self.to_city)
        )

        element.click()
        element.clear()
        element.send_keys(city)

        suggestion = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//div[normalize-space()='New Delhi, National Capital Territory of India, India']")
            )
        )

        suggestion.click()

    def select_departure_date(self, date):
        element = self.wait.until(
            EC.element_to_be_clickable(self.departure_date)
        )

        element.click()
        import time
        time.sleep(2)

        day = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "/html[1]/body[1]/div[3]/div[1]/table[1]/tbody[1]/tr[3]/td[7]/div[1]"))
        )

        day.click()

        import time
        time.sleep(2)


    def click_search(self):
        search_btn = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@type,'submit')]"))
        )

        # click using JavaScript (avoids interception issues)
        self.driver.execute_script("arguments[0].click();", search_btn)

        self.log.info("Search button clicked")

        # wait until results page loads (Book Now buttons appear)
        self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//button[.//span[contains(text(),'Book Now')]]")
            )
        )

        self.log.info("Flights loaded successfully")

    def click_book_now(self):
        book_button = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "(//button[.//span[contains(text(),'Book Now')]])[1]")
            )
        )

        self.driver.execute_script("arguments[0].scrollIntoView(true);", book_button)
        self.driver.execute_script("arguments[0].click();", book_button)

        print("Book now clicked")

    def slow_type(self, element, text, delay=0.1):
        for char in text:
            element.send_keys(char)
            time.sleep(delay)

    def fill_booking_details(self, booking_data):

        wait = WebDriverWait(self.driver, 30)




        # TITLE DROPDOWN (Guest)

        title_dropdown = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//select[@x-model='primary_guest.title']"))
        )

        # scroll to element
        self.driver.execute_script("arguments[0].scrollIntoView(true);", title_dropdown)

        # select value
        Select(title_dropdown).select_by_visible_text("Mr")

        print("Title selected successfully")









        first_name = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Enter First Name']"))
        )

        first_name.clear()
        first_name.send_keys(booking_data["first_name"])

        # LAST NAME
        last_name = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Enter Last Name']"))
        )

        last_name.clear()
        last_name.send_keys(booking_data["last_name"])


        #email

        email = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//input[@x-model='primary_guest.email']"))
        )

        self.driver.execute_script("arguments[0].scrollIntoView(true);", email)

        email.clear()
        email.send_keys(booking_data["email"])

        # COUNTRY CODE DROPDOWN

        country_dropdown = wait.until(
            EC.presence_of_element_located((By.XPATH, "//select[@x-model='primary_guest.country_code']"))
        )

        self.driver.execute_script("arguments[0].scrollIntoView(true);", country_dropdown)

        self.driver.execute_script("""
        var select = arguments[0];
        for (var i = 0; i < select.options.length; i++) {
            if (select.options[i].text.includes('+91')) {
                select.selectedIndex = i;
                select.dispatchEvent(new Event('change'));
                break;
            }
        }
        """, country_dropdown)

        # PHONE
        phone = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Enter Phone Number']"))
        )

        phone.clear()
        phone.send_keys(booking_data["phone"])

        # NATIONALITY DROPDOWN

        nationality_dropdown = wait.until(
            EC.presence_of_element_located((By.XPATH, "//div[@class='mb-4']//select[@class='select']"))
        )

        self.driver.execute_script("arguments[0].scrollIntoView(true);", nationality_dropdown)

        self.driver.execute_script("""
        var select = arguments[0];
        for (var i = 0; i < select.options.length; i++) {
            if (select.options[i].text === 'India') {
                select.selectedIndex = i;
                select.dispatchEvent(new Event('change'));
                break;
            }
        }
        """, nationality_dropdown)

        # DOB DAY

        dob_day = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "(//label[contains(text(),'Date of Birth')]/following::select)[1]")
            )
        )

        self.driver.execute_script("""
        var select = arguments[0];
        for (var i = 0; i < select.options.length; i++) {
            if (select.options[i].text.trim() === '23') {
                select.selectedIndex = i;
                select.dispatchEvent(new Event('change'));
                break;
            }
        }
        """, dob_day)

        # DOB MONTH

        dob_month = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "(//label[contains(text(),'Date of Birth')]/following::select)[2]")
            )
        )

        self.driver.execute_script("""
        var select = arguments[0];
        for (var i = 0; i < select.options.length; i++) {
            if (select.options[i].text.includes('Oct')) {
                select.selectedIndex = i;
                select.dispatchEvent(new Event('change'));
                break;
            }
        }
        """, dob_month)

        # DOB YEAR

        dob_year = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "(//label[contains(text(),'Date of Birth')]/following::select)[3]")
            )
        )

        self.driver.execute_script("""
        var select = arguments[0];
        for (var i = 0; i < select.options.length; i++) {
            if (select.options[i].text.trim() === '2001') {
                select.selectedIndex = i;
                select.dispatchEvent(new Event('change'));
                break;
            }
        }
        """, dob_year)




        # PHONE
        passport = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='6 - 15 Numbers']"))
        )

        passport.clear()
        passport.send_keys(booking_data["passport"])








        # PAY LATER PAYMENT METHOD

        pay_later = wait.until(
            EC.element_to_be_clickable((
                By.XPATH,
                "//div[normalize-space()='Pay Later']/ancestor::label"
            ))
        )

        self.driver.execute_script("arguments[0].scrollIntoView(true);", pay_later)

        self.driver.execute_script("arguments[0].click();", pay_later)

        print("Pay Later selected")









        # ACCEPT TERMS & CONDITIONS

        terms_checkbox = wait.until(
            EC.element_to_be_clickable((
                By.XPATH,
                "//label[contains(.,'Terms & Conditions')]"
            ))
        )

        self.driver.execute_script("arguments[0].click();", terms_checkbox)

        # CONFIRM BOOKING BUTTON

        confirm_booking = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(.,'Confirm Booking')]"))
        )

        self.driver.execute_script("arguments[0].click();", confirm_booking)

        print("Confirm Booking button clicked")
        self.log.info("Confirm Booking button clicked")

    def confirm_booking(self):
        wait = WebDriverWait(self.driver, 20)

        confirm_button = wait.until(
            EC.element_to_be_clickable((
                By.XPATH,
                "/html/body/div[2]/div[2]/div[1]/div[1]/form/div[7]/div[2]"
            ))
        )

        self.driver.execute_script("arguments[0].scrollIntoView(true);", confirm_button)
        self.driver.execute_script("arguments[0].click();", confirm_button)

        print("Confirm booking clicked")
        self.log.info("Confirm booking clicked")







    def capture_invoice_screenshot(self):

        screenshot_dir = "screenshots"

        if not os.path.exists(screenshot_dir):
            os.makedirs(screenshot_dir)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        file_path = os.path.join(screenshot_dir, f"invoice_{timestamp}.png")

        self.driver.save_screenshot(file_path)

        print(f"Screenshot saved at: {file_path}")




    def download_invoice(self):
        wait = WebDriverWait(self.driver, 20)

        download_btn = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//div[@class='btn light w-full flex items-center justify-start gap-2 cursor-pointer']")
            )
        )

        # scroll to button
        self.driver.execute_script("arguments[0].scrollIntoView(true);", download_btn)

        # click using JS (more stable)
        self.driver.execute_script("arguments[0].click();", download_btn)

        print("Invoice download triggered")
        self.log.info("Invoice download triggered")

