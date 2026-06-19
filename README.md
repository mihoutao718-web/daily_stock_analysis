# 每日股票分析系统 📈

一个自动化的每日股票分析与监控工具，助力投资者做出更明智的决策。

## 功能特性

- **实时行情**：获取 A 股、港股、美股实时行情数据
- **技术分析**：集成多种技术指标（MA、MACD、RSI、KDJ 等）
- **每日简报**：自动生成每日市场分析与个股推荐
- **风险预警**：自定义价格、成交量等预警规则
- **可视化图表**：生成直观的 K 线图和技术指标图表
- **定时任务**：通过 GitHub Actions 实现每日自动运行

## 快速开始

### 前置要求

- Python 3.8+
- pip

### 安装

```bash
git clone https://github.com/mihoutao718-web/daily_stock_analysis.git
cd daily_stock_analysis
pip install -r requirements.txt
```

### 配置

1. 复制 `.env.example` 为 `.env`
2. 填入你的 API Key 等配置信息

### 运行

```bash
python main.py
```

## 项目结构

```
daily_stock_analysis/
├── main.py                 # 入口文件
├── config.py               # 配置文件
├── requirements.txt        # Python 依赖
├── .env.example            # 环境变量示例
├── .gitignore              # Git 忽略规则
├── src/
│   ├── data/              # 数据获取模块
│   ├── analysis/          # 分析模块
│   ├── report/            # 报告生成模块
│   └── notify/            # 通知推送模块
└── tests/                 # 测试用例
```

## GitHub Actions

本项目使用 GitHub Actions 实现每日自动运行：

- **每日简报**：每个交易日收盘后自动生成
- **周报汇总**：每周五收盘后自动生成周报
- **预警监控**：每 30 分钟检查一次预警条件

## 技术栈

- Python
- akshare / yfinance
- pandas / numpy
- matplotlib / mplfinance
- GitHub Actions

## 许可证

MIT
