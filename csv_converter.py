import csv
import json
import io
from converter import Converter

class CsvToJsonConverter(Converter):
    """
    第二個真正的功能工人：負責把 CSV 表格文字轉換成 JSON 陣列。
    """

    @property
    def supported_formats(self) -> tuple[str, str]:
        # 1. 伸出他的語言狗牌，申報：我是負責 (csv -> json) 的人！
        return ("csv", "json")

    def convert(self, input_data: str) -> str:
        # 2. 實作真實的 CSV 轉 JSON 動作
        try:
            # 將傳進來的純文字前後空格修剪乾淨
            clean_input = input_data.strip()
            
            # 【核心魔法 1】把純文字偽裝成「檔案物件」
            text_stream = io.StringIO(clean_input)
            
            # 【核心魔法 2】用 Python 的神奇讀卡機去讀取這台偽裝檔案
            csv_reader = csv.DictReader(text_stream)
            
            # 【核心魔法 3】把讀出來的一行行表格資料，變成 Python 的字典列表
            data_list = list(csv_reader)
            
            # 【核心魔法 4】將列表打包成漂亮的 JSON 字串回傳
            return json.dumps(data_list, indent=4, ensure_ascii=False)
            
        except Exception as e:
            return f"[錯誤] CSV 轉換失敗，原因：{str(e)}"