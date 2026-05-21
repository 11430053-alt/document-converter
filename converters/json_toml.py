import json
import tomllib  # Python 3.11+ 內建的高階 TOML 解析庫
from converter import Converter, logging_decorator
from registry import register

@register
class JsonToToml(Converter):
    @property
    def supported_formats(self) -> tuple[str, str]:
        return ("json", "toml")
    
    @logging_decorator
    def convert(self, input_data: str) -> str:
        data = json.loads(input_data)
        return self._to_toml(data)

    def _to_toml(self, data: dict, prefix="") -> str:
        """遞迴將字典物件轉換為標準 TOML 格式字串"""
        lines = []
        simple_keys = {k: v for k, v in data.items() if not isinstance(v, dict)}
        nested_keys = {k: v for k, v in data.items() if isinstance(v, dict)}
        
        # 依 TOML 規範：一般鍵值必須排在巢狀表格前面
        for k, v in simple_keys.items():
            if isinstance(v, str):
                lines.append(f'{k} = "{v}"')
            elif isinstance(v, list):
                items = ", ".join([f'"{x}"' for x in v])
                lines.append(f'{k} = [{items}]')
                
        for k, v in nested_keys.items():
            table_name = f"{prefix}.{k}" if prefix else k
            lines.append(f"\n[{table_name}]")
            lines.append(self._to_toml(v, table_name))
            
        return "\n".join([line for line in lines if line.strip()])


@register
class TomlToJson(Converter):
    @property
    def supported_formats(self) -> tuple[str, str]:
        return ("toml", "json")
    
    @logging_decorator
    def convert(self, input_data: str) -> str:
        # 直接使用內建的神器功能秒殺解析
        data = tomllib.loads(input_data)
        return json.dumps(data, ensure_ascii=False)