import pytest

from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from url import LOGIN_URL
from locators import LogoutLocators, LoginLocators

class TestLogout:
    def test_logout_success_from_personal_account(self, logged_in_personal_account):
        driver = logged_in_personal_account

        driver.find_element(*LogoutLocators.LOGOUT_BUTTON).click()

        WebDriverWait(driver, 10).until(expected_conditions.url_to_be(LOGIN_URL))

        assert driver.current_url == LOGIN_URL
        assert driver.find_element(*LoginLocators.LOGIN_BUTTON).is_displayed()
