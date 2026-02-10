from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

try:
    link = "http://suninjuly.github.io/file_input.html"
    browser = webdriver.Chrome()
    browser.get(link)


    input1 = browser.find_element(By.CSS_SELECTOR, '[name="firstname"]')
    input1.send_keys('Anonim')
    input2 = browser.find_element(By.CSS_SELECTOR, '[name="lastname"]')
    input2.send_keys('Anonimich')
    input3 = browser.find_element(By.CSS_SELECTOR, '[name="email"]')
    input3.send_keys('Anonimich@gmail.com')
    current_dir = os.path.abspath(os.path.dirname(__file__))
    file_path = os.path.join(current_dir, 'YO.txt')
    fileup = browser.find_element(By.CSS_SELECTOR, '[type="file"]')
    fileup.send_keys(file_path)
    button = browser.find_element(By.CSS_SELECTOR, '[class="btn btn-primary"]')
    button.click()


finally:
    time.sleep(10)
    browser.quit()

print("Good job, pal!🌝")