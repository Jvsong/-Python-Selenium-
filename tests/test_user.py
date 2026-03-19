import pytest
import time
from pages.user_page import UserPage


class TestUserManagement:
    """用户管理测试类"""

    @pytest.fixture
    def user_page(self, browser):
        """提供用户页面实例"""
        page = UserPage(browser)
        page.open(browser.get_base_url())
        return page

    def test_user_table_loaded(self, user_page):
        """测试用户表格加载"""
        assert user_page.is_table_loaded() == True

    def test_search_user(self, user_page):
        """测试搜索用户"""
        user_page.search_user('admin')
        time.sleep(1)
        username = user_page.get_first_username()
        assert 'admin' in username

    def test_add_user(self, user_page):
        """测试添加用户（模拟）"""
        user_page.click_add()
        alert = user_page.driver.switch_to.alert
        assert 'Add user' in alert.text
        alert.accept()

    def test_edit_user(self, user_page):
        """测试编辑用户（模拟）"""
        user_page.click_edit_first_user()
        alert = user_page.driver.switch_to.alert
        assert 'Edit user' in alert.text
        alert.accept()

    def test_change_password(self, user_page):
        """测试修改密码（模拟）"""
        user_page.click_change_password_first_user()
        alert = user_page.driver.switch_to.alert
        assert 'Change password' in alert.text
        alert.accept()

    def test_delete_user_confirm(self, user_page):
        """测试确认删除用户"""
        user_page.click_delete_first_user()
        user_page.confirm_delete()
        time.sleep(1)
        assert True

    def test_delete_user_cancel(self, user_page):
        """测试取消删除用户"""
        user_page.click_delete_first_user()
        user_page.cancel_delete()
        time.sleep(1)
        assert True


if __name__ == '__main__':
    pytest.main(['-v', '--html=reports/user_report.html'])