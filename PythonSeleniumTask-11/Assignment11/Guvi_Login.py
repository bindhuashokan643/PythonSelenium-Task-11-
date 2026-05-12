import time
from selenium import webdriver
from selenium.webdriver.common.by import By

# ----- Launch browser -----
driver = webdriver.Chrome()

# ---- 1. Visit the  URL ----
driver.get("https://www.guvi.in")
driver.maximize_window()
time.sleep(5)

# ----- 2.Click to the Login button -----
driver.get("https://www.guvi.in/sign-in/")
time.sleep(5)

# ----- 3.Login using user name -----
driver.find_element(By.ID, "email").send_keys("bindhuashokan643@gmail.com")


# ----- enter password -----
driver.find_element(By.ID, "password").send_keys("Bindhu@15")


# ----- click login button -----
driver.find_element(By.ID, "login-btn").click()
time.sleep(5)

current_url = driver.current_url
print("After login:", current_url)

# ----- 4. close the browser and stop the automation -----
driver.quit()
print("Automation stopped. Browser closed.")

