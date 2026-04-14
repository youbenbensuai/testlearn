from selenium.webdriver.common.by import By
from ..base.base_page import BasePage
import allure


class LoginPage(BasePage):
    username_input = (By.XPATH, '//*[@id="account"]/input')
    password_input = (By.XPATH, '//*[@id="password"]/input')
    authcode_input = (By.XPATH, '//*[@id="authCode"]/div/input')
    login_button = (By.XPATH, '//*[@id="root"]/div/div[1]/form/div[5]/div/div/span/button')

    DEFAULT_CREDENTIALS = {
        "username": "admin",
        "password": "123456",
        "authcode": "8888"
    }

    @allure.step("输入用户名:{username}")
    def input_username(self, username):
        self.send_keys(self.username_input, username)
        return self

    @allure.step("输入密码")
    def input_password(self, password):
        self.send_keys(self.password_input, password)
        return self

    @allure.step("输入验证码")
    def input_authcode(self, authcode):
        self.send_keys(self.authcode_input, authcode)
        return self

    @allure.step("点击登录按钮")
    def click_login(self):
        self.click(self.login_button)
        return self

    @allure.step("完整登录:{username}")
    def login(self, username, password, authcode):
        self.input_username(username)
        self.input_password(password)
        self.input_authcode(authcode)
        self.click_login()
        return self

    @allure.step("使用默认账号登录: {username}")
    def login_admin(self, username=None, password=None, authcode=None):
        """使用默认凭据登录，也支持传入参数覆盖"""
        return self.login(
            username or self.DEFAULT_CREDENTIALS["username"],
            password or self.DEFAULT_CREDENTIALS["password"],
            authcode or self.DEFAULT_CREDENTIALS["authcode"]
        )
