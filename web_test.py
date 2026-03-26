from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

# 1. SETUP: Open the Chrome Browser
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

try:
    # 2. STRATEGY: Navigate to the target site
    print("Navigating to Login Page...")
    driver.get("https://the-internet.herokuapp.com/login")

    # 3. EXECUTION: Type in the credentials (the "Boring/Repetitive" stuff)
    # We find elements by their "ID" (which we found by Inspecting the page)
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    
    # Click the Login button
    driver.find_element(By.CSS_SELECTOR, "button.radius").click()

    # 4. VALIDATION: Check if we actually logged in (The "Battle Plan")
    # We look for the green success message
    time.sleep(2) # Wait a second for the page to load
    success_msg = driver.find_element(By.ID, "flash").text
    
    if "You logged into a secure area!" in success_msg:
        print("✅ TEST PASSED: Login was successful!")
    else:
        print("❌ TEST FAILED: Could not find success message.")

finally:
    # 5. CLEANUP: Close the browser after 3 seconds
    time.sleep(3)
    driver.quit()