import os
import pytest
from datetime import datetime
from selenium import webdriver

class  BaseTest:
    def setup_method(self,method):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)
        self.driver.get("https://www.saucedemo.com/")

    def teardown_method(self, method):
        if hasattr(self,'_outcome') and self._outcome.errors:
            self.take_screenshot(method.__name__)
        if self.driver:
            self.driver.quit()
    def take_screenshot(self, test_name):
        screenshot_dir = os.path.join("reports","screenshots")
        os.makedirs(screenshot_dir, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{test_name}_{timestamp}.png"
        filepath =  os.path.join(screenshot_dir,filename)

        self.driver.save_screenshot(filepath)
        print(f"\nScreenshot saved: {filepath}")

