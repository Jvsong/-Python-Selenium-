import pytest
import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils.browser_manager import BrowserManager


@pytest.fixture(scope="function")
def browser():
    """提供WebDriver实例，每个测试函数结束后退出"""
    bm = BrowserManager()
    driver = bm.get_driver()
    # 添加get_base_url方法到driver
    driver.get_base_url = lambda: bm.get_base_url()
    yield driver
    bm.quit_driver()


@pytest.fixture(scope="function")
def login_page(browser):
    """提供登录页面实例"""
    from pages.login_page import LoginPage
    page = LoginPage(browser)
    page.open(browser.get_base_url())
    return page


@pytest.fixture(scope="session")
def config():
    """提供配置信息"""
    import yaml
    config_path = os.path.join(os.path.dirname(__file__), '../config/config.yaml')
    with open(config_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)


def pytest_configure(config):
    """pytest配置钩子，设置测试报告"""
    config.option.htmlpath = './reports/test_report.html'
    config.option.self_contained_html = True


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """处理测试报告，失败时截屏"""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        # 获取driver实例
        driver = None
        for fixture_name in item.fixturenames:
            if 'browser' in fixture_name:
                driver = item.funcargs.get(fixture_name)
                break

        if driver:
            from utils.report_utils import report_utils
            test_name = item.nodeid.replace("::", "_")
            screenshot_path = report_utils.take_screenshot(driver, test_name)
            if screenshot_path:
                # 将截图路径添加到报告中
                if hasattr(report, 'extra'):
                    from pytest_html import extras
                    report.extra.append(extras.png(screenshot_path))


def pytest_sessionfinish(session, exitstatus):
    """测试会话结束时生成摘要报告"""
    from utils.report_utils import report_utils
    report_utils.generate_summary_report()
    report_utils.cleanup_old_reports(days=7)