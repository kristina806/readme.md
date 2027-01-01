from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class MainPage:
    ADD_BUTTON_XPATH = (
        "//div[text()='{}']"
        "/ancestor::div[@class='inventory_item']//button"
    )
    CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def add_to_cart(self, product_name):
        button = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, self.ADD_BUTTON_XPATH.format(product_name))
            )
        )
        button.click()

    def go_to_cart(self):
        cart = self.wait.until(
            EC.element_to_be_clickable(self.CART_LINK)
        )
        cart.click()
