from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from Tests.locators import *
import data
import helpers

class TestCreateAd:
    def test_create_ad_unauthorized_user(self, driver):
        driver.get(data.base_url)
        driver.find_element(*POST_AN_AD_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_all_elements_located(POP_UP_AUTHORIZE_TO_CREATE_AD))
        assert driver.find_element(*POP_UP_AUTHORIZE_TO_CREATE_AD).is_displayed()
        assert driver.find_element(*POP_UP_AUTHORIZE_TO_CREATE_AD_TEXT).text == 'Чтобы разместить объявление, авторизуйтесь'
        
    
    def test_create_ad_authorized_user(self, driver):
        driver.get(data.base_url)
        driver.find_element(*LOGIN_REGISTRATION_BUTTON).click()
        driver.find_element(*EMAIL).send_keys(data.existing_email)
        driver.find_element(*PASSWORD).send_keys(data.existing_password)
        driver.find_element(*LOGIN_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(AVATAR_USER))
        post_ad_button = driver.find_element(*POST_AN_AD_BUTTON)
        driver.execute_script("arguments[0].click();", post_ad_button)
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(NAME))
        name = driver.find_element(*NAME)
        driver.execute_script("arguments[0].scrollIntoView();", name)
        test_name = helpers.TestCreateAd.generate_test_name()
        driver.find_element(*NAME).send_keys(test_name)
        category = WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(DROPDOWN_CATEGORY))
        category.click()
        driver.find_element(*DROPDOWN_CATEGORY_CHOICE).click()
        driver.find_element(*RADIOBUTTON).click()
        city = WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(DROPDOWN_CITY))
        city.click()
        driver.find_element(*DROPDOWN_CITY_CHOICE).click()
        driver.find_element(*PRODUCT_DESCRIPTION).send_keys(data.product_description)
        driver.find_element(*PRICE).send_keys(data.price)      
        driver.find_element(*PUBLISH_BUTTON).click()
        WebDriverWait(driver, 15).until(expected_conditions.visibility_of_element_located(MAIN_PAGE))
        driver.get("https://qa-desk.stand.praktikum-services.ru/profile")
        WebDriverWait(driver, 15).until(expected_conditions.url_contains("/profile"))
        
        feature_ads = WebDriverWait(driver, 15).until(expected_conditions.visibility_of_element_located(FEATURE_ADS))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'smooth'});", feature_ads)
        
        my_ads = WebDriverWait(driver, 15).until(expected_conditions.visibility_of_element_located(MY_ADS))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'smooth'});", my_ads)
        
        paginator = WebDriverWait(driver, 15).until(expected_conditions.visibility_of_element_located(PAGINATOR))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'smooth'});", paginator)
        while True:
            WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located(PAGINATOR_RIGHT))
            paginator_right = driver.find_element(*PAGINATOR_RIGHT)
            if paginator_right.get_attribute("disabled") is not None:
                break
            driver.execute_script("arguments[0].click();", paginator_right)
            WebDriverWait(driver, 10).until(expected_conditions.presence_of_all_elements_located(CARD))

        WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located(CARD_BY_TEXT(test_name)))
        
        cards = driver.find_elements(*CARD)
        assert cards[-1].text == test_name
