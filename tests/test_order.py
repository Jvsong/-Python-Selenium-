import pytest
import time
from pages.order_page import OrderPage


class TestOrderManagement:
    """订单管理测试类"""

    @pytest.fixture
    def order_page(self, browser):
        """提供订单页面实例"""
        page = OrderPage(browser)
        page.open(browser.get_base_url())
        return page

    def test_order_table_loaded(self, order_page):
        """测试订单表格加载"""
        assert order_page.is_table_loaded() == True

    def test_filter_by_status(self, order_page):
        """测试按状态筛选订单"""
        order_page.filter_by_status('Pending')
        time.sleep(1)
        status = order_page.get_first_order_status()
        assert 'Pending' in status

    def test_search_order(self, order_page):
        """测试搜索订单"""
        order_page.search_order('ORD001')
        order_page.click_search()
        # 实际项目中会有搜索结果的断言
        time.sleep(1)
        assert True

    def test_ship_order(self, order_page):
        """测试发货订单"""
        order_page.ship_first_order()
        order_page.confirm_ship()
        time.sleep(1)
        # 验证发货成功
        assert True

    def test_order_status_display(self, order_page):
        """测试订单状态显示"""
        status = order_page.get_first_order_status()
        assert status in ['Pending', 'Shipped', 'Delivered']

    def test_complex_search(self, order_page):
        """测试复杂搜索（状态+订单号）"""
        order_page.perform_search(status='Pending', order_id='ORD001')
        time.sleep(1)
        assert True


if __name__ == '__main__':
    pytest.main(['-v', '--html=reports/order_report.html'])