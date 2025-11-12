from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time
import os

Chrome_options = Options()
Chrome_options.add_argument("--headless")  


browser = webdriver.Chrome()


browser.get("https://www.books.com.tw/")

# 獲取網頁標題
title = browser.title
print("網頁標題:", title)

search=browser.find_element(By.CLASS_NAME, "search_key")
search.send_keys("LLM")
search.send_keys(Keys.RETURN)

time.sleep(2)

checkbox = browser.find_element(By.XPATH, '//*[@id="filter_cat_1"]/label[2]/span')
checkbox.click()

time.sleep(2)


books = browser.find_elements(By.CLASS_NAME, "table-td")    

for book in books:
    try:
        title = book.find_element(By.CSS_SELECTOR, "h4").text
    except:
        title = "N/A"
    try:
        author = book.find_element(By.CLASS_NAME, "author").text
    except:
        author = "N/A"
    try:
        price_element = book.find_element(By.CSS_SELECTOR, "li")
        b_tags = price_element.find_elements(By.TAG_NAME, "b")
        if b_tags:
            price = int(b_tags[-1].text)
        else:
            price = 0  # 或 N/A
    except:
        price = "N/A"
    try:
        link_elem = book.find_element(By.PARTIAL_LINK_TEXT,"LLM")
        link = link_elem.get_attribute("href")
    except:
        link = "N/A"    

    print("書名:", title)
    print("作者:", author)
    print("價格:", price)
    print("連結:", link)
    print("--------------------")