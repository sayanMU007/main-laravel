from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import random

driver = webdriver.Chrome()

driver.get("http://127.0.0.1:8000")

time.sleep(2)

email = driver.find_element(By.NAME, "email")
password = driver.find_element(By.NAME, "password")

email.send_keys(f"user{random.randint(1,999)}@test.com")
password.send_keys("password123")

time.sleep(2)
driver.quit()
