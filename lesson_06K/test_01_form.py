from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_form():
    driver = webdriver.Edge()
    driver.get(
        "https://bonigarcia.dev/selenium-webdriver-java/"
        "data-types.html"
    )

    wait = WebDriverWait(driver, 10)

    form_data = {
        "first-name": "Иван",
        "last-name": "Петров",
        "address": "Ленина, 55-3",
        "e-mail": "test@skypro.com",
        "phone": "+7985899998787",
        "city": "Москва",
        "country": "Россия",
        "job-position": "QA",
        "company": "SkyPro",
    }

    wait.until(EC.presence_of_element_located((By.NAME, "first-name")))

    for field_name, value in form_data.items():
        field = wait.until(
            EC.visibility_of_element_located((By.NAME, field_name))
        )
        field.send_keys(value)

    submit_button = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']"))
    )
    submit_button.click()

    zip_code = wait.until(
        EC.visibility_of_element_located((By.ID, "zip-code"))
    )
    assert "alert-danger" in zip_code.get_attribute("class")

    for field_name in form_data:
        field = driver.find_element(By.ID, field_name)
        assert "alert-success" in field.get_attribute("class")

    driver.quit()
