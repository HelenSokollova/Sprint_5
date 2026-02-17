from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from Tests.locators import *
import data

class TestUserLogout:
    def test_logout_successfully(self, driver):
        driver.get(data.base_url)
        driver.find_element(*LOGIN_REGISTRATION_BUTTON).click()
        driver.find_element(*EMAIL).send_keys(data.existing_email)
        driver.find_element(*PASSWORD).send_keys(data.existing_password)
        driver.find_element(*LOGIN_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(EXIT_BUTTON))
        driver.find_element(*EXIT_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_all_elements_located(LOGIN_REGISTRATION_BUTTON))
        avatar = driver.find_elements(*AVATAR_USER)
        assert len(avatar) == 0
        user = driver.find_elements(*USER)
        assert len(user) == 0
        assert driver.find_element(*POST_AN_AD_BUTTON).is_displayed()
        assert driver.find_element(*LOGIN_REGISTRATION_BUTTON).is_displayed()