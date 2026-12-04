import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

BASE_URL = "https://www.saucedemo.com/"

@pytest.fixture
def driver():
    options = Options()
    # Comment out the next line if you want to watch the Chrome window open live
    options.add_argument("--headless=new")
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()

def test_positive_valid_login(driver):
    """TC_001: Verify standard_user can log in with valid credentials."""
    driver.get(BASE_URL)
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    assert "inventory.html" in driver.current_url

def test_negative_locked_out_user(driver):
    """TC_002: Verify locked_out_user receives an account lock error."""
    driver.get(BASE_URL)
    driver.find_element(By.ID, "user-name").send_keys("locked_out_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    error_msg = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
    assert "Sorry, this user has been locked out" in error_msg

def test_negative_invalid_password(driver):
    """TC_003: Verify wrong password triggers invalid credentials alert."""
    driver.get(BASE_URL)
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("wrong_password_123")
    driver.find_element(By.ID, "login-button").click()

    error_msg = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
    assert "Username and password do not match" in error_msg

def test_negative_empty_fields(driver):
    """TC_004: Verify submitting empty fields displays required field alert."""
    driver.get(BASE_URL)
    driver.find_element(By.ID, "login-button").click()

    error_msg = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
    assert "Username is required" in error_msg

def test_defect_demo_page_title(driver):
    """TC_005: Simulated failure to demonstrate defect logging in Pytest report."""
    driver.get(BASE_URL)
    # Intentionally asserting wrong title to generate a documented defect
    assert driver.title == "SauceDemo Enterprise Portal"