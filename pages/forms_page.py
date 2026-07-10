from pathlib import Path

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from pages.base_page import BasePage

class FormsPage(BasePage):
    PRACTICE_FORM_LINK = (By.LINK_TEXT, "Practice Form")
    NAME_FIELD = (By.ID, "firstName")
    LAST_NAME_FIELD = (By.ID, "lastName")
    EMAIL_FIELD = (By.ID, "userEmail")
    GENDER_MALE_RADIO = (By.ID, "gender-radio-1")
    GENDER_FEMALE_RADIO = (By.ID, "gender-radio-2")
    GENDER_OTHER_RADIO = (By.ID, "gender-radio-3")
    PHONE_FIELD = (By.ID, "userNumber")
    BIRTH_DATE_FIELD = (By.ID, "dateOfBirthInput")
    SUBJECTS_FIELD = (By.ID, "subjectsInput")
    HOBBIES_SPORTS_CHECKBOX = (By.ID, "hobbies-checkbox-1")
    HOBBIES_READING_CHECKBOX = (By.ID, "hobbies-checkbox-2")
    HOBBIES_MUSIC_CHECKBOX = (By.ID, "hobbies-checkbox-3")
    CURRENT_ADDRESS_FIELD = (By.ID, "currentAddress")
    STATE_DROPDOWN = (By.ID, "state")
    CITY_DROPDOWN = (By.ID, "city")
    SUBMIT_BUTTON = (By.ID, "submit")
    STATE_OPTION = (By.XPATH, "//div[contains(@class, 'css-11unzgr') and text()='{}']")
    CITY_OPTION = (By.XPATH, "//div[contains(@class, 'css-11unzgr') and text()='{}']")
    STATE_INPUT = (By.XPATH, "//div[@id='state']//input")
    CITY_INPUT = (By.XPATH, "//div[@id='city']//input")
    ELEMENT_DROPDOWN = (By.XPATH, "//span[@aria-live='polite']")
    UPLOAD_INPUT = (By.ID, "uploadPicture")
    TITLE_POPUP_TEXT = (By.XPATH, "//div[@class='modal-title h4']")
    CLOSE_POPUP_BUTTON = (By.ID, "closeLargeModal")


    def __init__(self, driver, base_url, timeout=10):
        super().__init__(driver, base_url, timeout)
        self.url = f"{self.base_url}/forms"

    def open_practice_form(self):
        self.click(self.PRACTICE_FORM_LINK)

    def fill_name(self, name):
        self.fill(self.NAME_FIELD, name)

    def fill_last_name(self, last_name):
        self.fill(self.LAST_NAME_FIELD, last_name)

    def fill_email(self, email):
        self.fill(self.EMAIL_FIELD, email)

    def select_gender(self, gender):
        gender = gender.lower()
        if gender == "male":
            self.click(self.GENDER_MALE_RADIO)
        elif gender == "female":
            self.click(self.GENDER_FEMALE_RADIO)
        elif gender == "other":
            self.click(self.GENDER_OTHER_RADIO)
        
    def fill_phone(self, phone):
        self.fill(self.PHONE_FIELD, phone)

    def fill_birth_date(self, birth_date):
        element = self.find(self.BIRTH_DATE_FIELD)
        element.click()
        element.send_keys(Keys.CONTROL, "a")
        element.send_keys(birth_date)
        element.send_keys(Keys.ENTER)

    def fill_subjects(self, number):
        self.click(self.SUBJECTS_FIELD)  # Clicar no campo para ativar o input
        self.fill(self.SUBJECTS_FIELD, 'a')
        for _ in range(number):
            self.find(self.SUBJECTS_FIELD).send_keys(Keys.ARROW_DOWN)
        self.find(self.SUBJECTS_FIELD).send_keys(Keys.ENTER)

    def select_hobbies(self, hobbies):
        hobbies = [hobby.lower() for hobby in hobbies]
        if "sports" in hobbies:
            self.click(self.HOBBIES_SPORTS_CHECKBOX)
        if "reading" in hobbies:
            self.click(self.HOBBIES_READING_CHECKBOX)
        if "music" in hobbies:
            self.click(self.HOBBIES_MUSIC_CHECKBOX)

    def fill_current_address(self, address):
        self.fill(self.CURRENT_ADDRESS_FIELD, address)

    def select_state(self, number):
        self.click(self.STATE_INPUT)
        self.fill(self.STATE_INPUT, 'a')
        for _ in range(number):
            self.find(self.STATE_INPUT).send_keys(Keys.ARROW_DOWN)
        
        self.find(self.STATE_INPUT).send_keys(Keys.ENTER)

    def select_city(self, number):
        self.click(self.CITY_INPUT)
        self.fill(self.CITY_INPUT, 'a')
        for _ in range(number):
            self.find(self.CITY_INPUT).send_keys(Keys.ARROW_DOWN)
        self.find(self.CITY_INPUT).send_keys(Keys.ENTER)

    def submit_form(self):
        self.click(self.SUBMIT_BUTTON)

    
    
    def close_popup(self):
        self.find((By.XPATH, "//body"  )).send_keys(Keys.ESCAPE)  # Pressiona a tecla ESC para fechar o pop-up

    def upload_file(self, file_path):
        absolute_path = Path(file_path).resolve()
        if not absolute_path.is_file():
            raise FileNotFoundError(f"Arquivo não encontrado: {absolute_path}")

        self.find(self.UPLOAD_INPUT).send_keys(str(absolute_path))

    def get_title_popup(self):
        return self.text_of(self.TITLE_POPUP_TEXT)
    
    
