import yaml
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager


class BrowserManager:
    """浏览器管理类，负责初始化WebDriver"""

    def __init__(self, config_path='config/config.yaml'):
        self.config = self._load_config(config_path)
        self.driver = None

    def _load_config(self, config_path):
        """加载配置文件"""
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                return yaml.safe_load(f)
        except FileNotFoundError:
            print(f"Config file {config_path} not found, using default config.")
            return {
                'browser': 'chrome',
                'headless': False,
                'timeout': 10,
                'base_url': 'http://localhost:8000'
            }

    def get_driver(self):
        """获取WebDriver实例"""
        if self.driver:
            return self.driver

        browser = self.config.get('browser', 'chrome').lower()
        headless = self.config.get('headless', False)

        if browser == 'chrome':
            options = webdriver.ChromeOptions()
            if headless:
                options.add_argument('--headless')
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            # 使用webdriver-manager自动管理驱动
            service = ChromeService(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=options)

        elif browser == 'firefox':
            options = webdriver.FirefoxOptions()
            if headless:
                options.add_argument('--headless')
            service = FirefoxService(GeckoDriverManager().install())
            self.driver = webdriver.Firefox(service=service, options=options)

        elif browser == 'edge':
            options = webdriver.EdgeOptions()
            if headless:
                options.add_argument('--headless')
            service = EdgeService(EdgeChromiumDriverManager().install())
            self.driver = webdriver.Edge(service=service, options=options)

        else:
            raise ValueError(f"Unsupported browser: {browser}")

        # 设置隐式等待
        timeout = self.config.get('timeout', 10)
        self.driver.implicitly_wait(timeout)
        self.driver.maximize_window()

        return self.driver

    def quit_driver(self):
        """退出WebDriver"""
        if self.driver:
            self.driver.quit()
            self.driver = None

    def take_screenshot(self, filename):
        """截屏并保存到reports/screenshots目录"""
        if not self.driver:
            return None

        screenshots_dir = 'reports/screenshots'
        os.makedirs(screenshots_dir, exist_ok=True)

        filepath = os.path.join(screenshots_dir, filename)
        self.driver.save_screenshot(filepath)
        return filepath

    def get_base_url(self):
        """获取基础URL"""
        return self.config.get('base_url', 'http://localhost:8000')