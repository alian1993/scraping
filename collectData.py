from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd


data_out={}

df = pd.read_excel('add_links.xlsx')
links = df.values.tolist()

print('Total links: '+str(len(links)))


def getAddInfo(website,index):
    try:
        driver = webdriver.Chrome()
        driver.get(website)
        try:
            WebDriverWait(driver,30).until( 
                EC.all_of(
                    EC.presence_of_all_elements_located((By.CSS_SELECTOR, 'span[itemprop="address"]')),
                    EC.presence_of_all_elements_located((By.CSS_SELECTOR, 'span[class="currentPrice-231544276"]')),
                    EC.presence_of_all_elements_located((By.CSS_SELECTOR, 'a[class="link-441721484"]'))
                ) 
            )
            
            address = driver.find_element(By.CSS_SELECTOR, 'span[itemprop="address"]').get_attribute("textContent")
            owner = driver.find_element(By.CSS_SELECTOR,'a[class="link-441721484"]').get_attribute("textContent")
            price = driver.find_element(By.CSS_SELECTOR,'span[class="currentPrice-231544276"]').find_element(By.TAG_NAME,'span').get_attribute("textContent")
            print(address)
            print(owner)
            print(price)
            driver.save_screenshot('./text_files/page'+str(index)+'.png')
            
            description = ''
            mapLink = ''
            phone = ''
            
            try:
                WebDriverWait(driver,5).until(
                    EC.presence_of_all_elements_located((By.CSS_SELECTOR,'div[class="descriptionContainer-2325410428"]'))
                )
                description = driver.find_element(By.CSS_SELECTOR, 'div[class="descriptionContainer-2325410428"]').find_element(By.TAG_NAME,'div').get_attribute('textContent')

            except:
                description = ''

            with open("./text_files/file"+str(index)+".txt", "w") as file:
                file.write(description)
            
            
            
            try:
                WebDriverWait(driver,5).until(
                    EC.presence_of_all_elements_located((By.CSS_SELECTOR,'img[class="mapImage-2944462615"]'))
                )
                mapLink = driver.find_element(By.CSS_SELECTOR, 'img[class="mapImage-2944462615"]').get_attribute('src')
            except:
                print('no map')
                mapLink = ''
            
            try:
                WebDriverWait(driver,5).until(
                    EC.presence_of_all_elements_located((By.CSS_SELECTOR,'span[class="revealCopy-2432551891"]'))
                )
                driver.find_element(By.CSS_SELECTOR,'span[class="revealCopy-2432551891"]').click()
                try:
                    WebDriverWait(driver,5).until(
                    EC.presence_of_all_elements_located((By.CSS_SELECTOR,'a[class="phoneNumberContainer-844151497"]'))
                    )
                    phone = driver.find_element(By.CSS_SELECTOR, 'a[class="phoneNumberContainer-844151497"]').get_attribute('href')
                except:
                    phone = ''

            except:
                print('no phone')
                phone = ''

            

            print(mapLink)
            print(phone)
        
            data_out[index]={'weblink':website, 'price':price,'owner name':owner,'address':address,'maplink':mapLink, 'phone':phone}
        
            

        except:
            print("failed add results")
        driver.quit()
    except:
        print("fail")
        

i=1
current_link = 1

for link in links:
    getAddInfo(link[0],i)
    print("current_link: "+str(current_link))
    print("total collected: "+ str(i))
    current_link+=1
    i=len(data_out)+1


   

v = pd.DataFrame.from_dict(data_out)
v = v.T
v.to_excel("data_out.xlsx")
