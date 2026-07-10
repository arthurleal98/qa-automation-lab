from urllib.parse import urljoin

from selenium.webdriver import Keys
from selenium.webdriver.support import expected_conditions as conditions
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By


class BasePage:
    def __init__(self, driver, base_url, timeout=10):
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.wait = WebDriverWait(driver, timeout)

    def open(self, path=""):
        url = urljoin(f"{self.base_url}/", path.lstrip("/"))
        self.driver.get(url)
        return self

    def find(self, locator):
        return self.wait.until(conditions.visibility_of_element_located(locator))

    def find_all(self, locator):
        return self.wait.until(
            conditions.visibility_of_all_elements_located(locator)
        )

    def click(self, locator):
        element = self.wait.until(conditions.element_to_be_clickable(locator))
        element.click()
        return element

    def fill(self, locator, value, clear=True):
        element = self.find(locator)
        

        if clear:
            element.clear()
        element.send_keys(value)
        return element
    
    

    def text_of(self, locator):
        return self.find(locator).text

    def is_visible(self, locator):
        return self.wait.until(conditions.visibility_of_element_located(locator))

    def is_invisible(self, locator):
        return self.wait.until(conditions.invisibility_of_element_located(locator))

    def switch_to_window(self, window_index):
        self.driver.switch_to.window(self.driver.window_handles[window_index])

    def has_a_text_in_body(self, text):
        body = self.find((By.TAG_NAME, "body"))
        return text in body.text
    

    def button_click_by_text(self, text):
        self.click((By.XPATH,f'//button[normalize-space()="{text}"]'))