from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_shop():
    driver = webdriver.Firefox()
    driver.get("https://www.saucedemo.com/")

    wait = WebDriverWait(driver, 10)

    username_field = wait.until(
        EC.visibility_of_element_located((By.ID, "user-name"))
    )
    username_field.send_keys("standard_user")

    password_field = driver.find_element(By.ID, "password")
    password_field.send_keys("secret_sauce")

    login_button = driver.find_element(By.ID, "login-button")
    login_button.click()

    products = [
        "Sauce Labs Backpack",
        "Sauce Labs Bolt T-Shirt",
        "Sauce Labs Onesie",
    ]

    for product in products:
        add_button = wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    f"//div[text()='{product}']"
                    "/ancestor::div[@class='inventory_item']"
                    "//button",
                )
            )
        )
        add_button.click()

    cart_link = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".shopping_cart_link"))
    )
    cart_link.click()

    checkout_button = wait.until(
        EC.element_to_be_clickable((By.ID, "checkout"))
    )
    checkout_button.click()

    first_name = wait.until(
        EC.visibility_of_element_located((By.ID, "first-name"))
    )
    first_name.send_keys("Иван")

    last_name = driver.find_element(By.ID, "last-name")
    last_name.send_keys("Петров")

    postal_code = driver.find_element(By.ID, "postal-code")
    postal_code.send_keys("123456")

    continue_button = driver.find_element(By.ID, "continue")
    continue_button.click()

    total_element = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".summary_total_label")
        )
    )
    total_text = total_element.text

    driver.quit()

    assert "$58.29" in total_text
