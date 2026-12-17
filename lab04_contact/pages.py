from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, browser, url):
        self.browser = browser
        self.url = url
        self.wait = WebDriverWait(browser, 5)

    def open(self):
        self.browser.get(self.url)

    def type_text(self, locator, value):
        field = self.wait.until(EC.visibility_of_element_located(locator))
        field.clear()
        if value:
            field.send_keys(value)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def text(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text


class ContactPage(BasePage):
    NAME = (By.ID, "name")
    EMAIL = (By.ID, "email")
    MESSAGE = (By.ID, "message")
    SEND = (By.ID, "send")
    SUCCESS = (By.ID, "success")
    ERROR = (By.ID, "error")

    def send(self, name, email, message):
        self.type_text(self.NAME, name)
        self.type_text(self.EMAIL, email)
        self.type_text(self.MESSAGE, message)
        self.click(self.SEND)
