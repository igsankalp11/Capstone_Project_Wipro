class BaseClass:

    def verify_title(self, driver):

        title = driver.title
        print("Page Title:", title)

        assert "PHPTRAVELS" in title