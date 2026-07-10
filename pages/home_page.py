from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class HomePage(BasePage):
    HOME_BANNER = (By.CLASS_NAME, "home-banner")
    ELEMENTS_CARD = (
        By.XPATH,
        "//h5[normalize-space()='Elements']/ancestor::div[contains(@class, 'top-card')]",
    )
    FORMS_CARD = (
        By.XPATH,
        "//h5[normalize-space()='Forms']/ancestor::div[contains(@class, 'top-card')]",
    )
    ALERTS_CARD = (
        By.XPATH,
        "//h5[normalize-space()='Alerts, Frame & Windows']/ancestor::div[contains(@class, 'top-card')]",
    )
    WIDGETS_CARD = (
        By.XPATH,
        "//h5[normalize-space()='Widgets']/ancestor::div[contains(@class, 'top-card')]",
    )
    INTERACTIONS_CARD = (
        By.XPATH,
        "//h5[normalize-space()='Interactions']/ancestor::div[contains(@class, 'top-card')]",
    )
    BOOK_STORE_CARD = (
        By.XPATH,
        "//h5[normalize-space()='Book Store Application']/ancestor::div[contains(@class, 'top-card')]",
    )

    def __init__(self, driver, base_url, timeout=10):
        super().__init__(driver, base_url, timeout)
        self.url = f"{self.base_url}/"

    def is_loaded(self):
        return self.is_visible(self.HOME_BANNER)

    def open_elements_page(self):
        self.click(self.ELEMENTS_CARD)

    def open_forms_page(self):
        self.click(self.FORMS_CARD)

    def open_alerts_frame_windows_page(self):
        self.click(self.ALERTS_CARD)

    def open_widgets_page(self):
        self.click(self.WIDGETS_CARD)

    def open_interactions_page(self):
        self.click(self.INTERACTIONS_CARD)

    def open_book_store_page(self):
        self.click(self.BOOK_STORE_CARD)

    def elements_card_is_visible(self):
        # Aguardar até que o card de "Elements" esteja visível
        return self.is_visible(self.ELEMENTS_CARD)