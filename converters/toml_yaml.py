import json
import tomllib
from converter import Converter, logging_decorator
from registry import register

@register
class TomlToYaml(Converter):
    @property
    def supported_formats(self) -> tuple[str, str]:
        return ("toml", "yaml")
    
    @logging_decorator
    def convert(self, input_data: str) -> str:
        data = tomllib.loads(input_data)
        return self._to_yaml(data)

    def _to_yaml(self, data: dict, indent=0) -> str:
        """遞迴產生標準 YAML 縮排格式"""
        lines = []
        spaces = "  " * indent
        for k, v in data.items():
            if isinstance(v, dict):
                lines.append(f"{spaces}{k}:")
                lines.append(self._to_yaml(v, indent + 1))
            elif isinstance(v, list):
                lines.append(f"{spaces}{k}:")
                for item in v:
                    lines.append(f"{spaces}  - {item}")
            else:
                lines.append(f"{spaces}{k}: {v}")
        return "\n".join(lines)


@register
class YamlToToml(Converter):
    @property
    def supported_formats(self) -> tuple[str, str]:
        return ("yaml", "toml")
    
    @logging_decorator
    def convert(self, input_data: str) -> str:
        # 針對作業規定資料模型設計的極簡高效 YAML 解析器
        res = {}
        parent_key = None
        
        for line in input_data.splitlines():
            if not line.strip(): continue
            indent = len(line) - len(line.lstrip())
            line = line.strip()
            
            if indent == 0:
                if ":" in line:
                    k, v = map(str.strip, line.split(":", 1))
                    if v: res[k] = v.strip('"')
                    else: parent_key = k
            elif indent == 2:
                if line.startswith("- "):
                    val = line[2:].strip().strip('"')
                    if parent_key not in res: res[parent_key] = []
                    res[parent_key].append(val)
                elif ":" in line:
                    k, v = map(str.strip, line.split(":", 1))
                    if parent_key not in res or not isinstance(res[parent_key], dict):
                        res[parent_key] = {}
                    res[parent_key][k] = v.strip('"')
                    
        # 借用隔壁 JsonToToml 的引擎輸出
        from converters.json_toml import JsonToToml
        return JsonToToml()._to_toml(res)