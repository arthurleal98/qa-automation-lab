from selenium import webdriver


def create_webdriver(settings):
    if settings.browser == "firefox":
        options = webdriver.FirefoxOptions()
        if settings.headless:
            options.add_argument("-headless")
        driver = webdriver.Firefox(options=options)
    elif settings.browser == "edge":
        options = webdriver.EdgeOptions()
        if settings.headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
        driver = webdriver.Edge(options=options)
    else:
        options = webdriver.ChromeOptions()
        if settings.headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
        driver = webdriver.Chrome(options=options)

    driver.set_page_load_timeout(settings.page_load_timeout)
    if not settings.headless:
        driver.maximize_window()
    return driver
