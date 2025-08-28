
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


class Helper:

    def __init__(self):
        pass

    @staticmethod
    def locate_and_input_text(driver, locator, value, timeout=10):
        """Reusable function to locate an input field and type value into it"""
        try:
            element = WebDriverWait(driver, timeout).until(
                EC.element_to_be_clickable((By.XPATH, locator))
            )
            element.click()
            time.sleep(0.5)  # small focus delay

            element.send_keys(Keys.CONTROL, 'a')
            element.send_keys(Keys.BACKSPACE)

            element.send_keys(value)
            log.logger.info(f'Entered the value "{value}" into field: {locator}')

        except Exception as err:
            log.logger.warning(f'Issue entering value "{value}" in {locator}: {err}')

    @staticmethod
    def locate_and_click(driver, locator, timeout):
        """Reusable function to locate and click on the field"""
        try:
            element = WebDriverWait(driver, timeout).until(
                EC.element_to_be_clickable((By.XPATH, locator))
            )
            element.click()
            log.logger.info(f'Clicked On Locator {locator}')

        except Exception as err:
            log.logger.warning(f'Issue Clicking The Locator {locator} :{err}')

    @staticmethod
    def locate_and_click_by_value(driver, locator, value, timeout=5):
        """Reusable function to locate and click on the field"""
        try:
            locator = locator.format(value=value)

            element = WebDriverWait(driver, timeout).until(
                EC.element_to_be_clickable((By.XPATH, locator))
            )
            element.click()

            log.logger.info(f'Clicked On Locator {locator}')

        except Exception as err:
            log.logger.warning(f'Issue Clicking The Locator {locator} :{err}')

    @staticmethod
    def highlight_element(element, driver, effect_time=5, color="red", border="3px solid"):
        try:
            """Highlights (blinks) a Selenium Webdriver element"""
            driver = element._parent

            def apply_style(s):
                driver.execute_script("arguments[0].setAttribute('style', arguments[1]);", element, s)

            original_style = element.get_attribute('style')
            new_style = f"border: {border} {color}; {original_style}"
            apply_style(new_style)
            if effect_time > 0:
                import time
                time.sleep(effect_time)
                apply_style(original_style)

            log.logger.info('Highlighted The Element')

        except Exception as err:
            log.logger.warning(f'Issue Highlighting The Element {err}')


    @staticmethod
    def select_dropdown_by_text(driver, locator, value=None, timeout=10, is_custom=False, option_xpath=None,
                                assert_selection=True):
        """
        Handles dropdown selection for both <select> tags and custom dropdowns.
        - If value is None: just returns the currently selected value.
        - If value is provided: selects it (only if not already selected).
        - Returns the final selected value.
        - Optionally asserts the correct value is selected (default = True).
        """
        try:
            dropdown = WaitUtil.wait_for_element_clickable(driver, locator, timeout)

            if is_custom:
                # --- CUSTOM DROPDOWN ---
                current_text = dropdown.text.strip()
                log.logger.info(f'The Selected Dropdown Value Is : {current_text}')

                if not value:
                    log.logger.info(f"Current custom dropdown value: {current_text}")
                    return current_text

                if current_text == value:
                    log.logger.info(f"Dropdown already has value '{value}' selected (custom).")
                    return current_text

                # Click dropdown and choose value
                dropdown.click()
                time.sleep(1)

                option = WaitUtil.wait_for_element_clickable(driver, option_xpath.format(value=value), timeout)
                option.click()
                log.logger.info(f"Selected custom dropdown value: {value}")

                # Get final value after selection
                final_value = WaitUtil.wait_for_element_visible(driver, locator, timeout).text.strip()

            else:
                # --- STANDARD <select> DROPDOWN ---
                from selenium.webdriver.support.ui import Select
                select = Select(dropdown)
                current_text = select.first_selected_option.text.strip()

                if not value:
                    log.logger.info(f"Current standard dropdown value: {current_text}")
                    return current_text

                if current_text == value:
                    log.logger.info(f"Dropdown already has value '{value}' selected.")
                    return current_text

                # Select the new value
                select.select_by_visible_text(value)
                log.logger.info(f"Selected standard dropdown value: {value}")

                # Get final value after selection
                final_value = select.first_selected_option.text.strip()

            # --- Assertion check ---
            if assert_selection and value:
                assert final_value == value, f"Dropdown selection failed! Expected '{value}', but got '{final_value}'"
                log.logger.info(f"Assertion passed: Dropdown value is '{final_value}'")

            return final_value

        except Exception as err:
            log.logger.warning(f"Dropdown selection failed: {err}")
            # return None


    # @staticmethod
    # def select_dropdown_by_text(driver, locator, value, timeout=10, is_custom=False, option_xpath=None, assert_selection=True):
    #     try:
    #
    #         dropdown = WaitUtil.wait_for_element_clickable(driver, locator, timeout)
    #         dropdown.click()
    #         time.sleep(1)
    #
    #         if is_custom:
    #             # Custom dropdown handling
    #             option = WaitUtil.wait_for_element_clickable(driver, option_xpath.format(value=value), timeout)
    #             option.click()
    #         else:
    #             # Standard <select> handling
    #             select = Select(dropdown)
    #             select.select_by_visible_text(value)
    #
    #     except Exception as err:
    #         log.logger.warning(f'Issue Selecting The Drop Down {value}  : {err}')

    @staticmethod
    def select_radio_button(driver, locator, timeout=10, assert_selection=True):
        """
        Selects a radio button only if it is NOT already selected.

        Args:
            driver: WebDriver instance
            locator: XPath or CSS of the radio input element
            timeout: wait time for element
            assert_selection: verifies the radio is selected after click

        Returns:
            True if the radio button is selected (either was already selected or clicked successfully)
            False if selection failed
        """
        try:
            element = WaitUtil.wait_for_element_clickable(driver, locator, timeout)

            # --- Step 1: Check if already selected ---
            if element.is_selected():
                log.logger.info(f"Radio button already selected: {locator}")
                return True  # No action needed

            # --- Step 2: Click to select ---
            element.click()
            log.logger.info(f"Clicked on radio button: {locator}")

            # --- Step 3: Assertion (optional) ---
            if assert_selection:
                WaitUtil.wait_for_element_visible(driver, locator, timeout)
                assert element.is_selected(), f"Radio button not selected for locator: {locator}"
                log.logger.info("Assertion passed: Radio button is now selected")

            return element.is_selected()

        except Exception as err:
            log.logger.warning(f"Radio button selection failed: {err}")
            return False

    @staticmethod
    def get_toast_message(driver,locator, timeout=10):
        try:
            toast_element = WebDriverWait(driver, timeout).until(
                EC.visibility_of_element_located((By.XPATH, locator))
            )
            message = toast_element.text
            log.logger.info(message)

            print("Toast Message:", message)
            return message

        except Exception as e:
            print("No toast message found:", e)
            return None

