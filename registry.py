import logging
from typing import Dict, Tuple, Set

logger = logging.getLogger("ConverterFramework")

class ConverterRegistry:
    """
    【作業要求：10 pts】單例註冊中心 (Singleton Lookup Table)
    利用 __new__ 確保全系統只會誕生一個名冊實例。
    """
    _instance = None
    _table: Dict[Tuple[str, str], object] = {}

    def __new__(cls, *args, **kwargs):
        # 如果老祖宗還沒誕生過，就生一個；生過的話，直接回傳同一個
        if not cls._instance:
            cls._instance = super().__new__(cls, *args, **kwargs)
            cls._table = {}
        return cls._instance

    def register(self, converter):
        """將實例化後的工人塞入名冊字典中"""
        pair = converter.supported_formats
        self._table[pair] = converter
        logger.info(f"【註冊成功】工人 {converter.__class__.__name__} 報到，負責：{pair[0]} -> {pair[1]}")

    def get_converter(self, source_fmt: str, target_fmt: str):
        """依據需求尋找對應的直接轉換工人"""
        return self._table.get((source_fmt, target_fmt))

    def list_pairs(self) -> Set[Tuple[str, str]]:
        """
        【作業要求】列出目前名冊上所有可以用的格式配對組合
        這非常重要，等一下圖形搜尋演算法 (BFS) 找路時一定要用它。
        """
        return set(self._table.keys())


def register(cls):
    """
    【作業要求：10 pts】類別裝飾器 (Class Decorator)
    當工人種類被 Python 載入時，自動幫他「實例化(生出實體)」，並自動塞進註冊中心。
    """
    registry = ConverterRegistry()
    instance = cls()              # 自動實例化
    registry.register(instance)   # 自動向中心報到
    return cls                    # 原封不動回傳這個類別