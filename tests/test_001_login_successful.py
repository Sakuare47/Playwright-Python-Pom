from playwright.sync_api import Page, expect
import time

def test_001_login_successful(page, login_page) -> None:
    login_page.login("user1", "pass1")
    time.sleep(2)
    login_page.assert_login_successful()
    time.sleep(2)

    