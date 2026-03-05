#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文件格式转换器 - 桌面应用程序
支持图片转PDF和PDF转图片功能
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import os
import sys
from pathlib import Path
import threading
from PIL import Image
import fitz  # PyMuPDF

class FileConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("图片和PDF转换 by 周讨厌 mail 649341519@qq.com")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        # 设置窗口图标（如果有的话）
        try:
            # 可以在这里设置自定义图标
            pass
        except:
            pass
            
        self.setup_ui()
        
    def setup_ui(self):
        """设置用户界面"""
        # 创建主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 配置网格权重
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # 标题
        title_label = ttk.Label(main_frame, text="图片和PDF转换 by 周讨厌 mail 649341519@qq.com", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # 转换模式选择
        mode_frame = ttk.LabelFrame(main_frame, text="转换模式", padding="10")
        mode_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        mode_frame.columnconfigure(0, weight=1)
        mode_frame.columnconfigure(1, weight=1)
        
        self.convert_mode = tk.StringVar(value="image_to_pdf")
        image_to_pdf_rb = ttk.Radiobutton(mode_frame, text="图片转PDF", 
                                         variable=self.convert_mode, 
                                         value="image_to_pdf",
                                         command=self.on_mode_change)
        pdf_to_image_rb = ttk.Radiobutton(mode_frame, text="PDF转图片", 
                                         variable=self.convert_mode, 
                                         value="pdf_to_image",
                                         command=self.on_mode_change)
        
        image_to_pdf_rb.grid(row=0, column=0, sticky=tk.W, padx=(0, 20))
        pdf_to_image_rb.grid(row=0, column=1, sticky=tk.W)
        
        # 文件选择区域
        file_frame = ttk.LabelFrame(main_frame, text="文件选择", padding="10")
        file_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        file_frame.columnconfigure(1, weight=1)
        file_frame.rowconfigure(2, weight=1)
        
        # 输入文件
        ttk.Label(file_frame, text="输入:").grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        self.input_entry = ttk.Entry(file_frame, width=50)
        self.input_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(10, 5), pady=(0, 5))
        
        # 创建下拉菜单按钮
        self.browse_menu = tk.Menu(self.root, tearoff=0)
        self.browse_menu.add_command(label="选择文件", command=self.browse_files)
        self.browse_menu.add_command(label="选择目录", command=self.browse_directory)
        
        browse_button = ttk.Button(file_frame, text="▼ 选择")
        browse_button.grid(row=0, column=2, pady=(0, 5))
        browse_button.bind("<Button-1>", lambda e: self.browse_menu.post(e.x_root, e.y_root))
        
        # 输出目录
        ttk.Label(file_frame, text="输出目录:").grid(row=1, column=0, sticky=tk.W, pady=(5, 5))
        self.output_entry = ttk.Entry(file_frame, width=50)
        self.output_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(10, 5), pady=(5, 5))
        ttk.Button(file_frame, text="浏览", command=self.browse_output).grid(row=1, column=2, pady=(5, 5))
        
        # 拖拽提示
        drag_label = ttk.Label(file_frame, text="提示：也可以直接拖拽文件到窗口中", 
                              foreground="gray")
        drag_label.grid(row=2, column=0, columnspan=3, pady=(10, 0))
        
        # 转换选项区域
        options_frame = ttk.LabelFrame(main_frame, text="转换选项", padding="10")
        options_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        options_frame.columnconfigure(1, weight=1)
        
        # 图片转PDF选项
        self.image_options_frame = ttk.Frame(options_frame)
        self.image_options_frame.grid(row=0, column=0, columnspan=3, sticky=(tk.W, tk.E))
        
        ttk.Label(self.image_options_frame, text="图片质量:").grid(row=0, column=0, sticky=tk.W)
        self.quality_var = tk.IntVar(value=95)
        quality_scale = ttk.Scale(self.image_options_frame, from_=1, to=100, 
                                 orient=tk.HORIZONTAL, variable=self.quality_var)
        quality_scale.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(10, 10))
        self.quality_label = ttk.Label(self.image_options_frame, text="95%")
        self.quality_label.grid(row=0, column=2, sticky=tk.W)
        quality_scale.configure(command=self.update_quality_label)
        
        # PDF转图片选项
        self.pdf_options_frame = ttk.Frame(options_frame)
        self.pdf_options_frame.grid(row=0, column=0, columnspan=3, sticky=(tk.W, tk.E))
        
        ttk.Label(self.pdf_options_frame, text="输出格式:").grid(row=0, column=0, sticky=tk.W)
        self.format_var = tk.StringVar(value="PNG")
        format_combo = ttk.Combobox(self.pdf_options_frame, textvariable=self.format_var,
                                   values=["PNG", "JPEG", "BMP"], state="readonly", width=10)
        format_combo.grid(row=0, column=1, sticky=tk.W, padx=(10, 0))
        
        ttk.Label(self.pdf_options_frame, text="DPI:").grid(row=0, column=2, sticky=tk.W, padx=(20, 0))
        self.dpi_var = tk.IntVar(value=300)
        dpi_spin = ttk.Spinbox(self.pdf_options_frame, from_=72, to=600, 
                              textvariable=self.dpi_var, width=8)
        dpi_spin.grid(row=0, column=3, sticky=tk.W, padx=(10, 0))
        
        # 初始状态
        self.on_mode_change()
        
        # 控制按钮
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=4, column=0, columnspan=3, pady=(0, 10))
        
        self.convert_button = ttk.Button(button_frame, text="开始转换", 
                                       command=self.start_conversion)
        self.convert_button.pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(button_frame, text="清空", command=self.clear_fields).pack(side=tk.LEFT)
        
        # 进度条
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # 日志输出区域
        log_frame = ttk.LabelFrame(main_frame, text="转换日志", padding="5")
        log_frame.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        
        self.log_text = scrolledtext.ScrolledText(log_frame, height=8, state=tk.DISABLED)
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 状态栏
        self.status_var = tk.StringVar(value="就绪")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.grid(row=7, column=0, columnspan=3, sticky=(tk.W, tk.E))
        
        # 绑定拖拽事件
        self.root.bind('<Button-1>', self.on_click)
        self.root.bind('<B1-Motion>', self.on_drag)
        self.root.bind('<ButtonRelease-1>', self.on_drop)
        
        # 拖拽相关变量
        self.drag_data = {"x": 0, "y": 0, "item": None}
        
    def update_quality_label(self, value):
        """更新质量标签显示"""
        self.quality_label.config(text=f"{int(float(value))}%")
        
    def on_mode_change(self):
        """转换模式改变时的处理"""
        mode = self.convert_mode.get()
        if mode == "image_to_pdf":
            self.image_options_frame.grid()
            self.pdf_options_frame.grid_remove()
            self.input_entry.config(state='normal')
        else:
            self.image_options_frame.grid_remove()
            self.pdf_options_frame.grid()
            self.input_entry.config(state='normal')
            
    def browse_files(self):
        """浏览输入文件"""
        mode = self.convert_mode.get()
        if mode == "image_to_pdf":
            filetypes = [("图片文件", "*.jpg *.jpeg *.png *.bmp *.tiff"),
                        ("所有文件", "*.*")]
            filenames = filedialog.askopenfilenames(title="选择图片文件", 
                                                  filetypes=filetypes)
            if filenames:
                # 显示所有选中的文件
                display_text = "; ".join([os.path.basename(f) for f in filenames[:3]])
                if len(filenames) > 3:
                    display_text += f" 等{len(filenames)}个文件"
                self.input_entry.delete(0, tk.END)
                self.input_entry.insert(0, "; ".join(filenames))
                # 自动设置输出目录为第一个文件的目录
                if not self.output_entry.get().strip():
                    default_output = os.path.dirname(filenames[0])
                    self.output_entry.delete(0, tk.END)
                    self.output_entry.insert(0, default_output)
        else:
            # PDF 转图片模式 - 也支持目录选择
            filename = filedialog.askopenfilename(title="选择 PDF 文件",
                                                filetypes=[("PDF 文件", "*.pdf")])
            if filename:
                self.input_entry.delete(0, tk.END)
                self.input_entry.insert(0, filename)
                # 自动设置输出目录为 PDF 文件的目录
                if not self.output_entry.get().strip():
                    default_output = os.path.dirname(filename)
                    self.output_entry.delete(0, tk.END)
                    self.output_entry.insert(0, default_output)
                
    def browse_directory(self):
        """浏览输入目录"""
        mode = self.convert_mode.get()
        if mode == "image_to_pdf":
            # 选择目录
            directory = filedialog.askdirectory(title="选择包含图片的目录")
            if directory:
                # 自动扫描目录下的所有图片
                image_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff']
                image_files = []
                for filename in os.listdir(directory):
                    ext = os.path.splitext(filename)[1].lower()
                    if ext in image_extensions:
                        image_files.append(os.path.join(directory, filename))
                        
                if image_files:
                    display_text = f"目录：{os.path.basename(directory)} (共{len(image_files)}个图片文件)"
                    self.input_entry.delete(0, tk.END)
                    # 使用 DIR:前缀标识目录模式
                    self.input_entry.insert(0, f"DIR:{directory}")
                    # 自动设置输出目录为当前目录
                    if not self.output_entry.get().strip():
                        self.output_entry.delete(0, tk.END)
                        self.output_entry.insert(0, directory)
                else:
                    messagebox.showwarning("提示", "该目录下没有找到图片文件")
        else:
            # 选择目录
            directory = filedialog.askdirectory(title="选择包含 PDF 的目录")
            if directory:
                # 自动扫描目录下的所有 PDF
                pdf_files = []
                for filename in os.listdir(directory):
                    if filename.lower().endswith('.pdf'):
                        pdf_files.append(os.path.join(directory, filename))
                        
                if pdf_files:
                    display_text = f"目录：{os.path.basename(directory)} (共{len(pdf_files)}个 PDF 文件)"
                    self.input_entry.delete(0, tk.END)
                    # 使用 DIR:前缀标识目录模式
                    self.input_entry.insert(0, f"DIR:{directory}")
                    # 自动设置输出目录为当前目录
                    if not self.output_entry.get().strip():
                        self.output_entry.delete(0, tk.END)
                        self.output_entry.insert(0, directory)
                else:
                    messagebox.showwarning("提示", "该目录下没有找到 PDF 文件")
                
    def browse_output(self):
        """浏览输出目录"""
        directory = filedialog.askdirectory(title="选择输出目录")
        if directory:
            self.output_entry.delete(0, tk.END)
            self.output_entry.insert(0, directory)
            
    def clear_fields(self):
        """清空所有字段"""
        self.input_entry.delete(0, tk.END)
        self.output_entry.delete(0, tk.END)
        self.log_text.config(state=tk.NORMAL)
        self.log_text.delete(1.0, tk.END)
        self.log_text.config(state=tk.DISABLED)
        self.status_var.set("就绪")
        
    def log_message(self, message):
        """添加日志消息"""
        self.log_text.config(state=tk.NORMAL)
        self.log_text.insert(tk.END, f"{message}\n")
        self.log_text.see(tk.END)
        self.log_text.config(state=tk.DISABLED)
        self.root.update_idletasks()
        
    def start_conversion(self):
        """开始转换过程"""
        # 验证输入
        input_text = self.input_entry.get().strip()
        output_dir = self.output_entry.get().strip()
        
        if not input_text:
            messagebox.showerror("错误", "请选择输入文件")
            return
            
        if not output_dir:
            messagebox.showerror("错误", "请选择输出目录")
            return
            
        if not os.path.exists(output_dir):
            try:
                os.makedirs(output_dir)
            except Exception as e:
                messagebox.showerror("错误", f"无法创建输出目录: {str(e)}")
                return
                
        # 启动转换线程
        self.convert_button.config(state='disabled')
        self.progress.start()
        self.status_var.set("正在转换...")
        
        thread = threading.Thread(target=self.conversion_worker, 
                                args=(input_text, output_dir))
        thread.daemon = True
        thread.start()
        
    def conversion_worker(self, input_text, output_dir):
        """转换工作线程"""
        try:
            mode = self.convert_mode.get()
            
            if mode == "image_to_pdf":
                self.convert_images_to_pdf(input_text, output_dir)
            else:
                self.convert_pdf_to_images(input_text, output_dir)
                
            self.root.after(0, lambda: self.conversion_complete("转换完成!"))
            
        except Exception as e:
            error_msg = f"转换失败: {str(e)}"
            self.root.after(0, lambda: self.conversion_complete(error_msg, error=True))
            
    def convert_images_to_pdf(self, input_text, output_dir):
        """图片转 PDF"""
        # 检查是否是目录模式
        if input_text.startswith("DIR:"):
            directory = input_text[4:]  # 移除"DIR:"前缀
            if not os.path.isdir(directory):
                raise ValueError(f"目录不存在：{directory}")
            
            # 扫描目录下的所有图片
            image_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff']
            image_files = []
            for filename in sorted(os.listdir(directory)):
                ext = os.path.splitext(filename)[1].lower()
                if ext in image_extensions:
                    image_files.append(os.path.join(directory, filename))
            
            if not image_files:
                raise ValueError("目录中没有图片文件")
        else:
            # 解析输入文件列表
            image_files = [f.strip() for f in input_text.split(';') if f.strip()]
            
        if not image_files:
            raise ValueError("没有有效的图片文件")
                
        # 排序文件
        image_files.sort()
            
        self.log_message(f"开始转换 {len(image_files)} 个图片文件到 PDF...")
            
        # 创建输出文件路径 - 使用新的命名规则
        first_image_path = image_files[0]
        first_image_dir = Path(first_image_path).parent
        first_image_name = Path(first_image_path).stem
        timestamp = Path(first_image_path).name  # 使用原文件名作为文件名部分
            
        # 生成输出文件名：前缀_原文件名.pdf
        output_filename = f"{first_image_name}_{timestamp.replace(' ', '_').replace('.', '_')}.pdf"
        output_path = os.path.join(output_dir, output_filename)
            
        # 打开第一个图片获取尺寸
        first_image = Image.open(image_files[0])
        first_image = first_image.convert('RGB')
            
        # 收集所有图片
        images = []
        for i, img_path in enumerate(image_files[1:], 1):
            self.log_message(f"处理图片 {i}/{len(image_files)}: {os.path.basename(img_path)}")
            img = Image.open(img_path)
            img = img.convert('RGB')
            images.append(img)
                
        # 保存为 PDF
        quality = self.quality_var.get()
        first_image.save(output_path, save_all=True, append_images=images, 
                        resolution=100.0, subsampling=0, quality=quality)
            
        self.log_message(f"PDF 已保存到：{output_path}")
        
    def convert_pdf_to_images(self, input_text, output_dir):
        """PDF 转图片"""
        # 检查是否是目录模式
        if input_text.startswith("DIR:"):
            directory = input_text[4:]  # 移除"DIR:"前缀
            if not os.path.isdir(directory):
                raise ValueError(f"目录不存在：{directory}")
            
            # 扫描目录下的所有 PDF
            pdf_files = []
            for filename in sorted(os.listdir(directory)):
                if filename.lower().endswith('.pdf'):
                    pdf_files.append(os.path.join(directory, filename))
            
            if not pdf_files:
                raise ValueError("目录中没有 PDF 文件")
            
            # 处理每个 PDF 文件
            for pdf_path in pdf_files:
                self.process_single_pdf(pdf_path, output_dir)
        else:
            # 单个文件模式
            if not os.path.exists(input_text):
                raise ValueError(f"PDF 文件不存在：{input_text}")
            self.process_single_pdf(input_text, output_dir)
    
    def process_single_pdf(self, input_path, output_dir):
        """处理单个 PDF 文件转图片"""
        if not os.path.exists(input_path):
            raise ValueError(f"PDF 文件不存在：{input_path}")
            
        self.log_message(f"开始转换 PDF: {os.path.basename(input_path)}")
        
        # 打开 PDF
        pdf_document = fitz.open(input_path)
        page_count = pdf_document.page_count
        
        self.log_message(f"PDF 包含 {page_count} 页")
        
        # 获取转换参数
        output_format = self.format_var.get().lower()
        dpi = self.dpi_var.get()
        
        # 获取 PDF 文件名（不含扩展名）作为前缀
        pdf_name = Path(input_path).stem
        
        # 转换每一页
        for page_num in range(page_count):
            self.log_message(f"转换第 {page_num + 1}/{page_count} 页...")
            
            page = pdf_document[page_num]
            
            # 设置缩放因子
            zoom = dpi / 72.0
            mat = fitz.Matrix(zoom, zoom)
            
            # 渲染页面
            pix = page.get_pixmap(matrix=mat)
            
            # 保存图片 - 使用新的命名规则：前缀_page_001.png
            output_filename = f"{pdf_name}_page_{page_num + 1:03d}.{output_format}"
            output_path = os.path.join(output_dir, output_filename)
            
            if output_format == 'png':
                pix.save(output_path, output='png')
            elif output_format == 'jpeg':
                pix.save(output_path, output='jpeg', jpg_quality=95)
            else:
                pix.save(output_path)
                
        pdf_document.close()
        self.log_message(f"所有页面已转换并保存到：{output_dir}")
        
    def conversion_complete(self, message, error=False):
        """转换完成后的处理"""
        self.progress.stop()
        self.convert_button.config(state='normal')
        
        if error:
            self.status_var.set("转换失败")
            messagebox.showerror("错误", message)
        else:
            self.status_var.set("转换完成")
            messagebox.showinfo("成功", message)
            
    def on_click(self, event):
        """鼠标点击事件"""
        self.drag_data["x"] = event.x
        self.drag_data["y"] = event.y
        
    def on_drag(self, event):
        """鼠标拖拽事件"""
        pass
        
    def on_drop(self, event):
        """鼠标释放事件 - 处理文件拖拽"""
        try:
            # 获取拖拽的文件路径（这在某些系统上可能不工作）
            # 简单实现：显示提示信息
            self.log_message("检测到拖拽操作，请使用浏览按钮选择文件")
        except:
            pass

def main():
    """主函数"""
    root = tk.Tk()
    app = FileConverterApp(root)
    
    # 设置窗口居中
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    root.mainloop()

if __name__ == "__main__":
    main()