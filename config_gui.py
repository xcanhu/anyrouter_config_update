#!/usr/bin/env python3
"""
配置文件更新工具 - GUI 版本
带下拉框选择的图形界面程序
"""

import json
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from pathlib import Path
import sys


class ConfigUpdaterGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("配置文件更新工具")
        self.root.geometry("600x500")
        self.root.resizable(False, False)
        
        # 配置文件路径
        self.config_file_path = None
        
        # 下拉框选项配置文件
        self.options_config_path = Path("options.json")
        self.load_options_config()
        
        self.create_widgets()
        
        # 尝试加载默认配置文件
        default_config = Path("config.json")
        if default_config.exists():
            self.config_file_path = default_config
            self.load_current_config()
    
    def load_options_config(self):
        """加载下拉框选项配置"""
        try:
            if self.options_config_path.exists():
                with open(self.options_config_path, 'r', encoding='utf-8') as f:
                    options = json.load(f)
                    self.base_url_options = options.get('base_url_options', [])
                    self.auth_token_options = options.get('auth_token_options', [])
            else:
                # 默认选项
                self.base_url_options = [
                    "https://pmpjfbhq.cn-nb1.rainapp.top",
                    "https://api.anthropic.com",
                    "https://api.openai.com"
                ]
                self.auth_token_options = [
                    "sk-DtJuzuCXAJPv9AfM0i94KiC8OTuxCSIv4rWhD8LkCiGsvNKh",
                    "sk-ant-api-key-example",
                    "sk-openai-api-key-example"
                ]
                self.save_options_config()
        except Exception as e:
            messagebox.showerror("错误", f"加载选项配置失败: {e}")
            self.base_url_options = []
            self.auth_token_options = []
    
    def save_options_config(self):
        """保存下拉框选项配置"""
        try:
            options = {
                'base_url_options': self.base_url_options,
                'auth_token_options': self.auth_token_options
            }
            with open(self.options_config_path, 'w', encoding='utf-8') as f:
                json.dump(options, f, indent=2, ensure_ascii=False)
        except Exception as e:
            messagebox.showerror("错误", f"保存选项配置失败: {e}")
    
    def create_widgets(self):
        """创建界面组件"""
        # 标题
        title_frame = tk.Frame(self.root, bg="#2c3e50", height=60)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame, 
            text="⚙️ 配置文件更新工具",
            font=("微软雅黑", 16, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        title_label.pack(pady=15)
        
        # 主容器
        main_frame = tk.Frame(self.root, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 配置文件选择区域
        file_frame = tk.LabelFrame(main_frame, text="配置文件", font=("微软雅黑", 10), padx=10, pady=10)
        file_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.file_path_var = tk.StringVar(value="未选择文件")
        file_path_label = tk.Label(file_frame, textvariable=self.file_path_var, fg="#555", anchor="w")
        file_path_label.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        select_file_btn = tk.Button(
            file_frame,
            text="选择文件",
            command=self.select_config_file,
            bg="#3498db",
            fg="white",
            font=("微软雅黑", 9),
            cursor="hand2",
            relief=tk.FLAT,
            padx=15,
            pady=5
        )
        select_file_btn.pack(side=tk.RIGHT, padx=(10, 0))
        
        # 当前配置显示区域
        current_frame = tk.LabelFrame(main_frame, text="当前配置", font=("微软雅黑", 10), padx=10, pady=10)
        current_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.current_base_url_var = tk.StringVar(value="未加载")
        self.current_auth_token_var = tk.StringVar(value="未加载")
        
        tk.Label(current_frame, text="BASE_URL:", font=("微软雅黑", 9), fg="#555").grid(row=0, column=0, sticky="w", pady=5)
        tk.Label(current_frame, textvariable=self.current_base_url_var, font=("微软雅黑", 9), fg="#2c3e50", wraplength=450).grid(row=0, column=1, sticky="w", padx=(10, 0), pady=5)
        
        tk.Label(current_frame, text="AUTH_TOKEN:", font=("微软雅黑", 9), fg="#555").grid(row=1, column=0, sticky="w", pady=5)
        tk.Label(current_frame, textvariable=self.current_auth_token_var, font=("微软雅黑", 9), fg="#2c3e50", wraplength=450).grid(row=1, column=1, sticky="w", padx=(10, 0), pady=5)
        
        # 新配置选择区域
        new_config_frame = tk.LabelFrame(main_frame, text="选择新配置", font=("微软雅黑", 10), padx=10, pady=10)
        new_config_frame.pack(fill=tk.X, pady=(0, 15))
        
        # BASE_URL 下拉框
        tk.Label(new_config_frame, text="ANTHROPIC_BASE_URL:", font=("微软雅黑", 9)).grid(row=0, column=0, sticky="w", pady=10)
        self.base_url_combo = ttk.Combobox(
            new_config_frame,
            values=self.base_url_options,
            font=("微软雅黑", 9),
            width=50
        )
        self.base_url_combo.grid(row=0, column=1, sticky="ew", padx=(10, 0), pady=10)
        if self.base_url_options:
            self.base_url_combo.current(0)
        
        # AUTH_TOKEN 下拉框
        tk.Label(new_config_frame, text="ANTHROPIC_AUTH_TOKEN:", font=("微软雅黑", 9)).grid(row=1, column=0, sticky="w", pady=10)
        self.auth_token_combo = ttk.Combobox(
            new_config_frame,
            values=self.auth_token_options,
            font=("微软雅黑", 9),
            width=50
        )
        self.auth_token_combo.grid(row=1, column=1, sticky="ew", padx=(10, 0), pady=10)
        if self.auth_token_options:
            self.auth_token_combo.current(0)
        
        new_config_frame.columnconfigure(1, weight=1)
        
        # 按钮区域
        button_frame = tk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(10, 0))
        
        # 管理选项按钮
        manage_options_btn = tk.Button(
            button_frame,
            text="📝 管理下拉选项",
            command=self.open_options_manager,
            bg="#95a5a6",
            fg="white",
            font=("微软雅黑", 10),
            cursor="hand2",
            relief=tk.FLAT,
            padx=20,
            pady=10
        )
        manage_options_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # 更新按钮
        update_btn = tk.Button(
            button_frame,
            text="✓ 更新配置",
            command=self.update_config,
            bg="#27ae60",
            fg="white",
            font=("微软雅黑", 10, "bold"),
            cursor="hand2",
            relief=tk.FLAT,
            padx=20,
            pady=10
        )
        update_btn.pack(side=tk.RIGHT)
        
        # 刷新按钮
        refresh_btn = tk.Button(
            button_frame,
            text="🔄 刷新",
            command=self.load_current_config,
            bg="#3498db",
            fg="white",
            font=("微软雅黑", 10),
            cursor="hand2",
            relief=tk.FLAT,
            padx=20,
            pady=10
        )
        refresh_btn.pack(side=tk.RIGHT, padx=(0, 10))
    
    def select_config_file(self):
        """选择配置文件"""
        file_path = filedialog.askopenfilename(
            title="选择配置文件",
            filetypes=[("JSON 文件", "*.json"), ("所有文件", "*.*")],
            initialdir=Path.cwd()
        )
        if file_path:
            self.config_file_path = Path(file_path)
            self.file_path_var.set(str(self.config_file_path))
            self.load_current_config()
    
    def load_current_config(self):
        """加载当前配置"""
        if not self.config_file_path or not self.config_file_path.exists():
            self.current_base_url_var.set("未加载")
            self.current_auth_token_var.set("未加载")
            if self.config_file_path:
                self.file_path_var.set(str(self.config_file_path))
            return
        
        try:
            with open(self.config_file_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
            
            if 'env' in config:
                base_url = config['env'].get('ANTHROPIC_BASE_URL', '(未设置)')
                auth_token = config['env'].get('ANTHROPIC_AUTH_TOKEN', '(未设置)')
                
                self.current_base_url_var.set(base_url)
                # 截断显示 token
                if len(auth_token) > 50:
                    auth_token_display = auth_token[:50] + "..."
                else:
                    auth_token_display = auth_token
                self.current_auth_token_var.set(auth_token_display)
                
                self.file_path_var.set(str(self.config_file_path))
            else:
                messagebox.showerror("错误", "配置文件格式不正确，缺少 'env' 字段")
        except Exception as e:
            messagebox.showerror("错误", f"加载配置文件失败: {e}")
    
    def update_config(self):
        """更新配置"""
        if not self.config_file_path or not self.config_file_path.exists():
            messagebox.showwarning("警告", "请先选择配置文件")
            return
        
        new_base_url = self.base_url_combo.get().strip()
        new_auth_token = self.auth_token_combo.get().strip()
        
        if not new_base_url or not new_auth_token:
            messagebox.showwarning("警告", "请选择或输入完整的配置信息")
            return
        
        try:
            # 读取配置
            with open(self.config_file_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
            
            if 'env' not in config:
                messagebox.showerror("错误", "配置文件格式不正确，缺少 'env' 字段")
                return
            
            # 备份
            backup_path = self.config_file_path.with_suffix(self.config_file_path.suffix + '.bak')
            with open(self.config_file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            with open(backup_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            # 更新
            config['env']['ANTHROPIC_BASE_URL'] = new_base_url
            config['env']['ANTHROPIC_AUTH_TOKEN'] = new_auth_token
            
            # 保存
            with open(self.config_file_path, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=2, ensure_ascii=False)
            
            messagebox.showinfo(
                "成功",
                f"配置已更新！\n\n备份文件: {backup_path.name}"
            )
            
            # 刷新显示
            self.load_current_config()
            
        except Exception as e:
            messagebox.showerror("错误", f"更新配置失败: {e}")
    
    def open_options_manager(self):
        """打开选项管理窗口"""
        OptionsManagerWindow(self.root, self)


class OptionsManagerWindow:
    def __init__(self, parent, main_app):
        self.main_app = main_app
        self.window = tk.Toplevel(parent)
        self.window.title("管理下拉选项")
        self.window.geometry("700x500")
        self.window.resizable(False, False)
        self.window.grab_set()  # 模态窗口
        
        self.create_widgets()
        self.load_options()
    
    def create_widgets(self):
        """创建界面组件"""
        # 标题
        title_frame = tk.Frame(self.window, bg="#34495e", height=50)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame,
            text="📝 管理下拉选项",
            font=("微软雅黑", 14, "bold"),
            bg="#34495e",
            fg="white"
        )
        title_label.pack(pady=10)
        
        # 主容器
        main_frame = tk.Frame(self.window, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # BASE_URL 选项
        base_url_frame = tk.LabelFrame(main_frame, text="BASE_URL 选项", font=("微软雅黑", 10), padx=10, pady=10)
        base_url_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        self.base_url_listbox = tk.Listbox(base_url_frame, font=("微软雅黑", 9), height=6)
        self.base_url_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        base_url_scrollbar = tk.Scrollbar(base_url_frame, command=self.base_url_listbox.yview)
        base_url_scrollbar.pack(side=tk.LEFT, fill=tk.Y)
        self.base_url_listbox.config(yscrollcommand=base_url_scrollbar.set)
        
        base_url_btn_frame = tk.Frame(base_url_frame)
        base_url_btn_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(10, 0))
        
        tk.Button(base_url_btn_frame, text="➕ 添加", command=lambda: self.add_option('base_url'), width=8).pack(pady=2)
        tk.Button(base_url_btn_frame, text="✏️ 编辑", command=lambda: self.edit_option('base_url'), width=8).pack(pady=2)
        tk.Button(base_url_btn_frame, text="🗑️ 删除", command=lambda: self.delete_option('base_url'), width=8).pack(pady=2)
        
        # AUTH_TOKEN 选项
        auth_token_frame = tk.LabelFrame(main_frame, text="AUTH_TOKEN 选项", font=("微软雅黑", 10), padx=10, pady=10)
        auth_token_frame.pack(fill=tk.BOTH, expand=True)
        
        self.auth_token_listbox = tk.Listbox(auth_token_frame, font=("微软雅黑", 9), height=6)
        self.auth_token_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        auth_token_scrollbar = tk.Scrollbar(auth_token_frame, command=self.auth_token_listbox.yview)
        auth_token_scrollbar.pack(side=tk.LEFT, fill=tk.Y)
        self.auth_token_listbox.config(yscrollcommand=auth_token_scrollbar.set)
        
        auth_token_btn_frame = tk.Frame(auth_token_frame)
        auth_token_btn_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(10, 0))
        
        tk.Button(auth_token_btn_frame, text="➕ 添加", command=lambda: self.add_option('auth_token'), width=8).pack(pady=2)
        tk.Button(auth_token_btn_frame, text="✏️ 编辑", command=lambda: self.edit_option('auth_token'), width=8).pack(pady=2)
        tk.Button(auth_token_btn_frame, text="🗑️ 删除", command=lambda: self.delete_option('auth_token'), width=8).pack(pady=2)
        
        # 底部按钮
        bottom_frame = tk.Frame(self.window, padx=20, pady=10)
        bottom_frame.pack(fill=tk.X)
        
        tk.Button(
            bottom_frame,
            text="保存并关闭",
            command=self.save_and_close,
            bg="#27ae60",
            fg="white",
            font=("微软雅黑", 10, "bold"),
            cursor="hand2",
            relief=tk.FLAT,
            padx=20,
            pady=8
        ).pack(side=tk.RIGHT)
        
        tk.Button(
            bottom_frame,
            text="取消",
            command=self.window.destroy,
            bg="#95a5a6",
            fg="white",
            font=("微软雅黑", 10),
            cursor="hand2",
            relief=tk.FLAT,
            padx=20,
            pady=8
        ).pack(side=tk.RIGHT, padx=(0, 10))
    
    def load_options(self):
        """加载选项到列表框"""
        self.base_url_listbox.delete(0, tk.END)
        for option in self.main_app.base_url_options:
            self.base_url_listbox.insert(tk.END, option)
        
        self.auth_token_listbox.delete(0, tk.END)
        for option in self.main_app.auth_token_options:
            self.auth_token_listbox.insert(tk.END, option)
    
    def add_option(self, option_type):
        """添加选项"""
        dialog = tk.Toplevel(self.window)
        dialog.title("添加选项")
        dialog.geometry("500x150")
        dialog.resizable(False, False)
        dialog.grab_set()
        
        tk.Label(dialog, text="请输入新选项:", font=("微软雅黑", 10)).pack(pady=10)
        
        entry = tk.Entry(dialog, font=("微软雅黑", 10), width=50)
        entry.pack(pady=10, padx=20)
        entry.focus()
        
        def save():
            value = entry.get().strip()
            if value:
                if option_type == 'base_url':
                    self.main_app.base_url_options.append(value)
                    self.base_url_listbox.insert(tk.END, value)
                else:
                    self.main_app.auth_token_options.append(value)
                    self.auth_token_listbox.insert(tk.END, value)
                dialog.destroy()
            else:
                messagebox.showwarning("警告", "选项不能为空", parent=dialog)
        
        tk.Button(dialog, text="确定", command=save, bg="#27ae60", fg="white", padx=20, pady=5).pack(pady=10)
    
    def edit_option(self, option_type):
        """编辑选项"""
        listbox = self.base_url_listbox if option_type == 'base_url' else self.auth_token_listbox
        selection = listbox.curselection()
        
        if not selection:
            messagebox.showwarning("警告", "请先选择要编辑的选项", parent=self.window)
            return
        
        index = selection[0]
        current_value = listbox.get(index)
        
        dialog = tk.Toplevel(self.window)
        dialog.title("编辑选项")
        dialog.geometry("500x150")
        dialog.resizable(False, False)
        dialog.grab_set()
        
        tk.Label(dialog, text="编辑选项:", font=("微软雅黑", 10)).pack(pady=10)
        
        entry = tk.Entry(dialog, font=("微软雅黑", 10), width=50)
        entry.insert(0, current_value)
        entry.pack(pady=10, padx=20)
        entry.focus()
        entry.select_range(0, tk.END)
        
        def save():
            value = entry.get().strip()
            if value:
                if option_type == 'base_url':
                    self.main_app.base_url_options[index] = value
                else:
                    self.main_app.auth_token_options[index] = value
                listbox.delete(index)
                listbox.insert(index, value)
                dialog.destroy()
            else:
                messagebox.showwarning("警告", "选项不能为空", parent=dialog)
        
        tk.Button(dialog, text="确定", command=save, bg="#27ae60", fg="white", padx=20, pady=5).pack(pady=10)
    
    def delete_option(self, option_type):
        """删除选项"""
        listbox = self.base_url_listbox if option_type == 'base_url' else self.auth_token_listbox
        selection = listbox.curselection()
        
        if not selection:
            messagebox.showwarning("警告", "请先选择要删除的选项", parent=self.window)
            return
        
        index = selection[0]
        if messagebox.askyesno("确认", "确定要删除这个选项吗？", parent=self.window):
            if option_type == 'base_url':
                del self.main_app.base_url_options[index]
            else:
                del self.main_app.auth_token_options[index]
            listbox.delete(index)
    
    def save_and_close(self):
        """保存并关闭"""
        self.main_app.save_options_config()
        
        # 更新主窗口的下拉框
        self.main_app.base_url_combo['values'] = self.main_app.base_url_options
        self.main_app.auth_token_combo['values'] = self.main_app.auth_token_options
        
        messagebox.showinfo("成功", "选项已保存", parent=self.window)
        self.window.destroy()


def main():
    root = tk.Tk()
    app = ConfigUpdaterGUI(root)
    root.mainloop()


if __name__ == '__main__':
    main()
