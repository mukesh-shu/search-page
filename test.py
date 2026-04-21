from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://test.a.ubuy.com.kw/en/")
print("Website opened successfully",driver.current_url)
wait = WebDriverWait(driver, 10)    
# search for a product
search_box =wait.until(EC.element_to_be_clickable((By.XPATH,"//input[@title='Search']")))
verify_search_box = wait.until(EC.visibility_of_element_located((By.XPATH,"//label[normalize-space()='Order From']")))
driver.execute_script("arguments[0].scrollIntoView();",verify_search_box)
assert verify_search_box.is_displayed(),"not shown"
print(" search box is visible successfully")
search_box.send_keys("laptop")
search_box.send_keys(Keys.ENTER)


driver.quit()