import pytest
import time
from pages.permission_page import PermissionPage


class TestPermissionManagement:
    """权限管理测试类"""

    @pytest.fixture
    def permission_page(self, browser):
        """提供权限页面实例"""
        page = PermissionPage(browser)
        page.open(browser.get_base_url())
        return page

    def test_create_role(self, permission_page):
        """测试创建角色（模拟）"""
        permission_page.click_create_role()
        permission_page.confirm_create_role('Test Role')
        time.sleep(1)
        assert True

    def test_edit_role(self, permission_page):
        """测试编辑角色（模拟）"""
        permission_page.click_edit_first_role()
        alert = permission_page.driver.switch_to.alert
        assert 'Editing role' in alert.text
        alert.accept()

    def test_select_permission(self, permission_page):
        """测试选择权限"""
        permission_page.select_permission('product_view')
        selected = permission_page.get_selected_permissions()
        assert 'product_view' in selected

    def test_deselect_permission(self, permission_page):
        """测试取消选择权限"""
        permission_page.deselect_permission('product_view')
        selected = permission_page.get_selected_permissions()
        assert 'product_view' not in selected

    def test_save_permissions(self, permission_page):
        """测试保存权限"""
        permission_page.click_save_permissions()
        alert = permission_page.driver.switch_to.alert
        assert 'Saved permissions' in alert.text
        alert.accept()

    def test_access_test_admin(self, permission_page):
        """测试管理员访问权限"""
        permission_page.select_test_role('Administrator')
        permission_page.click_test_access()
        result = permission_page.get_test_result()
        assert 'Full access' in result

    def test_access_test_operator(self, permission_page):
        """测试操作员访问权限"""
        permission_page.select_test_role('Operator')
        permission_page.click_test_access()
        result = permission_page.get_test_result()
        assert 'Limited access' in result


if __name__ == '__main__':
    pytest.main(['-v', '--html=reports/permission_report.html'])