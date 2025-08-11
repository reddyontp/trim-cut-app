from selenium.webdriver.common.by import By
import time

class CustomersPage:
    def __init__(self, driver, logger=None):
        self.driver = driver
        self.logger = logger

    customers_tab_selector = "a[href='#/trimNcut/customers']"

    def navigate_to_customers_tab(self):
        try:
            # 🔄 Let the file download/modal/toast settle
            time.sleep(5)

            # 🔧 Click using JS exactly like DevTools
            js_code = f"""
                const el = document.querySelector("{self.customers_tab_selector}");
                if (el) {{
                    el.scrollIntoView({{block: 'center'}});
                    el.click();
                    return true;
                }} else {{
                    return false;
                }}
            """
            clicked = self.driver.execute_script(js_code)
            time.sleep(2)

            if clicked and "/customers" in self.driver.current_url:
                if self.logger:
                    self.logger.info("✅ Navigated to Customers page successfully.")
                return True
            else:
                if self.logger:
                    self.logger.warning("⚠️ Clicked but navigation not detected.")
                return False

        except Exception as e:
            if self.logger:
                self.logger.error(f"❌ Fatal error during click: {e}")
            return False
