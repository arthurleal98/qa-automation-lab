from pages.base_page import BasePage

from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException


class ElementsPage(BasePage):
    FIRST_NAME_FIELD = (By.ID, 'firstName')
    LAST_NAME_FIELD = (By.ID, 'lastName')
    EMAIL_FIELD = (By.ID, 'userEmail')
    AGE_FIELD = (By.ID, 'age')
    SALARY_FIELD = (By.ID, 'salary')
    DEPARTMENT_FIELD = (By.ID, 'department')
    SUBMIT_BUTTON = (By.ID, 'submit')
    SEARCH_FIELD = (By.ID, 'searchBox')
    def __init__(self, driver, base_url, timeout=10):
        super().__init__(driver, base_url, timeout)
        self.url = f"{self.base_url}/elements"
    

    def open_web_tables_link(self):
        self.click((By.LINK_TEXT, "Web Tables"))


    def fill_first_name(self, name):
        self.fill(self.FIRST_NAME_FIELD, name)

    def fill_last_name(self, name):
        self.fill(self.LAST_NAME_FIELD, name)

    def fill_email(self, email):
        self.fill(self.EMAIL_FIELD, email)

    def fill_age(self, age):
        self.fill(self.AGE_FIELD, str(age))

    def fill_salary(self, salary):
        self.fill(self.SALARY_FIELD, str(salary))

    def fill_department(self, department):
        self.fill(self.DEPARTMENT_FIELD, department)

    def submit_registration(self):
        self.click(self.SUBMIT_BUTTON)

    def set_rows_per_page(self, quantity):
        self.click((By.XPATH, f'//*[normalize-space()="Show {quantity}"]'))

    def set_search_value(self, value):
        search_field = self.find(self.SEARCH_FIELD)
        self.driver.execute_script(
            """
            const input = arguments[0];
            const value = arguments[1];
            const setter = Object.getOwnPropertyDescriptor(
                HTMLInputElement.prototype, 'value'
            ).set;
            setter.call(input, value);
            input.dispatchEvent(new Event('input', { bubbles: true }));
            input.dispatchEvent(new Event('change', { bubbles: true }));
            """,
            search_field,
            value,
        )
        self.wait.until(
            lambda driver: driver.find_element(
                *self.SEARCH_FIELD
            ).get_attribute("value") == value
        )

    def search_unique_record(self, email, action_title):
        current_value = self.find(self.SEARCH_FIELD).get_attribute("value")
        if current_value:
            self.set_search_value("")
            self.find(
                (By.XPATH, '//*[normalize-space()="cierra@example.com"]')
            )

        self.set_search_value(email)

        email_locator = (By.XPATH, f'//*[normalize-space()="{email}"]')
        action_locator = (By.CSS_SELECTOR, f'span[title="{action_title}"]')

        try:
            self.wait.until(
                lambda driver: driver.find_elements(*email_locator)
                and len(driver.find_elements(*action_locator)) == 1
            )
        except TimeoutException as error:
            raise AssertionError(
                f'Não encontrei um único registro para o e-mail {email!r}.'
            ) from error

    def click_edit_by_email(self, email):
        self.search_unique_record(email, "Edit")
        self.click((By.XPATH, '(//span[@title="Edit"])[1]'))

    def click_delete_by_email(self, email):
        self.search_unique_record(email, "Delete")
        self.click((By.XPATH, '(//span[@title="Delete"])[1]'))

    def click_delete_visible_record_by_email(self, email):
        delete_button = (
            By.XPATH,
            f'//*[normalize-space()="{email}"]'
            '/ancestor::*[self::tr or @role="row"][1]'
            '//span[@title="Delete"]',
        )
        self.click(delete_button)

    def is_record_present(self, email):
        record_email = (By.XPATH, f'//*[normalize-space()="{email}"]')
        return bool(self.driver.find_elements(*record_email))

    def is_record_deleted(self, email):
        record_email = (
            By.XPATH,
            f'//*[normalize-space()="{email}"]',
        )
        return self.is_invisible(record_email)

    def clear_search(self):
        self.set_search_value("")
