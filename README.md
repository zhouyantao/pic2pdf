# Pic2PDF 文件格式转换器

一个简单易用的桌面应用程序，支持图片转PDF和PDF转图片功能。

## 功能特性

- 🖼️ **图片转PDF**: 支持JPG、PNG、BMP、TIFF等多种图片格式合并为PDF
- 📄 **PDF转图片**: 将PDF文件的每一页转换为高质量图片
- 🎨 **现代化界面**: 使用Tkinter构建的直观用户界面
- ⚡ **批量处理**: 支持多文件同时转换
- 📊 **进度显示**: 实时显示转换进度和详细日志
- 🖱️ **便捷操作**: 支持文件拖拽和浏览选择
- 📁 **智能目录**: 自动设置输出目录为源文件所在目录

## 安装依赖

```bash
pip install -r requirements.txt
```

## 使用方法

### 直接运行

```bash
python file_converter.py
```

### 打包为可执行文件

#### Windows平台

1. 安装pyinstaller:
```bash
pip install pyinstaller
```

2. 打包命令:
```bash
pyinstaller --onefile --windowed --name "pic2pdf" file_converter.py
```

或者使用配置文件打包:
```bash
pyinstaller file_converter.spec
```

#### 生成的可执行文件位置
打包完成后，可执行文件位于 `dist/` 目录下。

## 功能说明

### 图片转PDF模式
- 支持多种图片格式（JPG、PNG、BMP、TIFF等）
- 可调节输出质量（1-100%）
- 自动按文件名字母顺序排列
- 输出文件名基于第一张图片名称

### PDF转图片模式
- 支持多种输出格式（PNG、JPEG、BMP）
- 可调节输出分辨率（72-600 DPI）
- 每页单独保存为图片文件
- 文件名格式：page_001.png, page_002.png...

## 系统要求

- Python 3.7+
- Windows/Linux/macOS
- 建议内存：512MB以上

## 开发环境

- Python 3.x
- Tkinter（Python内置）
- Pillow（图像处理）
- PyMuPDF（PDF处理）

## 许可证

MIT License

## 更新日志

### v1.0.0
- 初始版本发布
- 支持基本的图片转PDF和PDF转图片功能
- 提供图形用户界面
- 支持打包为独立应用程序


## 打赏和感谢

### 发个小红包表达下心意
 ![微信](https://static.riceyun.com/blog/pay-wechat.jpg "微信红包")
 ![支付宝](https://static.riceyun.com/blog/pay-alipay.jpg "支付宝红包")
