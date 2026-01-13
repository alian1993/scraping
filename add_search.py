from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import pandas as pd

driver =webdriver.Chrome()

links = [
         "https://www.kijiji.ca/b-short-term-rental/ville-de-montreal/c42l1700281?radius=1000.0&address=Montreal%2C+QC&ll=45.5018869%2C-73.56739189999999",
         "https://www.kijiji.ca/b-short-term-rental/vancouver/c42l1700287?radius=1000.0&address=12283+BC-99A%2C+Metro+Vancouver%2C+BC+V3V+2R3%2C+Canada&ll=49.2827498%2C-123.1207057",
         "https://www.kijiji.ca/b-short-term-rental/calgary/c42l1700199?radius=1000.0&address=404+9+Ave+SW%2C+Calgary%2C+AB+T2P+4K7%2C+Canada&ll=51.0447332%2C-114.0718831",
         "https://www.kijiji.ca/b-short-term-rental/winnipeg/c42l1700192?radius=1000.0&address=Portage+Ave%2C+Winnipeg%2C+MB+R3C%2C+Canada&ll=49.8954367%2C-97.1384248",
         "https://www.kijiji.ca/b-short-term-rental/city-of-halifax/c42l1700321?radius=1000.0&address=Hollis+St+Before+Prince+St+%288822%29%2C+Halifax%2C+NS+B3J%2C+Canada&ll=44.64762899999999%2C-63.572918",

]

isNextPresent =True
list_of_adds =[]
for link in links:
    try:
       driver =webdriver.Chrome()
       driver.get(link)
    except:
        print('fail')
        driver.quit()

    while isNextPresent:
        
        
        try:
            WebDriverWait(driver,30).until(
                EC.presence_of_all_elements_located((By.CSS_SELECTOR, 'a[data-testid="listing-link"]'))
            )
            links = driver.find_elements(By.CSS_SELECTOR, 'a[data-testid="listing-link"]')
            for i in range(len(links)):
                list_of_adds.append(links[i].get_attribute('href'))
                #print(links[i].get_attribute('href'))
                #print(i)
        
        except:
            print("driver close because cant find next")
            pd.DataFrame(list_of_adds).to_excel('add_links.xlsx', header=False, index=False)
            driver.quit()
            
        
        try:
            WebDriverWait(driver,30).until(
                EC.element_to_be_clickable((By.LINK_TEXT,'Next'))
            ) 
            driver.find_element(By.LINK_TEXT, 'Next').click() 
        except:
            print("finished link")
            isNextPresent = False
    driver.quit()
    isNextPresent = True

pd.DataFrame(list_of_adds).to_excel('add_links.xlsx', header=False, index=False)

