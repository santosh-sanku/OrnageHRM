from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from selenium.webdriver.common.by import By
from Feature.PageObject.Login_pageobject import LoginPageObject as LPO

from Utilities.readproperty import ReadConfig

from Utilities.LogUtil import Logger
import logging
log = Logger(__name__, logging.INFO)

### Configuring the data
baseURL = ReadConfig.geturl()
username = ReadConfig.getusername()
password = ReadConfig.getpassword()


def before_scenario(context, driver):
    try:

        service = Service(ChromeDriverManager().install())
        context.driver = webdriver.Chrome(service=service)

        print("Browser Version:", context.driver.capabilities['browserVersion'])
        print("ChromeDriver Version:", context.driver.capabilities['chrome']['chromedriverVersion'])

        # Maximize the browser window
        context.driver.maximize_window()

        # Navigate to the URL
        context.driver.get(baseURL)

        # Setting the implicit wait for 10 sec
        context.driver.implicitly_wait(10)

        log.logger.info('Navigated To OrangeHRM Web Page')

        context.driver.find_element(By.XPATH, LPO.username_xpath).send_keys(username)
        # time.sleep(2)
        context.driver.find_element(By.XPATH, LPO.password_xpath).send_keys(password)
        context.driver.find_element(By.XPATH, LPO.login_button_xpath).click()
        # time.sleep(10)
        time.sleep(2)

    except Exception as e:
        print(f"An error occurred in after scenario step: {e}")









