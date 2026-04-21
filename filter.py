from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException
import re


import time


class Filters:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,10)
        self.actions = ActionChains(driver)
    def Open_url(self, url):
        self.driver.get(url)
    def enter_keyword(self,keyword):
        search_box = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//input[@title='Search']")))
        verify_search_box = self.wait.until(EC.visibility_of_element_located((By.XPATH,"//label[normalize-space()='Order From']")))
        self.driver.execute_script("arguments[0].scrollIntoView();",verify_search_box)
        assert verify_search_box.is_displayed(),"not shown"
        print(" search box is visible successfully")
        search_box.send_keys(keyword)
        search_box.send_keys(Keys.ENTER)
    def select_store(self):
        try:
            Active_store = self.wait.until(EC.visibility_of_element_located((By.XPATH,"//div[@class='selected-active-store']//div[@data-store-id='US']")))
            print("store is active",Active_store.text)
        except TimeoutException:
            select_store1 = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//div[@aria-label='1 / 8']")))
            select_store1.click()
        verify_list_page =  self.wait.until(EC.visibility_of_element_located((By.XPATH,"//p[@class='heading brand-search']")))
        assert verify_list_page.is_displayed(),"list is not opened"
        print("list page opened succcesfully")
    def Apply_sorting(self):
        drop_sorting = self.wait.until(EC.presence_of_element_located((By.XPATH,"//button[@id='sort-by-button']")))
        drop_sorting.click()
        time.sleep(2)
        select_sorting = self.wait.until(EC.visibility_of_element_located((By.XPATH,"//button[normalize-space()='Price: High to Low']")))
        select_sorting.click()
        verify_applied_filter = self.driver.find_element(By.XPATH,"//li[normalize-space()='Sort by: Price: High to Low']")
        assert verify_applied_filter.is_displayed(), "filter not  selected "
        print("filter selected succesfully",verify_applied_filter.text)
        time.sleep(5)
        products_info = self.wait.until(EC.presence_of_all_elements_located((By.XPATH,"//div[contains(@class,'isting-product')]//p[contains(@class,'product-price')]")))

        #verify_sorting_result = self.wait.until(EC.presence_of_all_elements_located((By.XPATH,"//div[contains(@class,'isting-product')]//p[contains(@class,'product-price')]")))
        #texts = [element.text for element in verify_sorting_result]  
        #print("Extracted price texts:", texts)   
        Ui_list = []
        for product in products_info:
            text = product.text.split("\n")[0]
            clean = re.sub(r"[^\d.]", "", text)
            if clean:
              Ui_list.append(float(clean))
        sorted_list = sorted(Ui_list, reverse=True)
        if (Ui_list == sorted_list):
             print("Sorting is correct (descending)",sorted_list)
             print("UI list is in correct order:", Ui_list)
        else:
            print("sorting is not correct", Ui_list,)
            print("sorted list",sorted_list)
    def Apply_filters(self):
        verify_express_icon = self.wait.until(EC.presence_of_element_located((By.XPATH,"//div[contains(@class,'custom-checkbox p-3')]")))
        assert verify_express_icon.is_displayed(), "express delivry icon is not displayed "
        print("express delivery icon as wel as check box is dispalyed succesfully")
        time.sleep(2)
        click_icon = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//label[@for='chbx_ufulfilled']")))
        click_icon.click()
        verify_express_selection = self.wait.until(EC.visibility_of_element_located((By.XPATH,"//li[normalize-space()='Express Delivery']")))
        assert verify_express_selection.is_displayed(),"not selected"
        print("filter applied succesfully",verify_express_selection.text)
        cards = self.wait.until(EC.presence_of_all_elements_located((By.XPATH,"//div[@class='col-lg-3 col-md-4 col-sm-6 col-12 p-0 listing-product']")))
        verify_icons = self.wait.until(EC.presence_of_all_elements_located((By.XPATH,"//div[contains(@class,'no-delivery-fulfilled ')]")))
        if len(verify_icons) == len(cards):
            print("All cards have icon")
        else:
            print("Mismatch found")
    def Apply_range(self):
        bar = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//span[@class='irs-line']")))
        width = bar.size['width']
        print("width of the bar",width)
        self.actions.move_to_element_with_offset(bar, 20, 0).click().perform()
        #self.actions.click_and_hold(bar).move_by_offset(80, 0).click().perform()
        p_range = self.wait.until(EC.visibility_of_element_located((By.XPATH,"//li[contains(text(), 'Price range')]")))
        assert p_range.is_displayed(),"not applied"
        print("It working properly",p_range.text)
    def apply_brand_filter(self):
        scroll_to_brand = self.wait.until(EC.visibility_of_element_located((By.XPATH,"//p[normalize-space()='Brands']")))
        self.driver.execute_script("arguments[0].scrollIntoView();",scroll_to_brand)
        select_brand = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//div[contains(@class,'input-checkbox')]//label[@for='chbx_b_1']")))
        select_brand.click()
        #time.sleep(2)
        try:
           verify_brand  = self.wait.until(EC.presence_of_all_elements_located((By.XPATH,"//li[contains(normalize-space(.),'Brand:')]")))
           print("filter applied successfully",verify_brand[0].text)
        except:
            print("filter not applied scrapping called")
        
def main():
        driver  = webdriver.Chrome()
        driver.maximize_window()
        obj = Filters(driver)
        obj.Open_url("https://www.a.ubuy.com.kw/en/")
        obj.enter_keyword("Macbook")
        obj.select_store()
        obj.Apply_sorting()
        obj.Apply_filters()
        obj.Apply_range()
        obj.apply_brand_filter()
        driver.quit()
if __name__ =="__main__":
    main()


