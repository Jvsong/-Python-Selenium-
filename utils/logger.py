import logging
import os
from datetime import datetime


class TestLogger:
    """测试日志记录器"""

    def __init__(self, log_dir='logs', log_level=logging.INFO):
        self.log_dir = log_dir
        self.setup_logging(log_level)

    def setup_logging(self, log_level):
        """配置日志系统"""
        os.makedirs(self.log_dir, exist_ok=True)

        # 创建日志文件名（带时间戳）
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        log_file = os.path.join(self.log_dir, f'test_{timestamp}.log')

        # 配置根日志记录器
        logger = logging.getLogger()
        logger.setLevel(log_level)

        # 清除现有处理器
        logger.handlers.clear()

        # 文件处理器
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setLevel(log_level)
        file_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        file_handler.setFormatter(file_formatter)

        # 控制台处理器
        console_handler = logging.StreamHandler()
        console_handler.setLevel(log_level)
        console_formatter = logging.Formatter(
            '%(levelname)s: %(message)s'
        )
        console_handler.setFormatter(console_formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

        self.logger = logger
        self.log_file = log_file

    def info(self, message):
        """记录信息级别日志"""
        self.logger.info(message)

    def error(self, message):
        """记录错误级别日志"""
        self.logger.error(message)

    def warning(self, message):
        """记录警告级别日志"""
        self.logger.warning(message)

    def debug(self, message):
        """记录调试级别日志"""
        self.logger.debug(message)

    def log_test_start(self, test_name):
        """记录测试开始"""
        self.info(f"=== Starting test: {test_name} ===")

    def log_test_end(self, test_name, status, duration=None):
        """记录测试结束"""
        msg = f"=== Test {test_name} {status.upper()}"
        if duration:
            msg += f" (Duration: {duration:.2f}s)"
        msg += " ==="
        self.info(msg)

    def log_step(self, step_description):
        """记录测试步骤"""
        self.info(f"Step: {step_description}")

    def log_assertion(self, assertion_description, result):
        """记录断言结果"""
        status = "PASS" if result else "FAIL"
        self.info(f"Assertion: {assertion_description} - {status}")

    def log_screenshot(self, screenshot_path):
        """记录截屏信息"""
        self.info(f"Screenshot saved: {screenshot_path}")

    def get_log_file(self):
        """获取日志文件路径"""
        return self.log_file


# 全局日志记录器实例
logger = TestLogger()