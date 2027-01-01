from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:
    URL = (
        "https://bonigarcia.dev/selenium-webdriver-java/"
        "slow-calculator.html"
    )

    DELAY_FIELD = (By.ID, "delay")
    SCREEN = (By.CSS_SELECTOR, ".screen")
    BUTTON_XPATH = "//span[text()='{}']"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 60)

    def open(self):
        self.driver.get(self.URL)

    def set_delay(self, seconds):
        field = self.wait.until(
            EC.visibility_of_element_located(self.DELAY_FIELD)
        )
        field.clear()
        field.send_keys(str(seconds))

    def click_button(self, text):
        button = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, self.BUTTON_XPATH.format(text))
            )
        )
        button.click()

    def wait_result(self, expected):
        self.wait.until(
            lambda d: d.find_element(*self.SCREEN).text == str(expected)
        )

    def get_result(self):
        return self.driver.find_element(*self.SCREEN).text
