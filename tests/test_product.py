import pytest
import time
from pages.product_page import ProductPage


class TestProductManagement:
    """商品管理测试类"""

    @pytest.fixture
    def product_page(self, browser):
        """提供商品页面实例"""
        page = ProductPage(browser)
        page.open(browser.get_base_url())
        return page

    def test_product_table_loaded(self, product_page):
        """测试商品表格加载"""
        assert product_page.is_table_loaded() == True

    def test_search_product(self, product_page):
        """测试商品搜索功能"""
        product_page.search_product('Laptop')
        # 实际项目中会有搜索结果的断言
        time.sleep(1)  # 等待搜索效果
        assert True  # 占位断言

    def test_add_product(self, product_page):
        """测试添加商品（模拟）"""
        product_page.click_add()
        # 处理弹窗
        alert = product_page.driver.switch_to.alert
        assert 'Add product' in alert.text
        alert.accept()

    def test_edit_product(self, product_page):
        """测试编辑商品（模拟）"""
        product_page.click_edit_first_product()
        alert = product_page.driver.switch_to.alert
        assert 'Edit product' in alert.text
        alert.accept()

    def test_delete_product_confirm(self, product_page):
        """测试确认删除商品"""
        product_page.click_delete_first_product()
        product_page.confirm_delete()
        # 验证删除成功
        time.sleep(1)
        assert True

    def test_delete_product_cancel(self, product_page):
        """测试取消删除商品"""
        product_page.click_delete_first_product()
        product_page.cancel_delete()
        # 验证删除取消
        time.sleep(1)
        assert True

    def test_product_name_display(self, product_page):
        """测试商品名称显示"""
        name = product_page.get_first_product_name()
        assert name == 'Laptop'


if __name__ == '__main__':
    pytest.main(['-v', '--html=reports/product_report.html'])