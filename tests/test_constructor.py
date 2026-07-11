import pytest

from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from locators import ConstructorLocators

class TestConstructor:

    def test_constructor_buns_tab_activation_on_click(self, constructor_view):
        driver = constructor_view
        driver.find_element(*ConstructorLocators.SAUCES_TAB).click()
        active_tab_element = WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located(ConstructorLocators.CURRENT_TAB))

        assert "Булки" not in active_tab_element.text

        buns_tab = WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(ConstructorLocators.BUN_TAB))
        buns_tab.click()
        WebDriverWait(driver, 10).until(expected_conditions.text_to_be_present_in_element(ConstructorLocators.CURRENT_TAB, "Булки"))
      
        final_active_tab = driver.find_element(*ConstructorLocators.CURRENT_TAB)
        assert "Булки" in final_active_tab.text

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
