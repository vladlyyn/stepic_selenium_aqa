from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

def calc(x):
    return str(math.log(abs(12*math.sin(int(x)))))

try:
    link = "http://suninjuly.github.io/execute_script.html"
    browser = webdriver.Chrome()
    browser.get(link)

    # 1. Считать значение для переменной x
    xsearch = browser.find_element(By.ID, "input_value")
    x = xsearch.text
    y = calc(x)

    # 2. Заполнить поле ответа
    input1 = browser.find_element(By.ID, 'answer')
    input1.send_keys(y)

    # 3. Выбрать checkbox "I'm the robot"
    input2 = browser.find_element(By.ID, "robotCheckbox")
    input2.click()

    # 4. Переключить radiobutton "Robots rule!"
    input3 = browser.find_element(By.ID, "robotsRule")
    
    # СКРОЛЛИМ К РАДИОБАТТОНУ ПЕРЕД КЛИКОМ
    browser.execute_script("arguments[0].scrollIntoView(true);", input3)
    input3.click()

    # 5. Найти кнопку Submit
    button = browser.find_element(By.TAG_NAME, "button")
    
    # СКРОЛЛИМ К КНОПКЕ ПЕРЕД КЛИКОМ
    browser.execute_script("arguments[0].scrollIntoView(true);", button)
    
    # 6. Нажать на кнопку "Submit"
    button.click()

finally:
    time.sleep(10)
    browser.quit()

print("Good job, pal!🌝")