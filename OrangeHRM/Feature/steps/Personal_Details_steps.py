from behave import *

from selenium.webdriver.common.by import By

from Feature.PageObject.MyInfo_PO import MYINFOPageObject as MINPO
from Utilities.Helper import Helper

import time


from Utilities.LogUtil import Logger
import logging
log = Logger(__name__, logging.INFO)


@when(u'Navigate To My Info Page')
def step_impl(context):
    try:
        context.driver.find_element(By.XPATH, MINPO.my_info_xpath).click()
        log.logger.info("Navigated To My Info Page")
        time.sleep(5)

    except Exception as err:
        log.logger.warning(f"Issue Navigating To Admin Page: {err}")


@when(u"Enter First Name As \'{first_name}\'")
def step_impl(context, first_name):
    try:

        Helper.locate_and_input_text(
            driver=context.driver,
            locator=MINPO.employee_first_name_xpath,
            value=first_name,
            timeout=10
        )

    except Exception as err:
        log.logger.warning(f'Issue Entering First Name: {err}')


@when(u"Enter Middle Name As \'{middle_name}\'")
def step_impl(context, middle_name):
    try:
        Helper.locate_and_input_text(
            driver=context.driver,
            locator=MINPO.employee_middle_name_xpath,
            value=middle_name,
            timeout=10
        )

    except Exception as err:
        log.logger.info(f'Issue Entering The Middle Name : {err}')


@when(u"Enter Last Name As \'{last_name}\'")
def step_impl(context, last_name):
    try:
        Helper.locate_and_input_text(
            driver=context.driver,
            locator=MINPO.employee_last_name_xpath,
            value=last_name,
            timeout=10
        )

    except Exception as err:
        log.logger.info(f'Issue Entering The Last Name : {err}')


@when(u"Enter Employee Id As \'{employee_id}\'")
def step_impl(context, employee_id):
    try:
        Helper.locate_and_input_text(
            driver=context.driver,
            locator=MINPO.employee_id_xpath,
            value=employee_id,
            timeout=10
        )

    except Exception as err:
        log.logger.info(f'Issue Entering The Employee Id : {err}')


@when(u"Enter Other Id As \'{other_id}\'")
def step_impl(context, other_id):
    try:
        Helper.locate_and_input_text(
            driver=context.driver,
            locator=MINPO.employee_other_id_xpath,
            value=other_id,
            timeout=10
        )

    except Exception as err:
        log.logger.info(f'Issue Entering The Other Id : {err}')


@when(u"Enter Driver License Number As \'{license_no}\'")
def step_impl(context, license_no):
    try:
        Helper.locate_and_input_text(
            driver=context.driver,
            locator=MINPO.driver_license_number_xpath,
            value=license_no,
            timeout=10
        )

    except Exception as err:
        log.logger.info(f'Issue Entering The License Number : {err}')


@when(u"Enter The Driver License Expiry Date As \'{calender}\'")
def step_impl(context, calender):
    try:

        date_value, month_value, year_value = calender.split("-")

        """ Click On The Calender """
        Helper.locate_and_click(
            driver=context.driver,
            locator=MINPO.license_expiry_calender_xpath,
            timeout=10
        )
        time.sleep(2)

        """ Click On The Year Dropdown & Value """
        Helper.select_dropdown_by_text(
            driver=context.driver,
            locator=MINPO.license_expiry_year_dd_xpath,  # dropdown box
            value=year_value,
            is_custom=True,
            option_xpath=MINPO.license_expiry_year_value_xpath,
            timeout=10
        )
        log.logger.info(f'Clicked On Year : {year_value}')
        time.sleep(2)

        """ Click On The Month Dropdown & Value """
        Helper.select_dropdown_by_text(
            driver=context.driver,
            locator=MINPO.license_expiry_month_dd_xpath,  # dropdown box
            value=month_value,
            is_custom=True,
            option_xpath=MINPO.license_expiry_month_value_xpath,
            timeout=10
        )
        log.logger.info(f'Clicked On Month : {month_value}')
        time.sleep(1)

        """ Click On The Date Value As 25 """
        Helper.locate_and_click_by_value(
            driver=context.driver,
            locator=MINPO.license_expiry_date_value_xpath,
            value=date_value,
            timeout=10
        )
        log.logger.info(f'Clicked On Date : {date_value}')

        #
        # Helper.locate_and_click(
        #     driver=context.driver,
        #     locator=MINPO.license_expiry_date_value_xpath,
        #     timeout=10
        # )
        time.sleep(5)

    except Exception as err:
        log.logger.info(f'Issue Entering The License Number : {err}')


@when(u"Select Nationality As \'{nationality}\'")
def step_impl(context, nationality):
    try:
        Helper.select_dropdown_by_text(
            driver=context.driver,
            locator=MINPO.nationality_dd_xpath,  # dropdown box
            value=nationality,
            is_custom=True,
            option_xpath=MINPO.nationality_option_value_xpath,
            timeout=10
        )

    except Exception as err:
        log.logger.info(f'Issue Entering The License Number : {err}')


@when(u"Select Marital Status As \'{marital_status}\'")
def step_impl(context, marital_status):
    try:

        Helper.select_dropdown_by_text(
            driver= context.driver,
            locator= MINPO.marital_status_dd_xpath,  # dropdown box
            value=marital_status,
            is_custom=True,
            option_xpath=MINPO.marital_status_value_option_xpath,
            timeout=10
        )
        time.sleep(5)

    except Exception as err:
        log.logger.info(f'Issue Entering The License Number : {err}')


@when(u"Select Gender As \'{gender}\'")
def step_impl(context, gender):
    try:

        if gender == "Female":
            locator = MINPO.female_xpath
        else:
            locator = MINPO.male_xpath

        Helper.select_radio_button(
            driver=context.driver,
            locator=locator
        )

    except Exception as err:
        log.logger.info(f'Issue Entering The License Number : {err}')


@when(u"Click On Save Button In Personal Details")
def step_impl(context):
    try:
        Helper.locate_and_click(context.driver, MINPO.save_button_personal_xpath, timeout=10)
        time.sleep(5)

    except Exception as err:
        log.logger.info(f'Issue Entering The License Number : {err}')


@Then(u"Get The Success Message In Personal Details")
def step_impl(context):
    try:
        Helper.wait_for_element_visible(context.driver, MINPO.personal_details_toast_message, timeout=10)
        Helper.get_toast_message(context.driver, MINPO.personal_details_toast_message)
        time.sleep(5)

    except Exception as err:
        log.logger.info(f'Issue Entering The License Number : {err}')


@when(u"Select Blood Type As \'{blood_type}\'")
def step_impl(context, blood_type):
    try:
        Helper.select_dropdown_by_text(
            driver= context.driver,
            locator= MINPO.blood_type_dd_xpath,  # dropdown box
            value=blood_type,
            is_custom=True,
            option_xpath=MINPO.blood_type_value_xpath,
            timeout=10
        )

    except Exception as err:
        log.logger.info(f'Issue Selecting The Blood Type : {err}')


@when(u"Enter Test Field As \'{test_field}\'")
def step_impl(context, test_field):
    try:

        Helper.locate_and_input_text(
            driver=context.driver,
            locator=MINPO.test_field_xpath,
            value=test_field,
            timeout=10
        )

    except Exception as err:
        log.logger.warning(f'Issue Entering First Name: {err}')


@when(u"Click On Add Button For Attachment")
def step_impl(context):
    try:
        Helper.locate_and_click(context.driver, MINPO.add_attach_button_xpath, timeout=10)

    except Exception as err:
        log.logger.info(f'Issue Entering The License Number : {err}')


@when(u"Click On Browse Button")
def step_impl(context):
    try:
        Helper.locate_and_click(context.driver, MINPO.browse_icon_xpath, timeout=10)
        time.sleep(5)

    except Exception as err:
        log.logger.info(f'Issue Entering The License Number : {err}')


@when(u"Enter Comment As \'{comment}\'")
def step_impl(context, comment):
    try:

        Helper.locate_and_input_text(
            driver=context.driver,
            locator=MINPO.comment_xpath,
            value=comment,
            timeout=10
        )

    except Exception as err:
        log.logger.warning(f'Issue Entering First Name: {err}')




