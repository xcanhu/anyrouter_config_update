#!/usr/bin/env python3
"""
配置文件更新工具
用于替换 ANTHROPIC_BASE_URL 和 ANTHROPIC_AUTH_TOKEN
"""

import json
import argparse
import sys
from pathlib import Path


def load_config(config_path):
    """加载配置文件"""
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"错误: 配置文件 '{config_path}' 不存在")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"错误: 配置文件格式不正确 - {e}")
        sys.exit(1)


def save_config(config_path, config_data):
    """保存配置文件"""
    try:
        with open(config_path, 'w', encoding='utf-8') as f:
            json.dump(config_data, f, indent=2, ensure_ascii=False)
        print(f"✓ 配置文件已成功更新: {config_path}")
    except Exception as e:
        print(f"错误: 无法保存配置文件 - {e}")
        sys.exit(1)


def update_config(config_path, base_url=None, auth_token=None, backup=True):
    """
    更新配置文件中的 ANTHROPIC_BASE_URL 和 ANTHROPIC_AUTH_TOKEN
    
    Args:
        config_path: 配置文件路径
        base_url: 新的 BASE_URL (可选)
        auth_token: 新的 AUTH_TOKEN (可选)
        backup: 是否备份原文件
    """
    config_path = Path(config_path)
    
    # 加载配置
    config = load_config(config_path)
    
    # 检查配置结构
    if 'env' not in config:
        print("错误: 配置文件中没有 'env' 字段")
        sys.exit(1)
    
    # 备份原文件
    if backup:
        backup_path = config_path.with_suffix(config_path.suffix + '.bak')
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                content = f.read()
            with open(backup_path, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"✓ 已创建备份文件: {backup_path}")
        except Exception as e:
            print(f"警告: 无法创建备份文件 - {e}")
    
    # 显示当前值
    print("\n当前配置:")
    print(f"  ANTHROPIC_BASE_URL: {config['env'].get('ANTHROPIC_BASE_URL', '(未设置)')}")
    print(f"  ANTHROPIC_AUTH_TOKEN: {config['env'].get('ANTHROPIC_AUTH_TOKEN', '(未设置)')}")
    
    # 更新配置
    updated = False
    if base_url is not None:
        config['env']['ANTHROPIC_BASE_URL'] = base_url
        updated = True
        print(f"\n→ 更新 ANTHROPIC_BASE_URL: {base_url}")
    
    if auth_token is not None:
        config['env']['ANTHROPIC_AUTH_TOKEN'] = auth_token
        updated = True
        print(f"→ 更新 ANTHROPIC_AUTH_TOKEN: {auth_token[:20]}..." if len(auth_token) > 20 else f"→ 更新 ANTHROPIC_AUTH_TOKEN: {auth_token}")
    
    if not updated:
        print("\n提示: 没有提供要更新的值")
        return
    
    # 保存配置
    save_config(config_path, config)


def interactive_update(config_path):
    """交互式更新配置"""
    config_path = Path(config_path)
    
    # 加载配置
    config = load_config(config_path)
    
    if 'env' not in config:
        print("错误: 配置文件中没有 'env' 字段")
        sys.exit(1)
    
    print("\n=== 配置文件更新工具 ===")
    print(f"配置文件: {config_path}\n")
    
    # 显示当前值
    current_base_url = config['env'].get('ANTHROPIC_BASE_URL', '')
    current_auth_token = config['env'].get('ANTHROPIC_AUTH_TOKEN', '')
    
    print("当前配置:")
    print(f"  ANTHROPIC_BASE_URL: {current_base_url}")
    print(f"  ANTHROPIC_AUTH_TOKEN: {current_auth_token}\n")
    
    # 获取新值
    print("请输入新值 (直接按回车保持不变):\n")
    
    new_base_url = input(f"ANTHROPIC_BASE_URL [{current_base_url}]: ").strip()
    if not new_base_url:
        new_base_url = None
    
    new_auth_token = input(f"ANTHROPIC_AUTH_TOKEN [{current_auth_token}]: ").strip()
    if not new_auth_token:
        new_auth_token = None
    
    # 确认更新
    if new_base_url or new_auth_token:
        print("\n将要进行以下更新:")
        if new_base_url:
            print(f"  ANTHROPIC_BASE_URL: {current_base_url} → {new_base_url}")
        if new_auth_token:
            print(f"  ANTHROPIC_AUTH_TOKEN: {current_auth_token} → {new_auth_token}")
        
        confirm = input("\n确认更新? (y/n): ").strip().lower()
        if confirm == 'y':
            update_config(config_path, new_base_url, new_auth_token)
        else:
            print("已取消更新")
    else:
        print("\n没有进行任何更改")


def main():
    parser = argparse.ArgumentParser(
        description='更新配置文件中的 ANTHROPIC_BASE_URL 和 ANTHROPIC_AUTH_TOKEN',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 交互式更新
  python config_updater.py config.json
  
  # 只更新 BASE_URL
  python config_updater.py config.json --base-url "https://new-url.com"
  
  # 同时更新两个值
  python config_updater.py config.json --base-url "https://new-url.com" --auth-token "sk-new-token"
  
  # 不创建备份文件
  python config_updater.py config.json --base-url "https://new-url.com" --no-backup
        """
    )
    
    parser.add_argument('config_file', help='配置文件路径')
    parser.add_argument('--base-url', '-u', help='新的 ANTHROPIC_BASE_URL')
    parser.add_argument('--auth-token', '-t', help='新的 ANTHROPIC_AUTH_TOKEN')
    parser.add_argument('--no-backup', action='store_true', help='不创建备份文件')
    parser.add_argument('--interactive', '-i', action='store_true', help='交互式模式')
    
    args = parser.parse_args()
    
    # 检查文件是否存在
    if not Path(args.config_file).exists():
        print(f"错误: 配置文件 '{args.config_file}' 不存在")
        sys.exit(1)
    
    # 交互式模式或命令行模式
    if args.interactive or (not args.base_url and not args.auth_token):
        interactive_update(args.config_file)
    else:
        update_config(
            args.config_file,
            base_url=args.base_url,
            auth_token=args.auth_token,
            backup=not args.no_backup
        )


if __name__ == '__main__':
    main()
