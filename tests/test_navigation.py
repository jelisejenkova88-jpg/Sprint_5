import pytest

from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from url import LOGIN_URL, PERSONAL_ACCOUNT_URL
from locators import LoginLocators, OrderPageLocators, MainPageLocators
from data import Credentials

class TestNavigation:

    def test_navigation_to_personal_account_after_login(self, logged_in_personal_account):
        
        driver = logged_in_personal_account
        assert driver.current_url == PERSONAL_ACCOUNT_URL
        

    def test_navigation_from_profile_to_constructor_via_button(self, logged_in_personal_account):
        
        driver = logged_in_personal_account
        driver.find_element(*MainPageLocators.CONSTRUCTOR_BUTTON).click() 
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(MainPageLocators.BURGER_TITLE))
        assert driver.find_element(*MainPageLocators.BURGER_TITLE).is_displayed()
        

    def test_navigation_from_profile_to_home_via_logo(self, logged_in_personal_account):

        driver = logged_in_personal_account
        driver.find_element(*MainPageLocators.LOGO_STELLAR_BURGERS).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(MainPageLocators.BURGER_TITLE))
        assert driver.find_element(*MainPageLocators.BURGER_TITLE).is_displayed()
