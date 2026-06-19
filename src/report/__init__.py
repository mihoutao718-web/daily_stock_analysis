"""报告生成模块"""

import logging
from datetime import datetime
from typing import Dict, List

logger = logging.getLogger(__name__)


class ReportGenerator:
    """分析报告生成器"""

    def generate_daily_report(self, analysis_results: Dict[str, Dict]) -> str:
        """生成每日分析报告

        Args:
            analysis_results: {code: analysis_data} 格式的分析结果

        Returns:
            Markdown 格式的报告文本
        """
        today = datetime.now().strftime("%Y-%m-%d")
        lines = [
            f"# 每日股票分析报告 ({today})",
            "",
            "## 大盘概览",
            "",
            "## 个股分析",
            "",
        ]

        for code, data in analysis_results.items():
            lines.extend([
                f"### {code}",
                "",
                f"- 最新价: {data.get('close', 'N/A')}",
                f"- 涨跌幅: {data.get('change_pct', 'N/A')}%",
                f"- RSI: {data.get('RSI', 'N/A')}",
                "",
            ])

        return "\n".join(lines)

    def save_report(self, content: str, filename: Optional[str] = None) -> str:
        """保存报告到文件"""
        if filename is None:
            filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
        logger.info(f"报告已保存: {filename}")
        return filename
