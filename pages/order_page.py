from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class OrderPage:
    """订单管理页面对象"""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # 元素定位器
    STATUS_FILTER = (By.ID, 'statusFilter')
    ORDER_SEARCH = (By.ID, 'orderSearch')
    SEARCH_BUTTON = (By.XPATH, '//button[text()="Search"]')
    SHIP_BUTTON = (By.XPATH, '//button[text()="Ship"]')
    ORDER_TABLE = (By.TAG_NAME, 'table')
    FIRST_ORDER_STATUS = (By.XPATH, '//table/tbody/tr[1]/td[5]/span')

    def open(self, base_url):
        """打开订单管理页面"""
        self.driver.get(f"{base_url}/order.html")
        return self

    def filter_by_status(self, status):
        """按状态筛选订单"""
        select_elem = self.wait.until(EC.presence_of_element_located(self.STATUS_FILTER))
        select = Select(select_elem)
        select.select_by_visible_text(status)
        return self

    def search_order(self, order_id):
        """搜索订单"""
        elem = self.wait.until(EC.presence_of_element_located(self.ORDER_SEARCH))
        elem.clear()
        elem.send_keys(order_id)
        return self

    def click_search(self):
        """点击搜索按钮"""
        elem = self.wait.until(EC.element_to_be_clickable(self.SEARCH_BUTTON))
        elem.click()
        return self

    def ship_first_order(self):
        """发货第一个订单"""
        elem = self.wait.until(EC.element_to_be_clickable(self.SHIP_BUTTON))
        elem.click()
        return self

    def get_first_order_status(self):
        """获取第一个订单状态"""
        elem = self.wait.until(EC.presence_of_element_located(self.FIRST_ORDER_STATUS))
        return elem.text

    def is_table_loaded(self):
        """检查订单表格是否加载"""
        try:
            elem = self.wait.until(EC.presence_of_element_located(self.ORDER_TABLE))
            return elem.is_displayed()
        except:
            return False

    def confirm_ship(self):
        """确认发货对话框"""
        alert = self.driver.switch_to.alert
        alert.accept()
        return self

    def perform_search(self, status='', order_id=''):
        """执行完整搜索"""
        if status:
            self.filter_by_status(status)
        if order_id:
            self.search_order(order_id)
        self.click_search()
        return self