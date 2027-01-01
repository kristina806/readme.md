from selenium import webdriver
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_calculator():
    driver: WebDriver = webdriver.Chrome()
    driver.get(
        "https://bonigarcia.dev/selenium-webdriver-java/"
        "slow-calculator.html"
    )

    wait = WebDriverWait(driver, 60)

    delay_field = wait.until(
        EC.visibility_of_element_located((By.ID, "delay"))
    )
    delay_field.clear()
    delay_field.send_keys("45")

    for button_text in ("7", "+", "8", "="):
        button = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, f"//span[text()='{button_text}']")
            )
        )
        button.click()

    result = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".screen")
        )
    )
    wait.until(lambda d: result.text == "15")

    assert result.text == "15"

    driver.quit()
