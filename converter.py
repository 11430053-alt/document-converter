import time
import logging
from abc import ABC, abstractmethod
from functools import wraps

# 建立日誌記錄器
logger = logging.getLogger("ConverterFramework")

def logging_decorator(func):
    """
    【作業要求：5 pts】功能日誌裝飾器
    用來計算轉換花了多少時間，並用 DEBUG 等級記錄下來。
    """
    @wraps(func)
    def wrapper(self, input_data: str, *args, **kwargs):
        class_name = self.__class__.__name__
        formats = " -> ".join(self.supported_formats)
        
        logger.debug(f"⏳ [{class_name}] 開始處理 ({formats})，輸入長度: {len(input_data)} 字元")
        start_time = time.perf_counter()
        
        try:
            result = func(self, input_data, *args, **kwargs)
            elapsed = (time.perf_counter() - start_time) * 1000
            logger.debug(f"✅ [{class_name}] 處理完成，輸出長度: {len(result)} 字元，耗時: {elapsed:.2f} 毫秒")
            return result
        except Exception as e:
            logger.error(f"❌ [{class_name}] 執行期間崩潰: {str(e)}")
            raise e
    return wrapper

class Converter(ABC):
    """
    【作業要求：10 pts】抽象基底類別
    """
    @abstractmethod
    def convert(self, input_data: str) -> str:
        pass

    @property
    @abstractmethod
    def supported_formats(self) -> tuple[str, str]:
        pass

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self.supported_formats[0]} -> {self.supported_formats[1]})"

    def __eq__(self, _o: object) -> bool:
        if not isinstance(_o, Converter):
            return False
        return self.supported_formats == _o.supported_formats