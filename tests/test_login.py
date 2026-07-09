import pytest
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from url import MAIN_URL, LOGIN_URL, REGISTRATION_URL
from locators import LoginLocators, OrderPageLocators, MainPageLocators, ForgotPasswordLocators
from data import Credentials

class TestLogin():
    def test_login_success_with_taster_login(self, driver):
        driver.get(MAIN_URL)
        driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()

        WebDriverWait(driver, 10).until(expected_conditions.url_to_be(LOGIN_URL))

        driver.find_element(*LoginLocators.EMAIL_FIELD).send_keys(Credentials.email)
        driver.find_element(*LoginLocators.PASSWORD_FIELD).send_keys(Credentials.password)
        driver.find_element(*LoginLocators.LOGIN_BUTTON).click()

        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(OrderPageLocators.ORDER_BUTTON))

        assert driver.current_url != LOGIN_URL
        assert driver.find_element(*OrderPageLocators.ORDER_BUTTON).is_displayed()


    def test_login_via_personal_account_button_successfully(self, driver):
        driver.get(MAIN_URL)
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 10).until(expected_conditions.url_to_be(LOGIN_URL))
        
        driver.find_element(*LoginLocators.EMAIL_FIELD).send_keys(Credentials.email)
        driver.find_element(*LoginLocators.PASSWORD_FIELD).send_keys(Credentials.password)
        driver.find_element(*LoginLocators.LOGIN_BUTTON).click()

        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(OrderPageLocators.ORDER_BUTTON))

        assert driver.current_url != LOGIN_URL
        assert driver.find_element(*OrderPageLocators.ORDER_BUTTON).is_displayed()


    def test_login_via_button_in_the_registration_form_successfully(self, driver):
        driver.get(REGISTRATION_URL)
        driver.find_element(*LoginLocators.REGISTRATION_PAGE_LOGIN).click()

        WebDriverWait(driver, 10).until(expected_conditions.url_to_be(LOGIN_URL))
        
        driver.find_element(*LoginLocators.EMAIL_FIELD).send_keys(Credentials.email)
        driver.find_element(*LoginLocators.PASSWORD_FIELD).send_keys(Credentials.password)
        driver.find_element(*LoginLocators.LOGIN_BUTTON).click()

        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(OrderPageLocators.ORDER_BUTTON))

        assert driver.current_url != LOGIN_URL
        assert driver.find_element(*OrderPageLocators.ORDER_BUTTON).is_displayed()


    def test_login_from_password_recovery_page_using_login_button(self, driver):
        driver.get(LOGIN_URL)
        driver.find_element(*LoginLocators.PASSWORD_RECOVERY_BUTTON).click()

        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(ForgotPasswordLocators.EMAIL_FIELD))
        
        driver.find_element(*ForgotPasswordLocators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.url_to_be(LOGIN_URL))

        driver.find_element(*LoginLocators.EMAIL_FIELD).send_keys(Credentials.email)
        driver.find_element(*LoginLocators.PASSWORD_FIELD).send_keys(Credentials.password)
        driver.find_element(*LoginLocators.LOGIN_BUTTON).click()

        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(OrderPageLocators.ORDER_BUTTON))

        assert driver.current_url != LOGIN_URL
        assert driver.find_element(*OrderPageLocators.ORDER_BUTTON).is_displayed()


    @pytest.mark.parametrize('email, password', [('sanjaeliseenkova50123@yandex.ru', '123457'), ('sanjaeliseenkova5012@yandex.ru', '123456')])
    def test_login_fails_with_incorrect_data(self, driver, email, password):
        driver.get(MAIN_URL)
        driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()

        WebDriverWait(driver, 10).until(expected_conditions.url_to_be(LOGIN_URL))

        driver.find_element(*LoginLocators.EMAIL_FIELD).send_keys(email)
        driver.find_element(*LoginLocators.PASSWORD_FIELD).send_keys(password)
        driver.find_element(*LoginLocators.LOGIN_BUTTON).click()

        assert driver.current_url == LOGIN_URL
        email_field = driver.find_element(*LoginLocators.EMAIL_FIELD)
        password_field = driver.find_element(*LoginLocators.PASSWORD_FIELD)

        assert email_field.get_attribute("value") == email
        assert password_field.get_attribute("value") == password

    
    @pytest.mark.parametrize('email, password', [('sanjaeliseenkova50123@yandex.ru', ''), ('', '123456'), ('', '')])
    def test_login_fails_with_empty_fields(self, driver, email, password):
        driver.get(MAIN_URL)
        driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()

        WebDriverWait(driver, 10).until(expected_conditions.url_to_be(LOGIN_URL))

        driver.find_element(*LoginLocators.EMAIL_FIELD).send_keys(email)
        driver.find_element(*LoginLocators.PASSWORD_FIELD).send_keys(password)
        driver.find_element(*LoginLocators.LOGIN_BUTTON).click()

        assert driver.current_url == LOGIN_URL
        email_field = driver.find_element(*LoginLocators.EMAIL_FIELD)
        password_field = driver.find_element(*LoginLocators.PASSWORD_FIELD)

        assert email_field.get_attribute("value") == email
        assert password_field.get_attribute("value") == password
                