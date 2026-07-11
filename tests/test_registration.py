import pytest

from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from url import REGISTRATION_URL
from url import LOGIN_URL
from locators import RegistrationLocators
from locators import LoginLocators
from generators import generate_registration_data

class TestRegistration:

    def test_registration_successful(self, driver, registration_data):
        driver.get(REGISTRATION_URL)
        first_name, email, password = registration_data

        driver.find_element(*RegistrationLocators.NAME_FIELD).send_keys(first_name)
        driver.find_element(*RegistrationLocators.EMAIL_FIELD).send_keys(email)
        driver.find_element(*RegistrationLocators.PASSWORD_FIELD).send_keys(password)
        driver.find_element(*RegistrationLocators.REGISTRATION_BUTTON).click()

        WebDriverWait(driver, 10).until(expected_conditions.url_to_be(LOGIN_URL))  

        assert driver.current_url == LOGIN_URL

        login_field = driver.find_element(*LoginLocators.EMAIL_FIELD)
        password_field =  driver.find_element(*LoginLocators.PASSWORD_FIELD)

        assert login_field.get_attribute("value") == ""
        assert password_field.get_attribute("value") == ""


    @pytest.mark.parametrize('password', ['M', 'Mo1', 'Mos2', 'Mosc1'])
    def test_registration_failed_with_incorrect_length_of_password(self, driver, password, registration_data):
        driver.get(REGISTRATION_URL)
        first_name, email, _ = registration_data

        driver.find_element(*RegistrationLocators.NAME_FIELD).send_keys(first_name)
        driver.find_element(*RegistrationLocators.EMAIL_FIELD).send_keys(email)
        driver.find_element(*RegistrationLocators.PASSWORD_FIELD).send_keys(password)
        driver.find_element(*RegistrationLocators.REGISTRATION_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegistrationLocators.ERROR_MESSAGE))

        error_text = driver.find_element(*RegistrationLocators.ERROR_MESSAGE).text

        assert "пароль" in error_text.lower() 


    def test_registration_falied_with_empty_password_field(self, driver, registration_data):
        driver.get(REGISTRATION_URL)
        current_url_before = driver.current_url

        first_name, email, _ = registration_data

        driver.find_element(*RegistrationLocators.NAME_FIELD).send_keys(first_name)
        driver.find_element(*RegistrationLocators.EMAIL_FIELD).send_keys(email)
        driver.find_element(*RegistrationLocators.REGISTRATION_BUTTON).click()

        assert driver.current_url == current_url_before


    def test_registration_falied_with_empty_name_field(self, driver, registration_data):
        driver.get(REGISTRATION_URL)
        current_url_before = driver.current_url

        _ , email, password = registration_data

        driver.find_element(*RegistrationLocators.EMAIL_FIELD).send_keys(email)
        driver.find_element(*RegistrationLocators.PASSWORD_FIELD).send_keys(password)
        driver.find_element(*RegistrationLocators.REGISTRATION_BUTTON).click()

        assert driver.current_url == current_url_before
        

    def test_registration_falied_with_empty_email_field(self, driver, registration_data):
        driver.get(REGISTRATION_URL)
        current_url_before = driver.current_url

        first_name , _ , password = registration_data

        driver.find_element(*RegistrationLocators.NAME_FIELD).send_keys(first_name)
        driver.find_element(*RegistrationLocators.PASSWORD_FIELD).send_keys(password)
        driver.find_element(*RegistrationLocators.REGISTRATION_BUTTON).click()

        assert driver.current_url == current_url_before


    def test_registration_fails_for_already_registered_user(self, driver, registered_user_credentials):
        
        first_name, email, password = registered_user_credentials
        
        driver.get(REGISTRATION_URL)

        driver.find_element(*RegistrationLocators.NAME_FIELD).send_keys(first_name)
        driver.find_element(*RegistrationLocators.EMAIL_FIELD).send_keys(email)
        driver.find_element(*RegistrationLocators.PASSWORD_FIELD).send_keys(password)
        driver.find_element(*RegistrationLocators.REGISTRATION_BUTTON).click()


        assert driver.current_url == REGISTRATION_URL

        name_field = driver.find_element(*RegistrationLocators.NAME_FIELD)
        email_field = driver.find_element(*RegistrationLocators.EMAIL_FIELD)
        password_field = driver.find_element(*RegistrationLocators.PASSWORD_FIELD)

        assert name_field.get_attribute("value") == first_name
        assert email_field.get_attribute("value") == email
        assert password_field.get_attribute("value") == password
