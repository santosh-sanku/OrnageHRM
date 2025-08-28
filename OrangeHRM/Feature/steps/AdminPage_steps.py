from behave import *

from Feature.PageObject.Admin_pageobject import AdminPageObject as APO

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from selenium.webdriver.common.by import By

from Utilities.LogUtil import Logger
import logging
log = Logger(__name__, logging.INFO)





@when(u'Navigate To Admin Page')
def step_impl(context):
    try:
        context.driver.find_element(By.XPATH, APO.admin_menu_xpath).click()
        log.logger.info("Navigated To Admin Page")
        time.sleep(15)

    except Exception as err:
        log.logger.warning(f"Issue Navigating To Admin Page: {err}")


@when(u'Get The List Of Employee Records From The Admin Page Table')
def step_impl(context):
    try:
        record = context.driver.find_elements(By.XPATH, APO.table_tr_xpath)
        log.logger.info(len(record))

        for i in record:
            log.logger.info(i.text)
            break

    except Exception as err:
        log.logger.warning(f"Issue Getting The Employee Record From The Admin Page Table: {err}")















# @when(u'Click On Reset Button')
# def step_impl(context):
#     raise NotImplementedError(u'STEP: When Click On Reset Button')
#
#
# @when(u'Click On Search Button')
# def step_impl(context):
#     raise NotImplementedError(u'STEP: When Click On Search Button')
#
#
# @when(u'Enter "Santosh@123" As Username')
# def step_impl(context):
#     raise NotImplementedError(u'STEP: When Enter "Santosh@123" As Username')
#
#
# @when(u'Enter "Santosh" As Employee Name')
# def step_impl(context):
#     raise NotImplementedError(u'STEP: When Enter "Santosh" As Employee Name')