"""
测试运行脚本
提供便捷的测试执行入口
"""
import sys
import argparse
import subprocess
from pathlib import Path


def run_pytest(args):
    """运行pytest测试"""
    cmd = ['pytest']
    
    # 添加测试目录
    cmd.append('testcases/')
    
    # 添加标记
    if args.mark:
        cmd.extend(['-m', args.mark])
    
    # 添加并发
    if args.workers:
        cmd.extend(['-n', str(args.workers)])
    
    # 添加详细输出
    if args.verbose:
        cmd.append('-v')
    
    # 添加HTML报告
    if args.html:
        cmd.extend(['--html', f'reports/{args.html}', '--self-contained-html'])
    
    # 添加Allure报告
    if args.allure:
        cmd.extend(['--alluredir', 'reports/allure'])
    
    # 添加重试
    if args.reruns:
        cmd.extend(['--reruns', str(args.reruns)])
    
    # 添加环境变量
    import os
    if args.env:
        os.environ['TEST_ENV'] = args.env
    
    # 执行测试
    print(f"执行命令: {' '.join(cmd)}")
    result = subprocess.run(cmd)
    return result.returncode


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='API测试框架运行脚本')
    
    # 测试类型
    parser.add_argument(
        '--smoke',
        action='store_true',
        help='运行冒烟测试'
    )
    parser.add_argument(
        '--regression',
        action='store_true',
        help='运行回归测试'
    )
    parser.add_argument(
        '--full',
        action='store_true',
        help='运行完整测试'
    )
    
    # 测试标记
    parser.add_argument(
        '-m', '--mark',
        type=str,
        help='测试标记'
    )
    
    # 并发设置
    parser.add_argument(
        '-n', '--workers',
        type=int,
        help='并发数'
    )
    
    # 环境设置
    parser.add_argument(
        '-e', '--env',
        type=str,
        choices=['dev', 'test', 'staging', 'prod'],
        help='测试环境'
    )
    
    # 报告设置
    parser.add_argument(
        '--html',
        type=str,
        default='report.html',
        help='HTML报告文件名'
    )
    parser.add_argument(
        '--allure',
        action='store_true',
        help='生成Allure报告'
    )
    
    # 其他设置
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='详细输出'
    )
    parser.add_argument(
        '--reruns',
        type=int,
        default=2,
        help='失败重试次数'
    )
    
    args = parser.parse_args()
    
    # 确定测试标记
    if args.smoke:
        args.mark = 'smoke'
    elif args.regression:
        args.mark = 'regression'
    elif args.full:
        args.mark = None
    
    # 运行测试
    return_code = run_pytest(args)
    
    # 生成Allure报告
    if args.allure:
        print("\n生成Allure报告...")
        subprocess.run(['allure', 'generate', 'reports/allure', '-o', 'reports/allure-report', '--clean'])
        print("Allure报告已生成: reports/allure-report/index.html")
    
    return return_code


if __name__ == '__main__':
    sys.exit(main())
