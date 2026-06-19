"""项目配置模块"""

import os
from dotenv import load_dotenv

load_dotenv()

# 股票关注列表
WATCH_LIST = os.getenv("WATCH_LIST", "").split(",") if os.getenv("WATCH_LIST") else []

# 数据源
TUSHARE_TOKEN = os.getenv("TUSHARE_TOKEN", "")

# 通知配置
WECOM_WEBHOOK = os.getenv("WECOM_WEBHOOK", "")
DINGTALK_WEBHOOK = os.getenv("DINGTALK_WEBHOOK", "")

# 邮件配置
SMTP_SERVER = os.getenv("SMTP_SERVER", "")
SMTP_PORT = int(os.getenv("SMTP_PORT", "465"))
SMTP_USER = os.getenv("SMTP_USER", "")
SMTP_PASS = os.getenv("SMTP_PASS", "")
EMAIL_TO = os.getenv("EMAIL_TO", "")

# 技术分析参数
MA_PERIODS = [5, 10, 20, 60]
MACD_FAST = 12
MACD_SLOW = 26
MACD_SIGNAL = 9
RSI_PERIOD = 14
KDJ_K = 9
KDJ_D = 3
