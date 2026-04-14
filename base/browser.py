from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.edge.options import Options as EdgeOptions
import allure

class Browser:
    def __init__(self, headless: bool = False, timeout: int = 10):
        self.headless = headless
        self.timeout = timeout
        self.driver = None
        self._start()

    def _start(self):
        options = EdgeOptions()
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
    
        if self.headless:
            options.add_argument("--headless")
            options.add_argument("--window-size=1920,1080")
    
        service = EdgeService(EdgeChromiumDriverManager().install())
        self.driver = webdriver.Edge(service=service)
    
        self.driver.implicitly_wait(self.timeout)
        self.driver.maximize_window()
    
        allure.attach(
            body="Edge浏览器已启动",
            name="浏览器启动状态",
            attachment_type=allure.attachment_type.TEXT
        )

    def open(self, url): #  获取url
        self.driver.get(url)
        return self

    def quit(self):  #  关闭浏览器
        if self.driver:
            self.driver.quit()
            self.driver = None

    def screenshot(self, name: str = "截图"):
        if self.driver:
            allure.attach(
                body=self.driver.get_screenshot_as_png(),
                name=name,
                attachment_type=allure.attachment_type.PNG
            )

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.quit()
