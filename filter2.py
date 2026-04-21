import re
import logging
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException
import time


# ---------------------- LOGGER SETUP ----------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class Filters:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.actions = ActionChains(driver)

    # ---------------------- COMMON METHODS ----------------------
    def open_url(self, url):
        logging.info(f"Opening URL: {url}")
        self.driver.get(url)

    def enter_keyword(self, keyword):
        logging.info(f"Searching for keyword: {keyword}")

        search_box = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//input[@title='Search']"))
        )

        verify_search_box = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, "//label[normalize-space()='Order From']"))
        )

        self.driver.execute_script("arguments[0].scrollIntoView();", verify_search_box)
        assert verify_search_box.is_displayed(), "Search section not visible"

        search_box.send_keys(keyword)
        search_box.send_keys(Keys.ENTER)

        logging.info("Search executed successfully")

    def select_store(self):
        logging.info("Selecting store")

        try:
            active_store = self.wait.until(
                EC.visibility_of_element_located(
                    (By.XPATH, "//div[@class='selected-active-store']//div[@data-store-id='US']")
                )
            )
            logging.info(f"Store already active: {active_store.text}")

        except TimeoutException:
            logging.info("No active store found, selecting manually")
            select_store_btn = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//div[@aria-label='1 / 8']"))
            )
            select_store_btn.click()

        verify_list_page = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, "//p[@class='heading brand-search']"))
        )
        assert verify_list_page.is_displayed(), "List page not opened"

        logging.info("List page opened successfully")

    # ---------------------- SORTING ----------------------
    def apply_sorting(self):
        logging.info("Applying sorting: Price High to Low")

        self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[@id='sort-by-button']"))
        ).click()

        self.wait.until(
            EC.visibility_of_element_located((By.XPATH, "//button[normalize-space()='Price: High to Low']"))
        ).click()

        verify_filter = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, "//li[normalize-space()='Sort by: Price: High to Low']"))
        )
        assert verify_filter.is_displayed(), "Sorting not applied"

        logging.info("Sorting applied successfully")
        time.sleep(5)  # Wait for sorting to reflect

        prices = self.wait.until(
            EC.presence_of_all_elements_located((By.XPATH, "//p[contains(@class,'product-price')]"))
        )
        for price in prices:
          print("Raw price:", price.text)
        
        ui_prices = []
        print("Ui prices:", ui_prices)
        for price in prices:
            text = price.text.strip()
            print("Raw price:", text)
            clean = re.sub(r"[^\d.]", "", price.text)
            if clean:
                ui_prices.append(float(clean))
        print("Extracted UI prices:", ui_prices)
        sorted_prices = sorted(ui_prices, reverse=True)
        if sorted_prices == ui_prices:
            logging.info("Sorting validation PASSED")
        else:
            logging.error(f"Sorting FAILED\nUI: {ui_prices}\nExpected: {sorted_prices}")

    # ---------------------- FILTERS ----------------------
    def apply_filters(self):
        logging.info("Applying Express Delivery filter")

        express_icon = self.wait.until(
            EC.presence_of_element_located((By.XPATH, "//div[contains(@class,'custom-checkbox p-3')]"))
        )
        assert express_icon.is_displayed(), "Express icon not visible"

        self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//label[@for='chbx_ufulfilled']"))
        ).click()

        verify_selection = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, "//li[normalize-space()='Express Delivery']"))
        )
        assert verify_selection.is_displayed(), "Filter not applied"

        logging.info("Express Delivery filter applied")

        cards = self.wait.until(
            EC.presence_of_all_elements_located(
                (By.XPATH, "//div[@class='col-lg-3 col-md-4 col-sm-6 col-12 p-0 listing-product']")
            )
        )

        icons = self.wait.until(
            EC.presence_of_all_elements_located(
                (By.XPATH, "//div[contains(@class,'no-delivery-fulfilled ')]")
            )
        )

        if len(cards) == len(icons):
            logging.info("All cards have Express icon")
        else:
            logging.warning("Mismatch in cards vs icons")

    # ---------------------- RANGE SLIDER ----------------------
    def apply_range(self):
        logging.info("Applying price range filter")

        bar = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//span[@class='irs-line']"))
        )

        width = bar.size['width']
        logging.info(f"Slider width: {width}")

        # Click slightly inside the slider
        self.actions.move_to_element_with_offset(bar, 20, 0).click().perform()

        verify_range = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, "//li[contains(text(), 'Price range')]"))
        )
        assert verify_range.is_displayed(), "Price range not applied"

        logging.info("Price range filter applied")

    # ---------------------- BRAND FILTER ----------------------
    def apply_brand_filter(self):
        logging.info("Applying brand filter")

        brand_section = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, "//p[normalize-space()='Brands']"))
        )

        self.driver.execute_script("arguments[0].scrollIntoView();", brand_section)

        self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//div[contains(@class,'input-checkbox')]//label[@for='chbx_b_1']")
            )
        ).click()

        try:
            verify_brand = self.wait.until(
                EC.presence_of_all_elements_located((By.XPATH, "//li[contains(normalize-space(.),'Brand:')]"))
            )
            logging.info(f"Brand filter applied: {verify_brand[0].text}")
        except TimeoutException:
            logging.error("Brand filter not applied")


# ---------------------- MAIN ----------------------
def main():
    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        filters = Filters(driver)

        filters.open_url("https://www.a.ubuy.com.kw/en/")
        filters.enter_keyword("washing machine")
        filters.select_store()
        filters.apply_sorting()
        filters.apply_filters()
        filters.apply_range()
        filters.apply_brand_filter()

    finally:
        driver.quit()


if __name__ == "__main__":
    main()