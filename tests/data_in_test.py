from selenium.webdriver.common.by import By
# from ..base.base_page import BasePage
# import allure
# from selenium import webdriver
# from selenium.webdriver.edge.service import Service as EdgeService
# from webdriver_manager.microsoft import EdgeChromiumDriverManager
# from selenium.webdriver.edge.options import Options as EdgeOptions
# from selenium.webdriver.remote.webdriver import WebDriver
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.common.exceptions import TimeoutException, NoSuchElementException
from pages.login_page import LoginPage
from base.base_page import BasePage

class DateIn:

    def with_hand_use(self):
        LoginPage.login_admin(self)
        BasePage.click(By.XPATH, '//*[@id="root"]/div/div[2]/div[2]/div/div[2]/div/div[1]/div[1]')
        BasePage.send_keys(self, locator='//*[@id="name"]', text="梅川苦茶")
        BasePage.send_keys(self, locator='//*[@id="phone"]', text="11188888888")
