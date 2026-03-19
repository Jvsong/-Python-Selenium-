from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ProductPage:
    """商品管理页面对象"""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # 元素定位器
    SEARCH_INPUT = (By.ID, 'search')
    ADD_BUTTON = (By.CLASS_NAME, 'add-btn')
    EDIT_BUTTON = (By.CLASS_NAME, 'edit-btn')
    DELETE_BUTTON = (By.CLASS_NAME, 'delete-btn')
    PRODUCT_TABLE = (By.TAG_NAME, 'table')
    FIRST_PRODUCT_NAME = (By.XPATH, '//table/tbody/tr[1]/td[2]')

    def open(self, base_url):
        """打开商品管理页面"""
        self.driver.get(f"{base_url}/product.html")
        return self

    def search_product(self, keyword):
        """搜索商品"""
        elem = self.wait.until(EC.presence_of_element_located(self.SEARCH_INPUT))
        elem.clear()
        elem.send_keys(keyword)
        return self

    def click_add(self):
        """点击添加商品按钮"""
        elem = self.wait.until(EC.element_to_be_clickable(self.ADD_BUTTON))
        elem.click()
        return self

    def click_edit_first_product(self):
        """编辑第一个商品"""
        elem = self.wait.until(EC.element_to_be_clickable(self.EDIT_BUTTON))
        elem.click()
        return self

    def click_delete_first_product(self):
        """删除第一个商品"""
        elem = self.wait.until(EC.element_to_be_clickable(self.DELETE_BUTTON))
        elem.click()
        return self

    def get_first_product_name(self):
        """获取第一个商品名称"""
        elem = self.wait.until(EC.presence_of_element_located(self.FIRST_PRODUCT_NAME))
        return elem.text

    def is_table_loaded(self):
        """检查商品表格是否加载"""
        try:
            elem = self.wait.until(EC.presence_of_element_located(self.PRODUCT_TABLE))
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