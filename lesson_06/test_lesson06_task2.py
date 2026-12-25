from selenium import webdriver


def test_session_storage_auth():
    driver = webdriver.Chrome()
    driver.get("https://gitflic.ru/")

    cookie_user_1 = {
        "SESSID": "OTVhODYzY2YtYjRkNS00MTEzLTlmOWEtNWQ4MTQ3ZTc1NDFk",
        "sessionid2": (
            "3:1780134600.5.1.1766312052118:aZ82Xw:5b1f.1.2:1|1860542819"
            ".-1.20002.0:3.3:1766312052.6:2126789367.7:1773069125|2363191788"
            ".10288550.2.2:10288550.3:1776600602|3:11938393.469113.fakesign"
            "00000000000000000"
        ),
        "X-CSRF-TOKEN": "01bfac0c-7152-4a36-bd2c-7e51578ba0fb",
    }

    cookie_user_2 = {
        "SESSID": "NWU2NzY2YzEtMzY4MS00ZDg1LTgzOWYtOWEyODMwM2EwZmI4",
        "sessionid2": (
            "3:1780134600.5.1.1766312052118:aZ82Xw:5b1f.1.2:1|1860542819"
            ".-1.20002.0:3.3:1766312052.6:2126789367.7:1773069125|2363191788"
            ".10288550.2.2:10288550.3:1776600602|3:11938393.469113.fakesign"
            "00000000000000000"
        ),
        "X-CSRF-TOKEN": "594574c4-2274-4570-a7b2-d9d587331e93",
    }

    def set_cookies(cookies):
        driver.delete_all_cookies()
        for name, value in cookies.items():
            driver.add_cookie({"name": name, "value": value})
        driver.refresh()

    set_cookies(cookie_user_1)
    driver.get("https://gitflic.ru/user/login11111")
    url_user_1 = driver.current_url

    set_cookies(cookie_user_2)
    driver.get("https://gitflic.ru/user/kfeljg")
    url_user_2 = driver.current_url

    assert "login11111" in url_user_1
    assert "kfeljg" in url_user_2

    driver.quit()
