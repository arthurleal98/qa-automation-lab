from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class HomePage(BasePage):
    HOME_BANNER = (By.CLASS_NAME, "home-banner")
    

    def __init__(self, driver, base_url, timeout=10):
        super().__init__(driver, base_url, timeout)
        self.url = f"{self.base_url}/"

    def is_loaded(self):
        return self.is_visible(self.HOME_BANNER)

    def open_page(self, page_name):
        split_page_name = page_name.split(" ")
        search_text = ''
        if len(split_page_name) > 1:
            # pegar o primeiro elemento e remover qualquer caractere especial, como vírgulas ou pontos
            first_word = split_page_name[0].strip(",.")
            search_text = first_word
        else:
            search_text = split_page_name[0]

        # clicar no link que contenha algum texto do search_text, ignorando maiúsculas e minúsculas
        if search_text:
            locator = (By.XPATH, f"//h5[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), '{search_text.lower()}')]")
            self.click(locator)

        
            


    def element_page_is_visible(self, page_name):
        split_page_name = page_name.split(" ")
        search_text = ''
        if len(split_page_name) > 1:
            # pegar o primeiro elemento e remover qualquer caractere especial, como vírgulas ou pontos
            first_word = split_page_name[0].strip(",.")
            search_text = first_word
        else:
            search_text = split_page_name[0]

        # verificar se o link que contenha algum texto do search_text está visível, ignorando maiúsculas e minúsculas
        if search_text:
            locator = (By.XPATH, f"//h5[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), '{search_text.lower()}')]")
            return self.is_visible(locator)
        return False
        
    def elements_card_is_visible(self):
        # Aguardar até que o card de "Elements" esteja visível
        return self.is_visible(self.ELEMENTS_CARD)