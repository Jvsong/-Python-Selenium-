from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class UserPage:
    """用户管理页面对象"""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # 元素定位器
    SEARCH_INPUT = (By.ID, 'search')
    ADD_BUTTON = (By.CLASS_NAME, 'add-btn')
    EDIT_BUTTON = (By.CLASS_NAME, 'edit-btn')
    DELETE_BUTTON = (By.CLASS_NAME, 'delete-btn')
    CHANGE_PWD_BUTTON = (By.CLASS_NAME, 'change-pwd-btn')
    USER_TABLE = (By.TAG_NAME, 'table')
    FIRST_USERNAME = (By.XPATH, '//table/tbody/tr[1]/td[2]')

    def open(self, base_url):
        """打开用户管理页面"""
        self.driver.get(f"{base_url}/user.html")
        return self

    def search_user(self, keyword):
        """搜索用户"""
        elem = self.wait.until(EC.presence_of_element_located(self.SEARCH_INPUT))
        elem.clear()
        elem.send_keys(keyword)
        return self

    def click_add(self):
        """点击添加用户按钮"""
        elem = self.wait.until(EC.element_to_be_clickable(self.ADD_BUTTON))
        elem.click()
        return self

    def click_edit_first_user(self):
        """编辑第一个用户"""
        elem = self.wait.until(EC.element_to_be_clickable(self.EDIT_BUTTON))
        elem.click()
        return self

    def click_delete_first_user(self):
        """删除第一个用户"""
        elem = self.wait.until(EC.element_to_be_clickable(self.DELETE_BUTTON))
        elem.click()
        return self

    def click_change_password_first_user(self):
        """修改第一个用户密码"""
        elem = self.wait.until(EC.element_to_be_clickable(self.CHANGE_PWD_BUTTON))
        elem.click()
        return self

    def get_first_username(self):
        """获取第一个用户名"""
        elem = self.wait.until(EC.presence_of_element_located(self.FIRST_USERNAME))
        return elem.text

    def is_table_loaded(self):
        """检查用户表格是否加载"""
        try:
            elem = self.wait.until(EC.presence_of_element_located(self.USER_TABLE))
            return elem.is_displayed()
        except:
            return False

    def confirm_delete(self):
        """确认删除对话框"""
        alert = self.driver.switch_to.alert
        alert.accept()
        return self

    def cancel_delete(self):
        """取消删除对话框"""
        alert = self.driver.switch_to.alert
        alert.dismiss()
        return self