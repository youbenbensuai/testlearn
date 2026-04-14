from selenium.webdriver.common.by import By
from pages.login_page import LoginPage
from base.base_page import BasePage
import allure
import unittest

class TextDateIn:

    @allure.step("手动输入上传数据")
    def with_hand_use_test(self):
        LoginPage.login_admin(self)
        BasePage.click(By.XPATH, '//*[@id="root"]/div/div[2]/div[2]/div/div[2]/div/div[1]/div[1]')
        BasePage.send_keys(self, locator='//*[@id="name"]', text="梅川苦茶")
        BasePage.click(By.XPATH, '//li[text()="男"]')  # 性别
        BasePage.click(By.XPATH, '//li[text()="中"]')  # 优先级
        BasePage.click(By.XPATH, '//li[text()="投递简历"]')  # 渠道
        BasePage.click(By.XPATH, '//li[text()="智联招聘"]')  # 来源途径
        BasePage.click(By.XPATH, '//li[text()="智慧农业管理系统"]')  # 产品线
        BasePage.send_keys(self, locator='//*[@id="phone"]', text="11188888888")
        BasePage.click(By.XPATH, '//li[text()="本科"]')  # 学历
        BasePage.click(By.XPATH, '//li[text()="武汉"]')  # 城市
        BasePage.click(By.XPATH, '//li[text()="中能武汉"]')  #  公司
        BasePage.click(By.XPATH, '//*[@id="root"]/div/div[2]/div[2]/div/div[2]/div/div[2]/button')  # 提交

    @allure.step("点击上传简历")
    def offer_update_test(self):
        LoginPage.login_admin(self)
        BasePage.click(By.XPATH, '//*[@id="root"]/div/div[2]/div[2]/div/div[1]/button[1]')
        BasePage.click(By.XPATH, '//li[text()="智慧农业管理系统"]')  # 产品选择
        BasePage.click(By.XPATH, '/html/body/div[2]/div/div[2]/div/div[2]/div[3]/div/span/div/span/button"]')  # 选择文件
        BasePage.upload_file(self, locator='/html/body/div[2]/div/div[2]/div/div[2]/div[3]/div/span/div/span/input', 
                             file_path='D:\setbag\7.Web项目实战\项目\汇智云猎聘系统\简历数据')   #  上传文件
        BasePage.click(By.XPATH, '/html/body/div[2]/div/div[2]/div/div[2]/div[3]/div/button')  #  点击简历上传

    @allure.step('检验')
    def check_test(self):
        LoginPage.login_admin(self)
        BasePage.click(By.XPATH, '//*[@id="root"]/div/div[1]/div/ul/li[1]/div')
        BasePage.click(By.XPATH, '//*[@id="sale$Menu"]/li[2]/div')
        BasePage.click(By.XPATH, '//*[@id="recruitDistribute$Menu"]/li[1]/a')  #  点击进入简历分配页面
        body_text = BasePage.find_elements(self, locator='//a').text  # 找出所有简历姓名
        target_name = '梅川苦茶'
        assert target_name in body_text, f"失败"  #  刚刚加入的姓名在就成功
