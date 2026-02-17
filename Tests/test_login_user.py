from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from Tests.locators import *
import data

class TestUserLogin:
    def test_login_successfully(self, driver):
        driver.get(data.base_url)
        driver.find_element(*LOGIN_REGISTRATION_BUTTON).click()
        driver.find_element(*EMAIL).send_keys(data.existing_email)
        driver.find_element(*PASSWORD).send_keys(data.existing_password)
        driver.find_element(*LOGIN_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(MAIN_PAGE))
        assert driver.current_url  == 'https://qa-desk.stand.praktikum-services.ru/login'
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_all_elements_located(AVATAR_USER))
        assert driver.find_element(*POST_AN_AD_BUTTON).is_displayed()
        assert driver.find_element(*AVATAR_USER).is_displayed()
        assert driver.find_element(*USER).text == "User."