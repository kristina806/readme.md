from selenium import webdriver
from calculator_page import CalculatorPage


def test_calculator():
    driver = webdriver.Chrome()
    page = CalculatorPage(driver)

    page.open()
    page.set_delay(45)

    for button in ("7", "+", "8", "="):
        page.click_button(button)

    page.wait_result(15)

    assert page.get_result() == "15"

    driver.quit()
