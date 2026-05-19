import json
from converter import Converter

class JsonToTomlConverter(Converter):
    """
    真正的功能工人：負責把 JSON 字串轉換成 TOML 格式。
    它繼承了 Converter，所以必須遵守總部規定。
    """

    @property
    def supported_formats(self) -> tuple[str, str]:
        # 1. 乖乖掛上語言狗牌，老實申報：我是負責 (json -> toml) 的人！
        return ("json", "toml")

    def convert(self, input_data: str) -> str:
        # 2. 實作總部規定的翻譯動作
        try:
            # 先把傳進來的 JSON 字串解析成 Python 的字典
            data = json.loads(input_data)
            
            # 將字典手動轉換成簡單的 TOML 格式（鍵 = 值）
            toml_lines = []
            for key, value in data.items():
                if isinstance(value, str):
                    toml_lines.append(f'{key} = "{value}"')
                elif isinstance(value, bool):
                    toml_lines.append(f'{key} = {str(value).lower()}')
                else:
                    toml_lines.append(f'{key} = {value}')
            
            # 把每一行用換行符號接起來，變成一大字串回傳
            return "\n".join(toml_lines)
            
        except json.JSONDecodeError:
            return "[錯誤] 傳入的資料並不是合法的 JSON 格式，無法翻譯！"