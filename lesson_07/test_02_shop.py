from selenium import webdriver
from login_page import LoginPage
from main_page import MainPage
from cart_page import CartPage
from checkout_page import CheckoutPage


def test_shop():
    driver = webdriver.Firefox()

    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "secret_sauce")

    main = MainPage(driver)
    main.add_to_cart("Sauce Labs Backpack")
    main.add_to_cart("Sauce Labs Bolt T-Shirt")
    main.add_to_cart("Sauce Labs Onesie")
    main.go_to_cart()

    cart = CartPage(driver)
    cart.checkout()

    checkout = CheckoutPage(driver)
    checkout.fill_form("Иван", "Петров", "123456")
    checkout.continue_checkout()

    total = checkout.get_total()

    driver.quit()

    assert "$58.29" in total
