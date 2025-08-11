from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class barberviewpage:
    def __init__(self,driver,logger):
        self.driver=driver
        self.logger=logger



    #object locators
    Approve=(By.CSS_SELECTOR,".btn.btn-approve.ng-star-inserted")


    #ACTION METHODS
    # Method to click on the Approve button
    def click_on_Approve_button(self):
        Approve_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(barberviewpage.Approve)
        )
        Approve_button.click()
        self.logger.info("Successfully clicked on Approve button.") #log info will print


