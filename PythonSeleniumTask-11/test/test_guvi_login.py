import time
from selenium.webdriver.common.by import By

# -----1. Positive URL ------
def test_validate_url_positive(setup):
    driver = setup
    actualurl = driver.current_url
    expected_url = "https://www.guvi.in/sign-in/"
    assert actualurl == expected_url
    print("Positive URL validation passed")

# -------Negative URL --------
def test_validate_url_negative(setup):
    driver = setup
    actual_url = driver.current_url
    expected_url = "https://www.guvi.in/login"
    assert actualurl == expected_url
    print("Negative URL validation failed")

# -------2. username and password box is visible and enabled -----
def test_login_fields_visible_enabled(setup):
    driver = setup
    driver.get("https://www.guvi.in/sign-in/")
    time.sleep(2)

    #------ Locate username and password fields ------
    username_box = driver.find_element(By.ID, "email")
    password_box = driver.find_element(By.ID, "password")

    #------ visibility and enabled state -------
    assert username_box.is_displayed(), "Username box is not visible"
    assert username_box.is_enabled(), "Username box is not enabled"
    assert password_box.is_displayed(), "Password box is not visible"
    assert password_box.is_enabled(), "Password box is not enabled"

# ------3. Submit button is working (Positive) -----
def test_submit_button_positive(setup):
    driver = setup
    driver.find_element(By.ID, "email").send_keys("bindhuashokan643@gmail.com")
    driver.find_element(By.ID, "password").send_keys("Bindhu@15")
    driver.find_element(By.ID, "login-btn").click()
    time.sleep(2)
    print("Submit button clicked successfully")

# ------ Submit button is working (Negative) ---------
def test_submit_button_negative(setup):
    driver = setup
    driver.find_element(By.ID, "email").set_text("bindhuashokan643@gmail.com")
    driver.find_element(By.ID, "password").set_text("Bindhu@15")
    driver.find_element(By.ID, "Login").click()
    print("Wrong submit button")