# 配置文件更新工具

一个简单的 Python 工具，用于更新配置文件中的 `ANTHROPIC_BASE_URL` 和 `ANTHROPIC_AUTH_TOKEN`。

## 功能特性

- ✅ 支持命令行参数直接更新
- ✅ 支持交互式更新模式
- ✅ 自动备份原配置文件
- ✅ 友好的中文提示信息
- ✅ 错误处理和验证

## 使用方法

### 1. 交互式模式（推荐）

直接运行程序，按照提示输入新值：

```bash
python config_updater.py config.json
```

或者明确指定交互式模式：

```bash
python config_updater.py config.json --interactive
```

### 2. 命令行模式

#### 只更新 BASE_URL

```bash
python config_updater.py config.json --base-url "https://new-api-url.com"
```

#### 只更新 AUTH_TOKEN

```bash
python config_updater.py config.json --auth-token "sk-your-new-token-here"
```

#### 同时更新两个值

```bash
python config_updater.py config.json --base-url "https://new-api-url.com" --auth-token "sk-your-new-token-here"
```

#### 不创建备份文件

```bash
python config_updater.py config.json --base-url "https://new-api-url.com" --no-backup
```

## 命令行参数

| 参数 | 简写 | 说明 |
|------|------|------|
| `config_file` | - | 配置文件路径（必需） |
| `--base-url` | `-u` | 新的 ANTHROPIC_BASE_URL |
| `--auth-token` | `-t` | 新的 ANTHROPIC_AUTH_TOKEN |
| `--no-backup` | - | 不创建备份文件 |
| `--interactive` | `-i` | 强制使用交互式模式 |
| `--help` | `-h` | 显示帮助信息 |

## 配置文件格式

配置文件应为 JSON 格式，包含 `env` 对象：

```json
{
  "env": {
    "HTTP_PROXY": "http://aixvpn:passXaixvpn@10.65.232.32:47890",
    "HTTPS_PROXY": "http://aixvpn:passXaixvpn@10.65.232.32:47890",
    "ANTHROPIC_BASE_URL": "https://pmpjfbhq.cn-nb1.rainapp.top",
    "ANTHROPIC_AUTH_TOKEN": "sk-DtJuzuCXAJPv9AfM0i94KiC8OTuxCSIv4rWhD8LkCiGsvNKh"
  }
}
```

## 备份文件

默认情况下，程序会在更新前自动创建备份文件，备份文件名为原文件名加上 `.bak` 后缀。

例如：`config.json` → `config.json.bak`

## 示例

### 示例 1: 交互式更新

```bash
$ python config_updater.py config.json

=== 配置文件更新工具 ===
配置文件: config.json

当前配置:
  ANTHROPIC_BASE_URL: https://pmpjfbhq.cn-nb1.rainapp.top
  ANTHROPIC_AUTH_TOKEN: sk-DtJuzuCXAJPv9AfM0i94KiC8OTuxCSIv4rWhD8LkCiGsvNKh

请输入新值 (直接按回车保持不变):

ANTHROPIC_BASE_URL [https://pmpjfbhq.cn-nb1.rainapp.top]: https://new-url.com
ANTHROPIC_AUTH_TOKEN [sk-DtJuzuCXAJPv9AfM0i94KiC8OTuxCSIv4rWhD8LkCiGsvNKh]: sk-new-token

将要进行以下更新:
  ANTHROPIC_BASE_URL: https://pmpjfbhq.cn-nb1.rainapp.top → https://new-url.com
  ANTHROPIC_AUTH_TOKEN: sk-DtJuzuCXAJPv9AfM0i94KiC8OTuxCSIv4rWhD8LkCiGsvNKh → sk-new-token

确认更新? (y/n): y
✓ 已创建备份文件: config.json.bak
→ 更新 ANTHROPIC_BASE_URL: https://new-url.com
→ 更新 ANTHROPIC_AUTH_TOKEN: sk-new-token
✓ 配置文件已成功更新: config.json
```

### 示例 2: 命令行更新

```bash
$ python config_updater.py config.json --base-url "https://api.anthropic.com" --auth-token "sk-ant-xxx"

✓ 已创建备份文件: config.json.bak

当前配置:
  ANTHROPIC_BASE_URL: https://pmpjfbhq.cn-nb1.rainapp.top
  ANTHROPIC_AUTH_TOKEN: sk-DtJuzuCXAJPv9AfM0i94KiC8OTuxCSIv4rWhD8LkCiGsvNKh

→ 更新 ANTHROPIC_BASE_URL: https://api.anthropic.com
→ 更新 ANTHROPIC_AUTH_TOKEN: sk-ant-xxx
✓ 配置文件已成功更新: config.json
```

## 要求

- Python 3.6+
- 无需额外依赖包（仅使用标准库）

## 许可

MIT License
