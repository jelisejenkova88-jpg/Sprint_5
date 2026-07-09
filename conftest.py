import pytest

from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from generators import generate_registration_data
from data import Credentials
from url import LOGIN_URL, PERSONAL_ACCOUNT_URL
from locators import LoginLocators, OrderPageLocators, MainPageLocators, ConstructorLocators


@pytest.fixture()
def driver():
    driver = webdriver.Chrome()

    yield driver

    driver.quit()


@pytest.fixture()
def registration_data():
    return generate_registration_data(cohort_number = 50)


@pytest.fixture()
def registered_user_credentials():
    return "TestUser", "test_user_already_exists@yandex.ru", 'ValidPass123'


@pytest.fixture()
def logged_in_personal_account(driver):
    email = Credentials.email
    password = Credentials.password

    driver.get(LOGIN_URL)
    driver.find_element(*LoginLocators.EMAIL_FIELD).send_keys(Credentials.email)
    driver.find_element(*LoginLocators.PASSWORD_FIELD).send_keys(Credentials.password)
    driver.find_element(*LoginLocators.LOGIN_BUTTON).click()

    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(OrderPageLocators.ORDER_BUTTON))
        
    driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()

    WebDriverWait(driver, 10).until(expected_conditions.url_to_be(PERSONAL_ACCOUNT_URL))

    yield driver


@pytest.fixture
def constructor_view(driver):
    email = Credentials.email
    password = Credentials.password

    driver.get(LOGIN_URL)
    driver.find_element(*LoginLocators.EMAIL_FIELD).send_keys(Credentials.email)
    driver.find_element(*LoginLocators.PASSWORD_FIELD).send_keys(Credentials.password)
    driver.find_element(*LoginLocators.LOGIN_BUTTON).click()

    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(ConstructorLocators.BUN_TAB))

    yield driver
