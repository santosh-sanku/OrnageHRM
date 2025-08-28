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

from Utilities.LogUtil import Logger
import logging
log = Logger(__name__, logging.INFO)


class WaitUtil:

    def __init__(self):
        pass

    @staticmethod
    def wait_for_element_visible(driver, locator, timeout=10):
        """Wait for an element to be visible"""
        return WebDriverWait(driver, timeout).until(
            EC.visibility_of_element_located((By.XPATH, locator))
        )

    @staticmethod
    def wait_for_element_present(driver, locator, timeout=10):
        """Wait for an element to be present in the DOM"""
        return WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((By.XPATH, locator))
        )

    @staticmethod
    def wait_for_element_clickable(driver, locator, timeout=10):
        """Wait for an element to be clickable"""
        return WebDriverWait(driver, timeout).until(
            EC.element_to_be_clickable((By.XPATH, locator))
        )

    @staticmethod
    def wait_for_text_in_element(driver, locator, text, timeout=10):
        """Wait until the element contains the given text"""
        WebDriverWait(driver, timeout).until(
            EC.text_to_be_present_in_element((By.XPATH, locator), text)
        )
        return driver.find_element(By.XPATH, locator)

    @staticmethod
    def wait_for_text_in_value(driver, locator, text, timeout=10):
        """Wait until the element's value attribute contains the given text"""
        WebDriverWait(driver, timeout).until(
            EC.text_to_be_present_in_element_value((By.XPATH, locator), text)
        )
        return driver.find_element(By.XPATH, locator)

    @staticmethod
    def wait_for_alert(driver, timeout=10):
        """Wait for an alert to be present"""
        return WebDriverWait(driver, timeout).until(EC.alert_is_present())

    @staticmethod
    def wait_for_element_not_visible(driver, locator, timeout=10):
        """Wait until an element is no longer visible"""
        WebDriverWait(driver, timeout).until(
            EC.invisibility_of_element_located((By.XPATH, locator))
        )
        return True

    @staticmethod
    def wait_for_element_to_disappear(driver, locator, timeout=10):
        """Wait until element disappears from DOM or becomes invisible"""
        WebDriverWait(driver, timeout).until_not(
            EC.presence_of_element_located((By.XPATH, locator))
        )
        return True

    @staticmethod
    def wait_for_number_of_windows(driver, number_of_windows, timeout=10):
        """Wait until the number of browser windows equals the given number"""
        WebDriverWait(driver, timeout).until(
            EC.number_of_windows_to_be(number_of_windows)
        )
        return True

    @staticmethod
    def wait_for_frame_and_switch(driver, locator, timeout=10):
        """Wait for frame to be available and switch to it"""
        WebDriverWait(driver, timeout).until(
            EC.frame_to_be_available_and_switch_to_it((By.XPATH, locator))
        )
        return True

    @staticmethod
    def wait_for_url_contains(driver, substring, timeout=10):
        """Wait until the current URL contains the specified substring"""
        WebDriverWait(driver, timeout).until(
            EC.url_contains(substring)
        )
        return True

    @staticmethod
    def wait_for_url_to_be(driver, expected_url, timeout=10):
        """Wait until the current URL is exactly the expected URL"""
        WebDriverWait(driver, timeout).until(
            EC.url_to_be(expected_url)
        )
        return True