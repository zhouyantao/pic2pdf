# 项目文件清单

## 核心文件
- `file_converter.py` - 主程序文件（Python源码）
- `requirements.txt` - Python依赖包列表
- `file_converter.spec` - PyInstaller打包配置文件

## 文档文件
- `README.md` - 项目介绍和快速开始指南
- `USAGE.md` - 详细使用说明
- `PROJECT_SUMMARY.md` - 项目清单（本文件）

## 打包文件
- `dist/pic2pdf.exe` - 最终可执行文件（约106MB）
- `build/` - PyInstaller构建临时目录

## 配置文件
- `.gitignore` - Git忽略文件配置

## 目录结构
```
d:\\pic2pdf\\
├── .gitignore
├── README.md
├── USAGE.md
├── PROJECT_SUMMARY.md
├── requirements.txt
├── file_converter.py
├── file_converter.spec
├── build/
└── dist/
    └── pic2pdf.exe
```

## 版本信息
- 当前版本：v1.0.0
- 最后更新：2026年2月28日
- Python版本要求：3.7+
- 支持平台：Windows 10/11

## 功能概览
✅ 图片转PDF（JPG/PNG/BMP/TIFF → PDF）
✅ PDF转图片（PDF → PNG/JPEG/BMP）
✅ 批量文件处理
✅ 图形用户界面
✅ 智能输出目录设置
✅ 可执行文件打包
✅ 完整文档说明
