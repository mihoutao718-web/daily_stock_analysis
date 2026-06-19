"""技术分析模块"""

import logging
from typing import Dict, Optional

import pandas as pd

logger = logging.getLogger(__name__)


class TechnicalAnalyzer:
    """技术指标分析器"""

    def __init__(self):
        pass

    def add_ma(self, df: pd.DataFrame, periods: list = [5, 10, 20, 60]) -> pd.DataFrame:
        """添加移动平均线"""
        for p in periods:
            df[f"MA{p}"] = df["close"].rolling(window=p).mean()
        return df

    def add_macd(self, df: pd.DataFrame,
                 fast: int = 12, slow: int = 26, signal: int = 9) -> pd.DataFrame:
        """添加 MACD 指标"""
        ema_fast = df["close"].ewm(span=fast, adjust=False).mean()
        ema_slow = df["close"].ewm(span=slow, adjust=False).mean()
        df["DIF"] = ema_fast - ema_slow
        df["DEA"] = df["DIF"].ewm(span=signal, adjust=False).mean()
        df["MACD"] = 2 * (df["DIF"] - df["DEA"])
        return df

    def add_rsi(self, df: pd.DataFrame, period: int = 14) -> pd.DataFrame:
        """添加 RSI 指标"""
        delta = df["close"].diff()
        gain = delta.where(delta > 0, 0).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        rs = gain / loss
        df["RSI"] = 100 - (100 / (1 + rs))
        return df

    def analyze_all(self, df: pd.DataFrame) -> Dict[str, any]:
        """综合分析，返回信号字典"""
        df = self.add_ma(df)
        df = self.add_macd(df)
        df = self.add_rsi(df)
        return df.to_dict(orient="records")[-1] if len(df) > 0 else {}
