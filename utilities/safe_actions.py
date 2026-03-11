from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SafeActions:

    @staticmethod
    def safe_click(driver, locator, timeout=20, retries=3):

        for i in range(retries):
            try:
                element = WebDriverWait(driver, timeout).until(
                    EC.element_to_be_clickable(locator)
                )

                driver.execute_script(
                    "arguments[0].scrollIntoView({block:'center'});", element
                )

                element.click()
                return

            except StaleElementReferenceException:
                if i == retries - 1:
                    raise