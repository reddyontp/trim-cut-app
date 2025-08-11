import time

import pytest
from selenium.common import StaleElementReferenceException

from Pageobject.Dashboardpage import Dashboardpage
from Pageobject.barberviewpage import barberviewpage
from Pageobject.customerspage import CustomersPage
from Utilities.Baseclass import BaseClass


class TestDashboardscreen(BaseClass):

    def test_dashboard(self):
        logger=self.getlogger()
        dashboardpage=Dashboardpage(self.driver,logger)

        logger.info("Entering email and password.")
        dashboardpage.emailinput()
        dashboardpage.passwordinput()

        logger.info("Clicking on login button.")
        dashboardpage.loginbuttonclick()
        time.sleep(2)

        logger.info("Clicked on  menu options")
        dashboardpage.clickonmenuoptions()
        time.sleep(2)

        # Check if the View button is present
        if not dashboardpage.is_view_button_present():
            pytest.skip("Skipping test: No new barber requests (View button not visible).")
        # Proceed only if the View button is available
        dashboardpage.click_view_button()
        time.sleep(2)


        #Object creation for barberviewpage
        Barberviewpage = barberviewpage(self.driver, logger)
        Barberviewpage.click_on_Approve_button()
        time.sleep(2)

        #object creation for Customers page
        # Assume `driver` is your WebDriver and `logger` is optional
        customers_page = CustomersPage(self.driver, logger)
        customers_page.navigate_to_customers_tab()










