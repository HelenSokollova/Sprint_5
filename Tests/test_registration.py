from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from Tests.locators import *
import data
import helpers

class TestRegistration:
    def test_registration_successfully(self, driver):
        test_emeil = helpers.TestRegistration.generate_valid_email()
        driver.get(data.base_url)
        driver.find_element(*LOGIN_REGISTRATION_BUTTON).click()
        driver.find_element(*NO_ACCOUNT_BUTTON).click()
        driver.find_element(*EMAIL).send_keys(test_emeil)
        driver.find_element(*PASSWORD).send_keys(data.password)
        driver.find_element(*CONFIRM_PASSWORD).send_keys(data.password)
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(MAIN_PAGE))
        assert driver.current_url  == 'https://qa-desk.stand.praktikum-services.ru/regiatration'
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_all_elements_located(AVATAR))
        assert driver.find_element(*POST_AN_AD_BUTTON).is_displayed()
        assert driver.find_element(*AVATAR).is_displayed()
        assert driver.find_element(*USER).text == "User."


    def test_registration_incorrect_email(self, driver):
        driver.get(data.base_url)
        driver.find_element(*LOGIN_REGISTRATION_BUTTON).click()
        driver.find_element(*NO_ACCOUNT_BUTTON).click()
        driver.find_element(*EMAIL).send_keys(data.incorrect_email)
        driver.find_element(*PASSWORD).send_keys(data.password)
        driver.find_element(*CONFIRM_PASSWORD).send_keys(data.password)
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(POP_UP_INCORRECT_EMAIL))
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(INPUT_RED_HIGHLIGHT))
        red_inputs = driver.find_elements(*INPUT_RED_HIGHLIGHT)
        assert len(red_inputs) == 3
        assert driver.find_element(*ERROR).is_displayed()

    def test_registration_with_existing_email(self, driver):
        driver.get(data.base_url)
        driver.find_element(*LOGIN_REGISTRATION_BUTTON).click()
        driver.find_element(*NO_ACCOUNT_BUTTON).click()
        driver.find_element(*EMAIL).send_keys(data.existing_email)
        driver.find_element(*PASSWORD).send_keys(data.password)
        driver.find_element(*CONFIRM_PASSWORD).send_keys(data.password)
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(POP_UP_INCORRECT_EMAIL))
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(INPUT_RED_HIGHLIGHT))
        red_inputs = driver.find_elements(*INPUT_RED_HIGHLIGHT)
        assert len(red_inputs) == 3
        assert driver.find_element(*ERROR).is_displayed()