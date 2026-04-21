
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
import logging
import time

logging.basicConfig(level=logging.INFO,format="%(asctime)s - %(levelname)s - %(message)s")



class Flow:
    def __init__(self,driver):
        self.driver = driver

        self.wait = WebDriverWait(self.driver, 10)
    def Open_url(self, url):
        self.driver.get(url)
    def click_popup(self):
        try:
            popup = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Accept']")))
            popup.click()
            logging.info("Popup closed successfully")
        except TimeoutException:
            logging.info("No popup appeared")
    def enter_keyword(self,keyword):
        search_box = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//input[@title='Search']")))
        verify_search_box = self.wait.until(EC.visibility_of_element_located((By.XPATH,"//label[normalize-space()='Order From']")))
        self.driver.execute_script("arguments[0].scrollIntoView();",verify_search_box)
        assert verify_search_box.is_displayed(),"not shown"
        print(" search box is visible successfully")
        search_box.send_keys(keyword)
        search_box.send_keys(Keys.ENTER)
        logging.info("Search executed successfully")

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
        logging.info("List page opened successfully")

    def open_detail_page(self):
        product = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//div[contains(@class,'listing-product')]//h2[1]")))
        product.click()
        self.driver.switch_to.window(self.driver.window_handles[-1])
        verify_detail_page = self.wait.until(EC.visibility_of_element_located((By.XPATH,"//span[contains(normalize-space(),'Order now')]")))
        assert verify_detail_page.is_displayed(),"detail page is not opened"
        print("detail page opened successfully")
        logging.info("Detail page opened successfully")
        try:
            pop_up2 = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//span[@id='save-country']")))
            pop_up2.click()
            logging.info("Country selection popup closed successfully")
        except TimeoutException:
            logging.info("No country selection popup appeared")

    def add_to_cart(self):
        add_cart = self.wait.until(EC.presence_of_element_located((By.XPATH,"//button[@id='add-to-cart-btn']")))
        print("Displayed:", add_cart.is_displayed())
        print("Enabled:", add_cart.is_enabled()) 
        add_cart.click()
        verify_cart = self.wait.until(EC.visibility_of_element_located((By.XPATH,"//span[@id='add-to-cart-badge']")))
        assert verify_cart.is_displayed(),"product is not added to cart"
        print("product added to cart successfully")
        Open_cart = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//a[@id='add-to-cart-view-cart']")))
        Open_cart.click()
        verify_cart_page = self.wait.until(EC.visibility_of_element_located((By.XPATH,"//p[@class='h2 fw-bold poppins-font']")))
        assert verify_cart_page.is_displayed(),"cart page is not opened"
        #print("cart page opened successfully")
        logging.info("Cart page opened successfully")

    def click_checkout(self):
        print("true")
        scroll = self.wait.until(EC.visibility_of_element_located((By.XPATH,"//p[@class='h2-heading font-weight-bold mt-2']")))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", scroll)
        checkout = self.wait.until(EC.visibility_of_element_located((By.XPATH,"//button[@id='proceed-to-checkout']")))
        print("Displayed:", checkout.is_displayed())
        time.sleep(5)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", checkout)
        checkout.click()
        assert "ubcheckout" in self.driver.current_url, "Checkout page URL is incorrect"
        print("checkout page opened successfully",self.driver.current_url)
        logging.info("Checkout page opened successfully")

    def add_address(self, address):
        name = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//input[@id='billing:fullname']")))
        self.driver.execute_script("arguments[0].scrollIntoView();", name)
        name.send_keys(address['name'])
        phone = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//input[@id='billing:telephone']")))
        self.driver.execute_script("arguments[0].scrollIntoView();", phone)
        phone.send_keys(address['phone'])
        email = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//input[@id='billing:email']")))
        self.driver.execute_script("arguments[0].scrollIntoView();", email)
        email.send_keys(address['email'])
        city_element = self.wait.until(EC.presence_of_element_located((By.XPATH,"//select[@id='billing:city']")))
        self.driver.execute_script("arguments[0].scrollIntoView();", city_element)
        city = Select(city_element)
        city.select_by_visible_text(address['city'])
        building = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//input[@id='billing:address_house_no']")))
        self.driver.execute_script("arguments[0].scrollIntoView();", building)
        building.send_keys(address['building'])
        street = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//input[@id='billing:address_street']")))
        self.driver.execute_script("arguments[0].scrollIntoView();", street)
        street.send_keys(address['street'])
        block = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//input[@id='billing:address_block']")))
        self.driver.execute_script("arguments[0].scrollIntoView();", block)
        block.send_keys(address['block'])
        Address_type_element = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//select[@id='billing:customer_address_type']")))
        self.driver.execute_script("arguments[0].scrollIntoView();", Address_type_element)
        Address_type_element.click()
        Address_type = Select(Address_type_element)
        Address_type.select_by_visible_text(address['address_type'])
        save_address = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//button[@id='billing-save-btn']")))
        self.driver.execute_script("arguments[0].scrollIntoView();", save_address)
        save_address.click()
        try:
            skip_phone_verification = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//a[@id='billing-skip-btn']")))
            skip_phone_verification.click()
        except:
            pass
        verify_shipping_address = self.wait.until(EC.visibility_of_element_located((By.XPATH,"//p[normalize-space()='Shipping Address']")))
        assert verify_shipping_address.is_displayed(),"shipping address is not added"
        #print("shipping address added successfully")
        logging.info("Shipping address added successfully")

    def select_shipping_method(self):
        shipping_method = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//label[@for='s_method_aramex_economy']")))
        self.driver.execute_script("arguments[0].scrollIntoView();", shipping_method)
        shipping_method.click()
        time.sleep(5)
        logging.info("Shipping method selected successfully")
    def select_payment_method(self):
        payment_method = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//label[normalize-space()='KNET']")))
        self.driver.execute_script("arguments[0].scrollIntoView();", payment_method)
        payment_method.click()
        logging.info("Payment method selected successfully")
        click_continue_to_payment = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//button[@class='place-order-btn ']")))
        click_continue_to_payment.click()
        time.sleep(5)
        assert "paymentpage" in self.driver.current_url, "Payment page URL is incorrect"
        print("payment page opened successfully",self.driver.current_url)
        logging.info("Payment page opened successfully")
        click_cancel_order = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//input[@id='cancel']")))
        click_cancel_order.click()
        assert "failure" in self.driver.current_url, "Not redirected back to checkout page after cancelling order"
        print("redirected back to checkout page successfully",self.driver.current_url)
        logging.info("Redirected back to checkout page successfully")
        retry_payment = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//a[normalize-space()='Retry Payment']")))
        retry_payment.click()
        assert "ubcheckout" in self.driver.current_url, "Payment page URL is incorrect after retrying payment"
        print("payment page opened successfully after retrying payment",self.driver.current_url)
        logging.info("Payment page opened successfully after retrying payment")
    
def main():
    driver = webdriver.Chrome()
    driver.maximize_window()
    
    try:
        flow = Flow(driver)
        flow.Open_url("https://a.ubuy.com.kw/en/")
        flow.click_popup()
        flow.enter_keyword("burger")
        flow.select_store()
        flow.open_detail_page()
        flow.add_to_cart()
        flow.click_checkout()
        address = {
            "name": "MUkesh Kumar",
            "phone": "96512345678",
            "email": "mukesh.kumar.qa@ubuy.com",
            "city": "Abdally",
            "building": "123",
            "street": "Main Street",
            "block": "5",
            "address_type": "Home"
        }
        flow.add_address(address)
        flow.select_shipping_method()
        flow.select_payment_method()
    finally:
        driver.quit()
if __name__ == "__main__":
    main()    

      