from typing import Optional
from converter import Converter

class ConverterRegistry:
    """
    轉換器註冊中心（單例模式）。
    負責集中管理所有的轉換器，確保系統中只有一個註冊中心。
    """
    _instance = None

    def __new__(cls):
        # 如果還沒建立過實體，就建立一個，並準備一本空白名冊
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._registry = {}
        # 如果建立過了，就回傳原本那一個
        return cls._instance

    def register(self, converter: Converter) -> None:
        """
        將轉換器註冊到中心的名冊裡。
        """
        formats = converter.supported_formats
        self._registry[formats] = converter

    def get_converter(self, from_format: str, to_format: str) -> Optional[Converter]:
        """
        根據來源與目標格式，從名冊中找出對應的轉換器。
        找不到則回傳 None。
        """
        return self._registry.get((from_format, to_format))