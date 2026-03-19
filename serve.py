#!/usr/bin/env python3
"""
启动本地HTTP服务器，用于提供测试网站
"""

import http.server
import socketserver
import os
import sys
import threading
import time


class TestSiteHandler(http.server.SimpleHTTPRequestHandler):
    """自定义HTTP请求处理器"""

    def __init__(self, *args, **kwargs):
        # 设置服务目录为test_site
        self.directory = os.path.join(os.path.dirname(__file__), 'test_site')
        super().__init__(*args, directory=self.directory, **kwargs)

    def log_message(self, format, *args):
        """自定义日志格式"""
        sys.stderr.write(f"[HTTP Server] {format % args}\n")


def start_server(port=8000):
    """启动HTTP服务器"""
    handler = TestSiteHandler

    # 允许地址重用
    socketserver.TCPServer.allow_reuse_address = True

    try:
        with socketserver.TCPServer(("", port), handler) as httpd:
            print(f"[OK] 测试网站服务器启动在 http://localhost:{port}")
            print(f"[DIR] 服务目录: {os.path.abspath('test_site')}")
            print("[PAGES] 可用页面:")
            print("  - /index.html         登录页面")
            print("  - /dashboard.html     仪表盘")
            print("  - /product.html       商品管理")
            print("  - /order.html         订单管理")
            print("  - /user.html          用户管理")
            print("  - /permission.html    权限管理")
            print("\n[STOP] 按 Ctrl+C 停止服务器")
            print("=" * 50)

            httpd.serve_forever()
    except OSError as e:
        if e.errno == 10048:  # 端口被占用
            print(f"[ERROR] 端口 {port} 已被占用，请使用其他端口")
            print("尝试使用: python serve.py --port 8080")
            sys.exit(1)
        else:
            raise
    except KeyboardInterrupt:
        print("\n[STOP] 服务器停止")
        sys.exit(0)


def check_port_available(port):
    """检查端口是否可用"""
    import socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.bind(('', port))
            return True
        except OSError:
            return False


def main():
    """主函数"""
    import argparse

    parser = argparse.ArgumentParser(description='启动测试网站HTTP服务器')
    parser.add_argument('--port', '-p', type=int, default=8000,
                        help='服务器端口 (默认: 8000)')
    parser.add_argument('--check', '-c', action='store_true',
                        help='仅检查端口是否可用')

    args = parser.parse_args()

    # 设置控制台编码为UTF-8
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        # Python <3.7 不支持 reconfigure
        pass

    if args.check:
        if check_port_available(args.port):
            print(f"[OK] 端口 {args.port} 可用")
            sys.exit(0)
        else:
            print(f"[ERROR] 端口 {args.port} 已被占用")
            sys.exit(1)

    # 检查test_site目录
    test_site_dir = os.path.join(os.path.dirname(__file__), 'test_site')
    if not os.path.exists(test_site_dir):
        print(f"[ERROR] 测试网站目录不存在: {test_site_dir}")
        print("请确保test_site目录存在并包含HTML文件")
        sys.exit(1)

    # 启动服务器
    start_server(args.port)


if __name__ == '__main__':
    main()