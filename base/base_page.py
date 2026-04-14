from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import allure

# ========================基础操作==============================
class BasePage:
    def __init__(self, driver: WebDriver, base_url: str = ""):
        self.driver = driver
        self.base_url = base_url
        self.timeout = 10
        self.poll_frequency = 0.5

    def find_element(self, locator, timeout):  # 定位元素
        timeout = timeout or self.timeout
        try:
            return WebDriverWait(self.driver, timeout, self.poll_frequency).until(EC.presence_of_element_located(locator))
        except TimeoutException:
            self._attach_screenshot(f"元素定位失败: {locator}")
            raise NoSuchElementException(f"找不到元素: {locator}")

    def find_elements(self, locator):  # 查找多个元素
        return self.driver.find_elements(*locator)

    def wait_clickable(self, locator, timeout):  # 可点击
        timeout = timeout or self.timeout
        return WebDriverWait(self.driver, timeout, self.poll_frequency).until(EC.presence_of_element_located(locator))

    # ============操作=============
    @allure.step("打开页面:{url}")
    def open(self, url: str = ""):
        full_url = f"{self.base_url}{url}"
        self.driver.get(full_url)
        return self

    @allure.step("点击元素：{locator}")
    def click(self, locator):
        self.wait_clickable(locator, timeout= '3').click()
        return self

    @allure.step("输入文本:{text}")
    def send_keys(self, locator, text, clear_first=True):
        element = self.find_element(locator, timeout= '5')
        if clear_first:
            element.clear()
        element.send_keys(text)
        return self

    @allure.step("上传文件:{file_path}")
    def upload_file(self, locator, file_path, clear_first=False):
        element = self.find_element(locator, timeout='5')
        # 对于文件上传，通常不需要先清空内容
        element.send_keys(file_path)
        return self            

    @allure.step("后退")
    def back(self):
        self.driver.back()
        return self

    @allure.step("前进")
    def forward(self):
        self.driver.forward()
        return self

    def _attach_screenshot(self, param):
        pass
