import os
import json
from datetime import datetime
from utils.logger import logger


class ReportUtils:
    """报告工具类"""

    def __init__(self, report_dir='reports'):
        self.report_dir = report_dir
        os.makedirs(report_dir, exist_ok=True)

        self.screenshots_dir = os.path.join(report_dir, 'screenshots')
        os.makedirs(self.screenshots_dir, exist_ok=True)

        self.test_results = []

    def add_test_result(self, test_name, status, duration=None, error_msg=None, screenshot=None):
        """添加测试结果"""
        result = {
            'test_name': test_name,
            'status': status,  # 'passed', 'failed', 'skipped'
            'timestamp': datetime.now().isoformat(),
            'duration': duration,
            'error_message': error_msg,
            'screenshot': screenshot
        }
        self.test_results.append(result)

        # 记录日志
        log_msg = f"Test {test_name}: {status.upper()}"
        if duration:
            log_msg += f" ({duration:.2f}s)"
        if error_msg:
            log_msg += f" - Error: {error_msg}"
        logger.info(log_msg)

    def generate_summary_report(self):
        """生成摘要报告"""
        total = len(self.test_results)
        passed = sum(1 for r in self.test_results if r['status'] == 'passed')
        failed = sum(1 for r in self.test_results if r['status'] == 'failed')
        skipped = total - passed - failed

        summary = {
            'total_tests': total,
            'passed': passed,
            'failed': failed,
            'skipped': skipped,
            'pass_rate': (passed / total * 100) if total > 0 else 0,
            'execution_time': sum(r['duration'] for r in self.test_results if r['duration']),
            'timestamp': datetime.now().isoformat(),
            'test_results': self.test_results
        }

        # 保存JSON报告
        json_file = os.path.join(self.report_dir, f'test_summary_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json')
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(summary, f, indent=2, ensure_ascii=False)

        # 生成文本摘要
        txt_file = os.path.join(self.report_dir, f'test_summary_{datetime.now().strftime("%Y%m%d_%H%M%S")}.txt')
        with open(txt_file, 'w', encoding='utf-8') as f:
            f.write("=" * 60 + "\n")
            f.write("测试执行摘要\n")
            f.write("=" * 60 + "\n")
            f.write(f"总测试数: {total}\n")
            f.write(f"通过: {passed}\n")
            f.write(f"失败: {failed}\n")
            f.write(f"跳过: {skipped}\n")
            f.write(f"通过率: {summary['pass_rate']:.2f}%\n")
            f.write(f"执行时间: {summary['execution_time']:.2f} 秒\n")
            f.write(f"生成时间: {summary['timestamp']}\n")
            f.write("=" * 60 + "\n")

            if failed > 0:
                f.write("\n失败用例:\n")
                for result in self.test_results:
                    if result['status'] == 'failed':
                        f.write(f"- {result['test_name']}: {result['error_message']}\n")
                        if result['screenshot']:
                            f.write(f"  截图: {result['screenshot']}\n")

        logger.info(f"摘要报告生成在: {json_file} 和 {txt_file}")
        return summary

    def take_screenshot(self, driver, test_name):
        """截屏并保存"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        safe_name = test_name.replace('/', '_').replace('\\', '_').replace(':', '_')
        filename = f"{safe_name}_{timestamp}.png"
        filepath = os.path.join(self.screenshots_dir, filename)

        try:
            driver.save_screenshot(filepath)
            logger.log_screenshot(filepath)
            return filepath
        except Exception as e:
            logger.error(f"截屏失败: {e}")
            return None

    def cleanup_old_reports(self, days=7):
        """清理旧报告（保留指定天数内的报告）"""
        try:
            cutoff_time = datetime.now().timestamp() - (days * 24 * 60 * 60)
            for root, dirs, files in os.walk(self.report_dir):
                for file in files:
                    filepath = os.path.join(root, file)
                    if os.path.getmtime(filepath) < cutoff_time:
                        os.remove(filepath)
                        logger.debug(f"删除旧报告: {filepath}")
        except Exception as e:
            logger.error(f"清理旧报告失败: {e}")


# 全局报告工具实例
report_utils = ReportUtils()