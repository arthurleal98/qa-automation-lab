from pathlib import Path

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from pages.base_page import BasePage

class AlertsPage(BasePage):
    NEW_WINDOWS_BUTTON = (By.LINK_TEXT, "Browser Windows")
    TITLE_NEW_WINDOW = (By.TAG_NAME, "h1")
    
    def __init__(self, driver, base_url, timeout=10):
        super().__init__(driver, base_url, timeout)
        self.url = f"{self.base_url}/alertsWindows"
    
    def click_new_windows_button(self):
        self.click(self.NEW_WINDOWS_BUTTON)
    
    def get_title_new_window(self):
        return self.get_text(self.TITLE_NEW_WINDOW)
    
    def open_browser_windows_link(self):
        self.click(self.NEW_WINDOWS_BUTTON)

    def click_button(self, button_name):
        button_locator = (By.XPATH, f"//button[text()='{button_name}']")
        self.click(button_locator)
