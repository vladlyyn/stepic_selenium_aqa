from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math
def calc(x):
  return str(math.log(abs(12*math.sin(int(x)))))

try:
    link = "http://suninjuly.github.io/alert_accept.html"
    browser = webdriver.Chrome()
    browser.get(link)

    input4 = browser.find_element(By.CSS_SELECTOR, "[class='btn btn-primary']")
    input4.click()

    confirm = browser.switch_to.alert
    confirm.accept()

    xsearch = browser.find_element(By.ID, "input_value")
    x = xsearch.text
    y = calc(x)

    input1 = browser.find_element(By.ID, 'answer')
    input1.send_keys(y)

    button = browser.find_element(By.CSS_SELECTOR, "[class='btn btn-primary']")
    button.click()

finally:
    # ожидание чтобы визуально оценить результаты прохождения скрипта
    time.sleep(10)
    # закрываем браузер после всех манипуляций
    browser.quit()


print()
print('~~~~~~~~~~~~~~~~~')
print("Good job, pal!🐺")
print('~~~~~~~~~~~~~~~~~')
print()


