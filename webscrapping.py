import time 
import requests 
import pandas as pd 
from bs4 import BeautifulSoup
from selenium import webdriver 
from selenium.webdriver.chrome.options import Options 
from selenium.webdriver.common.by import By
import json 
import io 


url = "https://www.espn.com.br/futebol/estatisticas/_/liga/FIFA.WORLD/temporada/2026/vista/"

option = Options()
option.headless = True 
driver = webdriver.Chrome()

driver.get(url)
time.sleep(10)

element = driver.find_element(By.XPATH, "//div[@class='ResponsiveTable top-score-table']")
html_content = element.get_attribute('outerHTML')


soup = BeautifulSoup(html_content, 'html.parser')

tables = pd.read_html(io.StringIO(html_content))
df = tables[0]
print(df.head(10))





driver.quit()