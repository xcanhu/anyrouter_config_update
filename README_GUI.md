# 配置文件更新工具 - GUI 版本

一个带图形界面的配置文件更新工具，支持通过下拉框选择预设的配置项进行快速替换。

## ✨ 功能特性

- 🎨 **现代化图形界面** - 简洁美观的 GUI 设计
- 📋 **下拉框选择** - 预设多个配置选项，快速切换
- ⚙️ **选项管理** - 可视化管理下拉框中的选项（添加/编辑/删除）
- 💾 **自动备份** - 更新前自动创建备份文件
- 🔄 **实时刷新** - 实时显示当前配置状态
- 📦 **打包成 EXE** - 可打包成独立的 Windows 可执行文件

## 📁 文件说明

- **config_gui.py** - GUI 主程序
- **options.json** - 下拉框选项配置文件
- **config.json** - 目标配置文件（需要被修改的文件）
- **build_exe.bat** - 一键打包脚本
- **requirements.txt** - Python 依赖

## 🚀 快速开始

### 方式一：直接运行 Python 脚本

```bash
# 运行 GUI 程序
python config_gui.py
```

### 方式二：打包成 EXE

1. **安装依赖**
```bash
pip install -r requirements.txt
```

2. **运行打包脚本**
```bash
build_exe.bat
```

3. **使用 EXE**
   - 打包完成后，在 `dist/` 目录找到 `配置更新工具.exe`
   - 将 `options.json` 和 `config.json` 放在 exe 同目录
   - 双击运行 exe 文件

## 📖 使用说明

### 主界面功能

1. **选择配置文件**
   - 点击"选择文件"按钮
   - 选择要修改的 JSON 配置文件
   - 程序会自动加载并显示当前配置

2. **查看当前配置**
   - 界面会显示当前的 BASE_URL 和 AUTH_TOKEN
   - 点击"🔄 刷新"按钮可重新加载

3. **选择新配置**
   - 从下拉框中选择预设的 BASE_URL
   - 从下拉框中选择预设的 AUTH_TOKEN
   - 也可以直接输入自定义值

4. **更新配置**
   - 点击"✓ 更新配置"按钮
   - 程序会自动备份原文件（.bak）
   - 更新成功后会显示提示信息

### 管理下拉选项

1. 点击"📝 管理下拉选项"按钮
2. 在弹出窗口中可以：
   - **添加** - 添加新的预设选项
   - **编辑** - 修改现有选项
   - **删除** - 删除不需要的选项
3. 点击"保存并关闭"保存修改

### 配置下拉选项

编辑 `options.json` 文件来配置下拉框中的选项：

```json
{
  "base_url_options": [
    "https://pmpjfbhq.cn-nb1.rainapp.top",
    "https://api.anthropic.com",
    "https://api.openai.com",
    "https://custom-api-1.example.com"
  ],
  "auth_token_options": [
    "sk-DtJuzuCXAJPv9AfM0i94KiC8OTuxCSIv4rWhD8LkCiGsvNKh",
    "sk-ant-api-key-example-1",
    "sk-openai-api-key-example"
  ]
}
```

## 🎯 使用场景

- 快速切换不同的 API 服务器
- 在多个 API Token 之间切换
- 团队成员共享预设配置
- 测试环境与生产环境切换

## 📸 界面预览

```
┌─────────────────────────────────────────────┐
│        ⚙️ 配置文件更新工具                    │
├─────────────────────────────────────────────┤
│                                             │
│  配置文件: [config.json] [选择文件]          │
│                                             │
│  当前配置:                                   │
│    BASE_URL: https://pmpjfbhq...            │
│    AUTH_TOKEN: sk-DtJuzuCXA...              │
│                                             │
│  选择新配置:                                 │
│    ANTHROPIC_BASE_URL: [▼下拉选择]          │
│    ANTHROPIC_AUTH_TOKEN: [▼下拉选择]        │
│                                             │
│  [📝 管理下拉选项]  [🔄 刷新]  [✓ 更新配置]  │
│                                             │
└─────────────────────────────────────────────┘
```

## 🔧 技术栈

- **Python 3.6+** - 编程语言
- **tkinter** - GUI 框架（Python 内置）
- **PyInstaller** - 打包工具

## ⚠️ 注意事项

1. **备份文件** - 每次更新都会自动创建 `.bak` 备份文件
2. **配置格式** - 目标配置文件必须包含 `env` 对象
3. **选项持久化** - 通过 GUI 管理的选项会自动保存到 `options.json`
4. **EXE 运行** - 打包后的 exe 需要 `options.json` 在同目录才能正常运行

## 📝 配置文件格式

目标配置文件（config.json）应符合以下格式：

```json
{
  "env": {
    "HTTP_PROXY": "http://proxy:port",
    "HTTPS_PROXY": "http://proxy:port",
    "ANTHROPIC_BASE_URL": "https://api.example.com",
    "ANTHROPIC_AUTH_TOKEN": "sk-your-token-here"
  }
}
```

## 🐛 常见问题

**Q: 打包后的 exe 无法运行？**
A: 确保 `options.json` 文件在 exe 同目录下。

**Q: 下拉框选项不显示？**
A: 检查 `options.json` 文件格式是否正确，或通过 GUI 重新添加选项。

**Q: 如何添加更多预设选项？**
A: 可以直接编辑 `options.json` 文件，或使用 GUI 的"管理下拉选项"功能。

**Q: 更新失败怎么办？**
A: 检查配置文件格式是否正确，确保有 `env` 字段。如有备份文件可以恢复。

## 📄 许可证

MIT License
