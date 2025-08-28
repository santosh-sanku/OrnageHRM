import os
import random
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from Utilities.WaitUtil import WaitUtil

from Utilities.LogUtil import Logger
import logging
log = Logger(__name__, logging.INFO)

class CommonUtil:

    def __init__(self):
        pass

    @staticmethod
    def capture_page_screenshot(driver):
        try:
            driver.save_screenshot("sample.png")
            log.logger.info('Captured Screenshot Of Entire Page')

        except Exception as err:
            log.logger.warning(f'Issue Capturing The Entire Page Screenshot :{err}')


    @staticmethod
    def capture_element_screenshot(driver, by, locator):
        try:
            element = driver.find_element(by, locator)
            element.screenshot("sample.png")
            log.logger.info(f'Captured The Element Screenshot Of Locator {locator}')

        except Exception as err:
            log.logger.warning(f'Issue Capturing The Element Screenshot Of Locator {locator} :{err}')


    @staticmethod
    def get_element_text(driver, locator):
        try:
            value = driver.find_element(By.XPATH, locator).text
            log.logger.info(f'The Default Value Of The Dropdown:{value} In The Locator is {locator}')
            return value

        except Exception as err:
            log.logger.warning(f' Issue Getting The Text Of Element {locator} : {err}')


    @staticmethod
    def highlight_element(driver, locator, timeout=10):
        try:
            element = WaitUtil.wait_for_element_clickable(driver, locator, timeout)

            style = element.get_attribute("style")

            driver.execute_script(
            "arguments[0].setAttribute('style', arguments[1]);",
            element,
            "border: 3px solid red; background: yellow;"
        )

        except Exception as err:
            log.logger.warning(f'Issue Highlighting The Web element Of {locator}: {err}')