from behave import *

from Feature.PageObject.PIM_pageobject import PIMPageObject as PIM

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from selenium.webdriver.common.by import By

from Utilities.LogUtil import Logger
import logging
log = Logger(__name__, logging.INFO)





# @when(u'Navigate To PIM Page')
# def step_impl(context):
#     try:
#         context.driver.find_element(By.XPATH, PIM.pim_menu_xpath).click()
#         log.logger.info("Navigated To PIM Page")
#         time.sleep(15)
#
#     except Exception as err:
#         log.logger.warning(f"Issue Navigating To Admin Page: {err}")

