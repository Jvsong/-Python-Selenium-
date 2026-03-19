#!/usr/bin/env python3
"""
电商后台自动化测试系统 - 主运行脚本
支持批量执行测试用例，生成测试报告和日志
"""

import argparse
import sys
import os
import subprocess
import time
from datetime import datetime
from utils.logger import TestLogger


def parse_arguments():
    """解析命令行参数"""
    parser = argparse.ArgumentParser(description='运行电商后台自动化测试')
    parser.add_argument('--module', '-m', choices=['all', 'login', 'product', 'order', 'user', 'permission'],
                        default='all', help='选择测试模块 (默认: all)')
    parser.add_argument('--browser', '-b', choices=['chrome', 'firefox', 'edge'],
                        default='chrome', help='浏览器类型 (默认: chrome)')
    parser.add_argument('--headless', action='store_true',
                        help='无头模式运行')
    parser.add_argument('--parallel', '-p', action='store_true',
                        help='并行执行测试')
    parser.add_argument('--report', '-r', choices=['html', 'allure', 'both'],
                        default='html', help='报告类型 (默认: html)')
    parser.add_argument('--log-level', choices=['DEBUG', 'INFO', 'WARNING', 'ERROR'],
                        default='INFO', help='日志级别 (默认: INFO)')
    parser.add_argument('--output-dir', '-o', default='reports',
                        help='报告输出目录 (默认: reports)')
    return parser.parse_args()


def update_config(browser, headless):
    """更新配置文件"""
    import yaml
    config_path = 'config/config.yaml'
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config = yaml.safe_load(f)
    except FileNotFoundError:
        config = {}

    config['browser'] = browser
    config['headless'] = headless

    with open(config_path, 'w', encoding='utf-8') as f:
        yaml.dump(config, f, default_flow_style=False, allow_unicode=True)


def run_tests(module, parallel, report_type, output_dir):
    """运行测试并生成报告"""
    # 创建报告目录
    os.makedirs(output_dir, exist_ok=True)
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

    # 构建pytest命令
    pytest_cmd = ['pytest', '-v']

    # 选择测试模块
    if module != 'all':
        test_path = f'tests/test_{module}.py'
        if not os.path.exists(test_path):
            print(f"错误: 测试模块 {module} 不存在 ({test_path})")
            return False
        pytest_cmd.append(test_path)
    else:
        pytest_cmd.append('tests/')

    # 并行执行
    if parallel:
        pytest_cmd.extend(['-n', 'auto'])

    # 生成HTML报告
    if report_type in ['html', 'both']:
        html_report = os.path.join(output_dir, f'test_report_{timestamp}.html')
        pytest_cmd.extend(['--html', html_report, '--self-contained-html'])

    # 生成Allure报告
    if report_type in ['allure', 'both']:
        allure_results = os.path.join(output_dir, 'allure-results')
        pytest_cmd.extend(['--alluredir', allure_results])

    # 添加自定义标记
    pytest_cmd.extend(['--tb=short', '--capture=sys'])

    # 执行测试
    print(f"执行命令: {' '.join(pytest_cmd)}")
    start_time = time.time()

    try:
        result = subprocess.run(pytest_cmd, check=False)
        exit_code = result.returncode
    except Exception as e:
        print(f"执行测试时出错: {e}")
        exit_code = 1

    end_time = time.time()
    duration = end_time - start_time

    # 生成Allure报告（如果启用）
    if report_type in ['allure', 'both'] and os.path.exists('allure'):
        allure_report_dir = os.path.join(output_dir, f'allure-report_{timestamp}')
        subprocess.run(['allure', 'generate', allure_results, '-o', allure_report_dir, '--clean'])
        print(f"Allure报告生成在: {allure_report_dir}")

    # 输出摘要
    print("\n" + "="*60)
    print("测试执行摘要")
    print("="*60)
    print(f"测试模块: {module}")
    print(f"执行时间: {duration:.2f} 秒")
    print(f"退出代码: {exit_code}")
    print(f"报告目录: {output_dir}")
    print("="*60)

    return exit_code == 0


def main():
    """主函数"""
    args = parse_arguments()

    # 设置控制台编码为UTF-8
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        # Python <3.7 不支持 reconfigure
        pass

    # 初始化日志
    logger = TestLogger(log_level=args.log_level)
    logger.info(f"开始执行测试 - 模块: {args.module}, 浏览器: {args.browser}, 无头模式: {args.headless}")

    # 更新配置文件
    update_config(args.browser, args.headless)

    # 运行测试
    success = run_tests(args.module, args.parallel, args.report, args.output_dir)

    # 记录结果
    if success:
        logger.info("测试执行成功")
        print("\n[OK] 测试执行成功！")
    else:
        logger.error("测试执行失败")
        print("\n[ERROR] 测试执行失败！")

    # 显示日志文件位置
    print(f"📝 详细日志: {logger.get_log_file()}")

    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()