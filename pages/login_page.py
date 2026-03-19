from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    """登录页面对象"""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # 元素定位器
    USERNAME_INPUT = (By.ID, 'username')
    PASSWORD_INPUT = (By.ID, 'password')
    LOGIN_BUTTON = (By.XPATH, '//button[@type="submit"]')
    ERROR_MESSAGE = (By.ID, 'errorMessage')
    SUCCESS_MESSAGE = (By.ID, 'successMessage')
    DASHBOARD_LINK = (By.LINK_TEXT, 'Go to Dashboard (模拟)')

    def open(self, base_url):
        """打开登录页面"""
        self.driver.get(f"{base_url}/index.html")
        return self

    def enter_username(self, username):
        """输入用户名"""
        elem = self.wait.until(EC.presence_of_element_located(self.USERNAME_INPUT))
        elem.clear()
        elem.send_keys(username)
        return self

    def enter_password(self, password):
        """输入密码"""
        elem = self.wait.until(EC.presence_of_element_located(self.PASSWORD_INPUT))
        elem.clear()
        elem.send_keys(password)
        return self

    def click_login(self):
        """点击登录按钮"""
        elem = self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON))
        elem.click()
        return self

    def get_error_message(self):
        """获取错误提示信息"""
        try:
            elem = self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE))
            return elem.text
        except:
            return None

    def get_success_message(self):
        """获取成功提示信息"""
        try:
            elem = self.wait.until(EC.visibility_of_element_located(self.SUCCESS_MESSAGE))
            return elem.text
        except:
            return None

    def is_dashboard_visible(self):
        """检查是否跳转到仪表盘（通过链接存在判断）"""
        try:
            elem = self.wait.until(EC.presence_of_element_located(self.DASHBOARD_LINK))
            return elem.is_displayed()
        except:
            return False

    def login(self, username, password):
        """执行完整登录流程"""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
        return self

    def is_login_button_enabled(self):
        """检查登录按钮是否可用"""
        elem = self.wait.until(EC.presence_of_element_located(self.LOGIN_BUTTON))
        return elem.is_enabled()