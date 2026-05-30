<div align="center">

# 🎨 DesignPulse-CLI

**AI Code Aesthetics Enhancement Engine**
**轻量级终端AI前端代码审美检测与优化引擎**

[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)]()
[![Cross Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)]()

[English](#english) · [简体中文](#简体中文) · [繁體中文](#繁體中文)

<p>
<b>Stop shipping generic AI-generated UI.</b><br>
DesignPulse detects 17+ anti-patterns in AI-generated frontend code,<br>
scores design quality across 8 dimensions, and suggests improvements.
</p>

</div>

---

<a id="english"></a>

## 🎉 About

DesignPulse-CLI is a **zero-dependency, pure Python** command-line tool that analyzes your frontend code (HTML, CSS, JSX, TSX, Vue, Svelte) for design quality issues commonly found in AI-generated output.

### The Problem
AI coding tools (Claude Code, Cursor, Copilot, etc.) generate functional code but often produce visually generic, uninspired UIs. Common issues include:
- 🎨 Overuse of default Tailwind blue (`#3B82F6`)
- 🔵 Everything rounded to circles (`border-radius: 50%`)
- 📐 Monotonous centered 3-column card grids
- 🌈 Generic blue-to-purple gradients
- 🚫 Missing hover states, focus outlines, and transitions

### The Solution
DesignPulse scans your code, detects these anti-patterns, scores your design across **8 dimensions**, and provides **actionable suggestions** to elevate your UI from generic to professional.

### ✨ Key Features

- 🔍 **17+ Anti-Pattern Detection** — Identifies common AI-generated design smells
- 📊 **8-Dimension Scoring** — Color Harmony, Typography, Spacing, Hierarchy, Interactions, Consistency, Accessibility, Modern Feel
- 🎨 **6 Design Style Presets** — Minimalist, Brutalist, Premium, Neomorphism, Glassmorphism, Warm Earth
- 📋 **4 Export Formats** — Terminal, Markdown, JSON, HTML
- 🤖 **AI Agent Skill Export** — Generate `SKILL.md` files for Claude Code / Cursor / Codex
- 🖥️ **Beautiful TUI** — Interactive terminal interface with animated progress
- 📁 **Batch Analysis** — Analyze entire directories recursively
- 🌍 **Multi-Language** — Full i18n support (EN/ZH-CN/ZH-TW)
- ⚡ **Zero Dependencies** — Pure Python standard library only
- 🧪 **27 Unit Tests** — Comprehensive test coverage

---

## 🚀 Quick Start

### Requirements
- Python 3.8 or higher
- No external dependencies

### Install

```bash
# Clone the repository
git clone https://github.com/gitstq/DesignPulse-CLI.git
cd DesignPulse-CLI

# Or install via pip (from source)
pip install .
```

### Basic Usage

```bash
# Analyze a single file
python -m designpulse.cli analyze index.html

# Analyze a directory recursively
python -m designpulse.cli analyze ./src --recursive

# Export as Markdown report
python -m designpulse.cli analyze App.jsx --format markdown --output report.md

# Export as JSON for CI/CD integration
python -m designpulse.cli analyze ./components --format json --output report.json

# Interactive mode with export options
python -m designpulse.cli analyze dashboard.html --interactive
```

### Design Style Commands

```bash
# List all available design styles
python -m designpulse.cli styles list

# Show detailed style information
python -m designpulse.cli styles show premium

# Interactive style explorer
python -m designpulse.cli styles explore
```

### AI Agent Skill Generation

```bash
# Generate a SKILL.md for Claude Code / Cursor
python -m designpulse.cli skill --style premium --output SKILL.md

# Interactive style selection
python -m designpulse.cli skill
```

### Demo

```bash
# Run a demo analysis with sample AI-generated code
python -m designpulse.cli demo
```

---

## 📖 Detailed Usage Guide

### Analysis Dimensions

| Dimension | Weight | What It Checks |
|-----------|--------|---------------|
| 🎨 Color Harmony | 20% | Palette diversity, CSS variables, color consistency |
| ✏️ Typography | 15% | Custom fonts, type scale, font pairing |
| 📐 Spacing & Layout | 20% | Responsive design, spacing scale, content width |
| 👁️ Visual Hierarchy | 15% | Shadow usage, visual depth, element prominence |
| 👆 Interaction Design | 15% | Transitions, hover states, easing functions |
| 🔄 Consistency | 10% | Design tokens, border-radius system, naming |
| ♿ Accessibility | 15% | Alt text, focus states, contrast, ARIA attributes |
| 🚀 Modern Feel | 10% | Anti-patterns, emoji usage, contemporary patterns |

### Scoring System

| Grade | Score Range | Meaning |
|-------|------------|---------|
| **A** | 90-100 | Excellent design quality |
| **B** | 80-89 | Good with minor improvements needed |
| **C** | 70-79 | Acceptable, several issues to address |
| **D** | 60-69 | Below average, significant improvements needed |
| **F** | 0-59 | Poor design quality, major overhaul recommended |

### Design Style Presets

| Style | Description | Best For |
|-------|-------------|----------|
| ✨ Minimalist | Clean, whitespace-driven, purposeful restraint | SaaS dashboards, documentation, portfolios |
| 🔨 Brutalist | Raw, bold, monospace, high-contrast | Creative agencies, experimental projects |
| 💎 Premium | Luxury-inspired, serif headings, rich depth | E-commerce, luxury brands, finance |
| 🫧 Neomorphism | Soft extruded elements, tactile feel | Mobile apps, settings panels, tools |
| 🔮 Glassmorphism | Frosted glass, backdrop blur, vibrant | Modern landing pages, music apps, social |
| 🌿 Warm Earth | Organic, nature-inspired, terracotta tones | Lifestyle brands, food, wellness, travel |

### Supported File Types

- `.html` / `.htm` — HTML files
- `.css` — Stylesheets
- `.jsx` / `.tsx` — React components
- `.vue` — Vue single-file components
- `.svelte` — Svelte components
- `.scss` / `.less` — CSS preprocessors

### Export Formats

```bash
# Terminal (default) — colored, visual output
python -m designpulse.cli analyze file.html

# Markdown — for documentation and code review
python -m designpulse.cli analyze file.html --format markdown

# JSON — for CI/CD integration and automation
python -m designpulse.cli analyze file.html --format json

# HTML — standalone report, shareable
python -m designpulse.cli analyze file.html --format html
```

---

## 💡 Design Philosophy & Roadmap

### Why DesignPulse?

As AI coding tools become ubiquitous, the quality bar for frontend code has paradoxically lowered. AI agents produce functional but visually homogenous UIs — the same blue gradients, the same card grids, the same rounded corners. DesignPulse exists to raise that bar.

### Design Principles

1. **Zero Dependencies** — Works everywhere Python runs, no installation friction
2. **Actionable Over Academic** — Every issue comes with a concrete fix suggestion
3. **Style-Agnostic** — Doesn't push one aesthetic; helps you achieve YOUR chosen style
4. **AI-Agent Friendly** — Exportable as skill files for AI coding agents

### Roadmap

- [ ] **v1.1** — React/Vue component-specific analysis rules
- [ ] **v1.2** — Tailwind CSS class-level analysis
- [ ] **v1.3** — CI/CD GitHub Action integration
- [ ] **v2.0** — VS Code extension
- [ ] **v2.1** — MCP Server for AI agent integration
- [ ] **v2.2** — Custom rule configuration via YAML

---

## 📦 Installation & Deployment

### From Source

```bash
git clone https://github.com/gitstq/DesignPulse-CLI.git
cd DesignPulse-CLI
pip install .
# Now use: designpulse analyze <file>
```

### As a Script (No Install)

```bash
git clone https://github.com/gitstq/DesignPulse-CLI.git
cd DesignPulse-CLI
python -m designpulse.cli analyze <file>
```

### Development

```bash
git clone https://github.com/gitstq/DesignPulse-CLI.git
cd DesignPulse-CLI

# Run tests
python -m unittest tests.test_designpulse -v

# Run directly
python -m designpulse.cli demo
```

### Compatibility

| Platform | Python 3.8 | Python 3.9 | Python 3.10 | Python 3.11 | Python 3.12 | Python 3.13 |
|----------|-----------|-----------|------------|------------|------------|------------|
| Windows | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| macOS | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Linux | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

---

## 🤝 Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Quick Contribution Steps

1. Fork the repository
2. Create a feature branch (`git checkout -b feat/my-feature`)
3. Make your changes
4. Run tests (`python -m unittest tests.test_designpulse -v`)
5. Commit with conventional format (`feat: add new detection rule`)
6. Push and open a Pull Request

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Built with ❤️ by [DesignPulse Team](https://github.com/gitstq)**

**Powered by pure Python — zero dependencies, infinite possibilities**

</div>

---

<a id="简体中文"></a>

## 🎉 项目介绍

DesignPulse-CLI 是一款**零依赖、纯Python**实现的命令行工具，专门用于分析前端代码（HTML、CSS、JSX、TSX、Vue、Svelte）中常见的AI生成设计质量问题。

### 解决的痛点

AI编码工具（Claude Code、Cursor、Copilot等）虽然能生成功能正确的代码，但产出的UI往往千篇一律、缺乏设计感。常见问题包括：
- 🎨 滥用默认Tailwind蓝色（`#3B82F6`）
- 🔵 所有元素都做成圆形（`border-radius: 50%`）
- 📐 千篇一律的居中三列卡片网格
- 🌈 泛滥的蓝紫渐变
- 🚫 缺少悬停状态、焦点轮廓和过渡动画

### 解决方案

DesignPulse 扫描你的代码，检测这些反模式，从**8个维度**评估设计质量，并提供**可操作的改进建议**，让你的UI从平庸走向专业。

### ✨ 核心特性

- 🔍 **17+反模式检测** — 识别AI生成代码中的常见设计异味
- 📊 **8维度评分** — 色彩和谐、排版、间距、层级、交互、一致性、无障碍、现代感
- 🎨 **6套设计风格预设** — 极简主义、粗野主义、高端视觉、新拟态、毛玻璃、暖色大地
- 📋 **4种导出格式** — 终端、Markdown、JSON、HTML
- 🤖 **AI代理技能导出** — 为Claude Code/Cursor/Codex生成`SKILL.md`文件
- 🖥️ **精美TUI界面** — 带动画进度条的交互式终端界面
- 📁 **批量分析** — 递归分析整个目录
- 🌍 **多语言支持** — 完整国际化（英文/简中/繁中）
- ⚡ **零依赖** — 纯Python标准库
- 🧪 **27个单元测试** — 完善的测试覆盖

---

## 🚀 快速开始

### 环境要求
- Python 3.8 或更高版本
- 无需任何外部依赖

### 安装

```bash
# 克隆仓库
git clone https://github.com/gitstq/DesignPulse-CLI.git
cd DesignPulse-CLI

# 或通过pip安装
pip install .
```

### 基本使用

```bash
# 分析单个文件
python -m designpulse.cli analyze index.html

# 递归分析整个目录
python -m designpulse.cli analyze ./src --recursive

# 导出为Markdown报告
python -m designpulse.cli analyze App.jsx --format markdown --output report.md

# 导出为JSON用于CI/CD集成
python -m designpulse.cli analyze ./components --format json --output report.json

# 交互式模式
python -m designpulse.cli analyze dashboard.html --interactive
```

### 设计风格命令

```bash
# 列出所有可用设计风格
python -m designpulse.cli styles list

# 查看风格详情
python -m designpulse.cli styles show premium

# 交互式风格浏览器
python -m designpulse.cli styles explore
```

### AI代理技能生成

```bash
# 为Claude Code/Cursor生成SKILL.md
python -m designpulse.cli skill --style premium --output SKILL.md

# 交互式选择风格
python -m designpulse.cli skill
```

### 演示

```bash
# 运行演示分析
python -m designpulse.cli demo
```

---

## 📖 详细使用指南

### 分析维度

| 维度 | 权重 | 检测内容 |
|------|------|---------|
| 🎨 色彩和谐 | 20% | 调色板多样性、CSS变量、色彩一致性 |
| ✏️ 排版 | 15% | 自定义字体、字号体系、字体搭配 |
| 📐 间距与布局 | 20% | 响应式设计、间距体系、内容宽度 |
| 👁️ 视觉层级 | 15% | 阴影使用、视觉深度、元素突出度 |
| 👆 交互设计 | 15% | 过渡动画、悬停状态、缓动函数 |
| 🔄 一致性 | 10% | 设计令牌、圆角系统、命名规范 |
| ♿ 无障碍 | 15% | Alt文本、焦点状态、对比度、ARIA属性 |
| 🚀 现代感 | 10% | 反模式检测、Emoji使用、当代设计模式 |

### 设计风格预设

| 风格 | 描述 | 适用场景 |
|------|------|---------|
| ✨ 极简主义 | 简洁、留白驱动、克制设计 | SaaS仪表板、文档站、作品集 |
| 🔨 粗野主义 | 原始、大胆、等宽字体、高对比 | 创意机构、实验性项目 |
| 💎 高端视觉 | 奢华风格、衬线标题、丰富层次 | 电商、奢侈品牌、金融 |
| 🫧 新拟态 | 柔和凸出元素、触感设计 | 移动应用、设置面板、工具类 |
| 🔮 毛玻璃 | 磨砂玻璃、背景模糊、鲜艳色彩 | 现代落地页、音乐应用、社交 |
| 🌿 暖色大地 | 有机自然风、赤陶色调 | 生活方式品牌、美食、健康、旅行 |

---

## 💡 设计理念与迭代规划

### 为什么做DesignPulse？

随着AI编码工具的普及，前端代码的质量门槛反而降低了。AI代理产出功能正确但视觉同质化的UI——同样的蓝色渐变、同样的卡片网格、同样的圆角。DesignPulse的存在就是为了提高这个门槛。

### 迭代规划

- [ ] **v1.1** — React/Vue组件级分析规则
- [ ] **v1.2** — Tailwind CSS类级别分析
- [ ] **v1.3** — CI/CD GitHub Action集成
- [ ] **v2.0** — VS Code扩展
- [ ] **v2.1** — MCP Server AI代理集成
- [ ] **v2.2** — YAML自定义规则配置

---

## 📦 安装与部署

```bash
# 从源码安装
git clone https://github.com/gitstq/DesignPulse-CLI.git
cd DesignPulse-CLI
pip install .

# 或直接作为脚本运行（无需安装）
python -m designpulse.cli analyze <文件路径>
```

### 兼容环境

| 平台 | Python 3.8 | 3.9 | 3.10 | 3.11 | 3.12 | 3.13 |
|------|-----------|-----|------|------|------|------|
| Windows | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| macOS | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Linux | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

---

## 🤝 贡献指南

欢迎贡献！请参阅 [CONTRIBUTING.md](CONTRIBUTING.md) 了解详情。

---

## 📄 开源协议

本项目基于 **MIT 协议**开源 — 详见 [LICENSE](LICENSE) 文件。

---

<a id="繁體中文"></a>

## 🎉 專案介紹

DesignPulse-CLI 是一款**零依賴、純Python**實現的命令列工具，專門用於分析前端程式碼（HTML、CSS、JSX、TSX、Vue、Svelte）中常見的AI生成設計品質問題。

### 解決的痛點

AI編碼工具（Claude Code、Cursor、Copilot等）雖然能生成功能正確的程式碼，但產出的UI往往千篇一律、缺乏設計感。常見問題包括：
- 🎨 濫用預設Tailwind藍色（`#3B82F6`）
- 🔵 所有元素都做成圓形（`border-radius: 50%`）
- 📐 千篇一律的置中三列卡片網格
- 🌈 泛濫的藍紫漸層
- 🚫 缺少懸停狀態、焦點輪廓和過渡動畫

### 解決方案

DesignPulse 掃描你的程式碼，偵測這些反模式，從**8個維度**評估設計品質，並提供**可操作的改進建議**，讓你的UI從平庸走向專業。

### ✨ 核心特性

- 🔍 **17+反模式偵測** — 識別AI生成程式碼中的常見設計異味
- 📊 **8維度評分** — 色彩和諧、排版、間距、層級、互動、一致性、無障礙、現代感
- 🎨 **6套設計風格預設** — 極簡主義、粗野主義、高端視覺、新擬態、毛玻璃、暖色大地
- 📋 **4種匯出格式** — 終端、Markdown、JSON、HTML
- 🤖 **AI代理技能匯出** — 為Claude Code/Cursor/Codex生成`SKILL.md`檔案
- 🖥️ **精美TUI介面** — 帶動畫進度條的互動式終端介面
- 📁 **批次分析** — 遞迴分析整個目錄
- 🌍 **多語言支援** — 完整國際化（英文/簡中/繁中）
- ⚡ **零依賴** — 純Python標準庫
- 🧪 **27個單元測試** — 完善的測試覆蓋

---

## 🚀 快速開始

### 環境需求
- Python 3.8 或更高版本
- 無需任何外部依賴

### 安裝

```bash
# 克隆倉庫
git clone https://github.com/gitstq/DesignPulse-CLI.git
cd DesignPulse-CLI

# 或透過pip安裝
pip install .
```

### 基本使用

```bash
# 分析單個檔案
python -m designpulse.cli analyze index.html

# 遞迴分析整個目錄
python -m designpulse.cli analyze ./src --recursive

# 匯出為Markdown報告
python -m designpulse.cli analyze App.jsx --format markdown --output report.md

# 匯出為JSON用於CI/CD整合
python -m designpulse.cli analyze ./components --format json --output report.json

# 互動式模式
python -m designpulse.cli analyze dashboard.html --interactive
```

### 設計風格命令

```bash
# 列出所有可用設計風格
python -m designpulse.cli styles list

# 查看風格詳情
python -m designpulse.cli styles show premium

# 互動式風格瀏覽器
python -m designpulse.cli styles explore
```

### AI代理技能生成

```bash
# 為Claude Code/Cursor生成SKILL.md
python -m designpulse.cli skill --style premium --output SKILL.md

# 互動式選擇風格
python -m designpulse.cli skill
```

### 演示

```bash
# 執行演示分析
python -m designpulse.cli demo
```

---

## 📖 詳細使用指南

### 分析維度

| 維度 | 權重 | 偵測內容 |
|------|------|---------|
| 🎨 色彩和諧 | 20% | 調色板多樣性、CSS變數、色彩一致性 |
| ✏️ 排版 | 15% | 自訂字體、字號體系、字體搭配 |
| 📐 間距與佈局 | 20% | 響應式設計、間距體系、內容寬度 |
| 👁️ 視覺層級 | 15% | 陰影使用、視覺深度、元素突出度 |
| 👆 互動設計 | 15% | 過渡動畫、懸停狀態、緩動函數 |
| 🔄 一致性 | 10% | 設計令牌、圓角系統、命名規範 |
| ♿ 無障礙 | 15% | Alt文字、焦點狀態、對比度、ARIA屬性 |
| 🚀 現代感 | 10% | 反模式偵測、Emoji使用、當代設計模式 |

### 設計風格預設

| 風格 | 描述 | 適用場景 |
|------|------|---------|
| ✨ 極簡主義 | 簡潔、留白驅動、克制設計 | SaaS儀表板、文件站、作品集 |
| 🔨 粗野主義 | 原始、大膽、等寬字體、高對比 | 創意機構、實驗性專案 |
| 💎 高端視覺 | 奢華風格、襯線標題、豐富層次 | 電商、奢侈品牌、金融 |
| 🫧 新擬態 | 柔和凸出元素、觸感設計 | 行動應用、設定面板、工具類 |
| 🔮 毛玻璃 | 磨砂玻璃、背景模糊、鮮豔色彩 | 現代落地頁、音樂應用、社交 |
| 🌿 暖色大地 | 有機自然風、赤陶色調 | 生活方式品牌、美食、健康、旅行 |

---

## 💡 設計理念與迭代規劃

### 為什麼做DesignPulse？

隨著AI編碼工具的普及，前端程式碼的品質門檻反而降低了。AI代理產出功能正確但視覺同質化的UI——同樣的藍色漸層、同樣的卡片網格、同樣的圓角。DesignPulse的存在就是為了提高這個門檻。

### 迭代規劃

- [ ] **v1.1** — React/Vue元件級分析規則
- [ ] **v1.2** — Tailwind CSS類級別分析
- [ ] **v1.3** — CI/CD GitHub Action整合
- [ ] **v2.0** — VS Code擴充功能
- [ ] **v2.1** — MCP Server AI代理整合
- [ ] **v2.2** — YAML自訂規則配置

---

## 📦 安裝與部署

```bash
# 從原始碼安裝
git clone https://github.com/gitstq/DesignPulse-CLI.git
cd DesignPulse-CLI
pip install .

# 或直接作為腳本執行（無需安裝）
python -m designpulse.cli analyze <檔案路徑>
```

### 相容環境

| 平台 | Python 3.8 | 3.9 | 3.10 | 3.11 | 3.12 | 3.13 |
|------|-----------|-----|------|------|------|------|
| Windows | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| macOS | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Linux | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

---

## 🤝 貢獻指南

歡迎貢獻！請參閱 [CONTRIBUTING.md](CONTRIBUTING.md) 了解詳情。

---

## 📄 開源協議

本專案基於 **MIT 協議**開源 — 詳見 [LICENSE](LICENSE) 檔案。

---

<div align="center">

**Built with ❤️ by [DesignPulse Team](https://github.com/gitstq)**

**Powered by pure Python — zero dependencies, infinite possibilities**

</div>
