from selenium.webdriver.chrome.options import Options
driver=None

import pytest
from selenium import webdriver



def pytest_addoption(parser):
    parser.addoption("--browsername",action="store",default="chrome")

@pytest.fixture(scope="class")
def invokebrowser(request):
    global driver

    browser_name=request.config.getoption("browsername")

    if browser_name=="chrome":
        #driver=webdriver.Chrome()
        # ✅ Block popup notifications
        chrome_options = Options()
        #We're creating an object called chrome_options using Selenium's Options() class.
        # This allows us to customize the behavior of Chrome before we launch it.
        prefs = {"profile.default_content_setting_values.notifications": 2}
        #This line defines a dictionary (prefs) with browser settings.
        #2 = Block all notification popups
        #1 would allow, and 0 would ask the user.
        chrome_options.add_experimental_option("prefs", prefs)
        #We're adding the prefs dictionary to our Chrome options using add_experimental_option.
         #This tells Chrome to use our custom notification settings when launching the browser.


        driver = webdriver.Chrome(options=chrome_options)

    elif browser_name=="firefox":
        driver=webdriver.Firefox()
    driver.get("https://admin.trimncut.in/#/trimNcut/dashboard")
    driver.maximize_window()
    request.cls.driver=driver
    yield
    driver.close()

# Below block of code just one time setup get screenshot & logs as customized report
#@pytest.mark.hookwrapper
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    """
        Extends the PyTest Plugin to take and embed screenshot in html report, whenever test fails.
        :param item:
        """
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extra', [])

    if report.when == 'call' or report.when == "setup":
        xfail = hasattr(report, 'wasxfail')
        if (report.skipped and xfail) or (report.failed and not xfail):
            file_name = report.nodeid.replace("::", "_") + ".png"
            _capture_screenshot(file_name)
            if file_name:
                html = '<div><img src="%s" alt="screenshot" style="width:304px;height:228px;" ' \
                       'onclick="window.open(this.src)" align="right"/></div>' % file_name
                extra.append(pytest_html.extras.html(html))
        report.extra = extra

def _capture_screenshot(name):
    driver.get_screenshot_as_file(name)



