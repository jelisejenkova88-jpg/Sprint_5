import pytest

from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from locators import ConstructorLocators

class TestConstructor:

    def test_buns_tab_is_active_by_default_and_shows_buns(self, constructor_view):
        driver = constructor_view
        
        active_tab_element = WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located(ConstructorLocators.CURRENT_TAB))

        assert "Булки" in active_tab_element.text

        all_actives_tabs = driver.find_elements(*ConstructorLocators.CURRENT_TAB)
        assert len(all_actives_tabs) == 1 


    def test_sauces_tab_activates_and_shows_sauces(self, constructor_view):
        driver = constructor_view
        driver.find_element(*ConstructorLocators.SAUCES_TAB).click()
        active_tab_element = WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located(ConstructorLocators.CURRENT_TAB))

        assert "Соусы" in active_tab_element.text

        all_actives_tabs = driver.find_elements(*ConstructorLocators.CURRENT_TAB)
        assert len(all_actives_tabs) == 1 


    def test_fillings_tab_activates_and_shows_fillings(self, constructor_view):
        driver = constructor_view
        driver.find_element(*ConstructorLocators.FILLINGS_TAB).click()
        active_tab_element = WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located(ConstructorLocators.CURRENT_TAB))

        assert "Начинки" in active_tab_element.text

        all_actives_tabs = driver.find_elements(*ConstructorLocators.CURRENT_TAB)
        assert len(all_actives_tabs) == 1 
