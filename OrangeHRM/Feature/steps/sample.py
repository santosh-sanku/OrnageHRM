# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
#
# class Automation:
#     def __init__(self):
#         service = Service(ChromeDriverManager().install())
#         self.driver = webdriver.Chrome(service=service)
#         self.url = "https://testautomationpractice.blogspot.com/stagging"
#
#     def open_webpage(self):
#         """Open the webpage and assert the title."""
#         self.driver.get(self.url)
#
#         try:
#             WebDriverWait(self.driver, 10).until(
#                 EC.title_contains("Automation Testing Practice")
#             )
#             print("Assertion passed - Title matched")
#         except Exception as e:
#             print("Assertion failed:", e)
#         finally:
#             self.driver.quit()
#
#
# if __name__ == "__main__":
#     s = Automation()
#     s.open_webpage()
#
#
#
#
#
#
#


from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from Utilities.config_reader import get_config

class Automation:
    def __init__(self):
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service)

        # Load config for selected environment
        self.config = get_config()

    def open_webpage(self):
        self.driver.get(self.config['url'])
        print(f"Opened URL: {self.config['url']}")
        print(f"Username: {self.config['username']}")
        print(f"Password: {self.config['password']}")
        self.driver.quit()


if __name__ == "__main__":
    s = Automation()
    s.open_webpage()
