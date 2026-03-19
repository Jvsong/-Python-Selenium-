import pytest
import time
from pages.login_page import LoginPage


class TestLogin:
    """登录功能测试类"""

    def test_valid_login(self, login_page):
        """测试有效账号密码登录"""
        login_page.login('admin', 'admin123')

        # 验证登录成功提示
        success_msg = login_page.get_success_message()
        assert success_msg is not None
        assert 'successful' in success_msg.lower()

        # 验证页面跳转（等待跳转）
        time.sleep(1)
        assert 'dashboard' in login_page.driver.current_url

    def test_invalid_username(self, login_page):
        """测试无效用户名"""
        login_page.login('wronguser', 'admin123')

        error_msg = login_page.get_error_message()
        assert error_msg is not None
        assert 'invalid' in error_msg.lower()

    def test_invalid_password(self, login_page):
        """测试无效密码"""
        login_page.login('admin', 'wrongpassword')

        error_msg = login_page.get_error_message()
        assert error_msg is not None
        assert 'invalid' in error_msg.lower()

    def test_empty_username(self, login_page):
        """测试空用户名"""
        login_page.login('', 'admin123')

        error_msg = login_page.get_error_message()
        assert error_msg is not None
        assert 'required' in error_msg.lower()

    def test_empty_password(self, login_page):
        """测试空密码"""
        login_page.login('admin', '')

        error_msg = login_page.get_error_message()
        assert error_msg is not None
        assert 'required' in error_msg.lower()

    def test_empty_both(self, login_page):
        """测试用户名和密码都为空"""
        login_page.login('', '')

        error_msg = login_page.get_error_message()
        assert error_msg is not None
        assert 'required' in error_msg.lower()

    def test_login_button_enabled(self, login_page):
        """测试登录按钮默认可用"""
        assert login_page.is_login_button_enabled() == True

    def test_login_with_special_chars(self, login_page):
        """测试特殊字符用户名"""
        login_page.login('admin@#$', 'admin123')

        error_msg = login_page.get_error_message()
        assert error_msg is not None

    @pytest.mark.slow
    def test_multiple_failed_attempts(self, login_page):
        """测试多次失败登录"""
        for _ in range(3):
            login_page.login('wrong', 'wrong')
            error_msg = login_page.get_error_message()
            assert error_msg is not None
            # 清空输入框
            login_page.enter_username('')
            login_page.enter_password('')


if __name__ == '__main__':
    pytest.main(['-v', '--html=reports/login_report.html'])