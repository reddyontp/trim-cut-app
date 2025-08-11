import time
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Dashboardpage:
    def __init__(self, driver, logger):
        self.driver = driver
        self.logger = logger

    # Object locators
    email = (By.CSS_SELECTOR, "#email")
    password = (By.CSS_SELECTOR, "#password")
    login = (By.XPATH, "(//span[@class='mat-mdc-button-touch-target'])[1]")
    barber = (By.XPATH, "//button[normalize-space()='Barbers']")
    dropdown = (By.CSS_SELECTOR, "select.timeframe-select")
    view_button = (By.XPATH, "//div[@class='card-body']//div[1]//div[2]//button[1]")
    download = (By.CSS_SELECTOR, "img[src='../../../assets/rep_downld.png']")

    # Action methods
    def emailinput(self):
        self.driver.find_element(*Dashboardpage.email).send_keys("info@softexer.com")

    def passwordinput(self):
        self.driver.find_element(*Dashboardpage.password).send_keys("1234567890")

    def loginbuttonclick(self):
        try:
            login_button = WebDriverWait(self.driver, 30).until(
                EC.element_to_be_clickable(Dashboardpage.login)
            )
            self.driver.execute_script("arguments[0].scrollIntoView();", login_button)
            ActionChains(self.driver).move_to_element(login_button).click().perform()
        except Exception as e:
            self.logger.error(f"Error during login button click: {e}")
            raise

    def clickonmenuoptions(self):
        try:
            barber_btn = WebDriverWait(self.driver, 30).until(
                EC.element_to_be_clickable(Dashboardpage.barber))
            barber_btn.click()

            dropdown_element = WebDriverWait(self.driver, 20).until(
                EC.presence_of_element_located(Dashboardpage.dropdown))
            Select(dropdown_element).select_by_visible_text("Year")

            download_button = WebDriverWait(self.driver, 30).until(
                EC.element_to_be_clickable(Dashboardpage.download))
            download_button.click()

            self.logger.info("Successfully clicked on download icon.")
            time.sleep(4)

        except Exception as e:
            self.logger.error(f"Error clicking on menu options: {e}")
            raise

    def is_view_button_present(self):
        try:
            WebDriverWait(self.driver, 5).until(
                EC.presence_of_element_located(Dashboardpage.view_button)
            )
            self.logger.info("View button is present. There is at least one new barber request.")
            return True
        except TimeoutException:
            self.logger.warning("View button NOT found. No new barber requests.")
            return False

    def click_view_button(self):
        try:
            for attempt in range(3):
                try:
                    view_btn = WebDriverWait(self.driver, 10).until(
                        EC.element_to_be_clickable(Dashboardpage.view_button)
                    )
                    view_btn.click()
                    self.logger.info("Clicked on 'View' button.")
                    break # if condition satisfied then ,break keyword will execute.
                except StaleElementReferenceException:
                    self.logger.warning(f"StaleElementReferenceException occurred (attempt {attempt + 1}). Retrying...")
                    time.sleep(2)
        except Exception as e:
            self.logger.error(f"Failed to click 'View' button: {e}")
            raise
