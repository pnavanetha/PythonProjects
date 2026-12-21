from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):

    USERNAME = (By.ID, "UserID")
    PASSWORD = (By.ID, "passWord")
    LOGIN_BTN = (By.ID, "btnLoginTej")

    def enter_username(self, username):
        self.enter_text(self.USERNAME, username)

    def enter_password(self, password):
        self.enter_text(self.PASSWORD, password)

    def click_login(self):
        self.click_element(self.LOGIN_BTN)

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()



