from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class PermissionPage:
    """权限管理页面对象"""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # 元素定位器
    CREATE_ROLE_BUTTON = (By.CLASS_NAME, 'create-btn')
    EDIT_ROLE_BUTTON = (By.XPATH, '//button[text()="Edit"]')
    PERMISSION_CHECKBOXES = (By.NAME, 'permission')
    SAVE_PERMISSIONS_BUTTON = (By.XPATH, '//button[text()="Save Permissions"]')
    TEST_ROLE_SELECT = (By.ID, 'testRole')
    TEST_ACCESS_BUTTON = (By.XPATH, '//button[text()="Test Access"]')
    TEST_RESULT = (By.ID, 'testResult')

    def open(self, base_url):
        """打开权限管理页面"""
        self.driver.get(f"{base_url}/permission.html")
        return self

    def click_create_role(self):
        """点击创建角色按钮"""
        elem = self.wait.until(EC.element_to_be_clickable(self.CREATE_ROLE_BUTTON))
        elem.click()
        return self

    def click_edit_first_role(self):
        """编辑第一个角色"""
        elem = self.wait.until(EC.element_to_be_clickable(self.EDIT_ROLE_BUTTON))
        elem.click()
        return self

    def select_permission(self, permission_name):
        """选择权限复选框"""
        checkboxes = self.wait.until(EC.presence_of_all_elements_located(self.PERMISSION_CHECKBOXES))
        for cb in checkboxes:
            if cb.get_attribute('value') == permission_name:
                if not cb.is_selected():
                    cb.click()
                break
        return self

    def deselect_permission(self, permission_name):
        """取消选择权限复选框"""
        checkboxes = self.wait.until(EC.presence_of_all_elements_located(self.PERMISSION_CHECKBOXES))
        for cb in checkboxes:
            if cb.get_attribute('value') == permission_name:
                if cb.is_selected():
                    cb.click()
                break
        return self

    def click_save_permissions(self):
        """点击保存权限按钮"""
        elem = self.wait.until(EC.element_to_be_clickable(self.SAVE_PERMISSIONS_BUTTON))
        elem.click()
        return self

    def select_test_role(self, role_name):
        """选择测试角色"""
        select_elem = self.wait.until(EC.presence_of_element_located(self.TEST_ROLE_SELECT))
        select = Select(select_elem)
        select.select_by_visible_text(role_name)
        return self

    def click_test_access(self):
        """点击测试访问按钮"""
        elem = self.wait.until(EC.element_to_be_clickable(self.TEST_ACCESS_BUTTON))
        elem.click()
        return self

    def get_test_result(self):
        """获取测试结果"""
        elem = self.wait.until(EC.presence_of_element_located(self.TEST_RESULT))
        return elem.text

    def get_selected_permissions(self):
        """获取已选权限列表"""
        checkboxes = self.wait.until(EC.presence_of_all_elements_located(self.PERMISSION_CHECKBOXES))
        selected = []
        for cb in checkboxes:
            if cb.is_selected():
                selected.append(cb.get_attribute('value'))
        return selected

    def confirm_create_role(self, role_name):
        """确认创建角色对话框"""
        alert = self.driver.switch_to.alert
        alert.send_keys(role_name)
        alert.accept()
        return self