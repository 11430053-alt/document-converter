from html.parser import HTMLParser
from converter import Converter, logging_decorator
from registry import register

@register
class YamlToHtml(Converter):
    @property
    def supported_formats(self) -> tuple[str, str]:
        return ("yaml", "html5")
    
    @logging_decorator
    def convert(self, input_data: str) -> str:
        # 先轉回萬用字典，再做 HTML5 輸出
        from converters.toml_yaml import YamlToToml
        import tomllib
        toml_str = YamlToToml().convert(input_data)
        data = tomllib.loads(toml_str)
        return self._to_html(data)

    def _to_html(self, data: dict) -> str:
        """依據作業範例規格，精準遞迴建構 <dl><dt><dd> 與 <ul><li> 結構"""
        html = "<dl>"
        for k, v in data.items():
            html += f"<dt>{k}</dt><dd>"
            if isinstance(v, dict):
                html += self._to_html(v)
            elif isinstance(v, list):
                html += "<ul>" + "".join([f"<li>{item}</li>" for item in v]) + "</ul>"
            else:
                html += str(v)
            html += "</dd>"
        return html + "</dl>"


class HtmlToDictParser(HTMLParser):
    """使用 Python 內建標準庫，將 HTML5 的 <dl> 結構逆向還原回字典"""
    def __init__(self):
        super().__init__()
        self.stack = [{}]
        self.current_key = None
        self.in_list = False
        self.list_items = []

    def handle_starttag(self, tag, attrs):
        if tag == "dl" and self.current_key:
            new_dict = {}
            self.stack[-1][self.current_key] = new_dict
            self.stack.append(new_dict)
            self.current_key = None
        elif tag == "ul":
            self.in_list = True
            self.list_items = []

    def handle_endtag(self, tag):
        if tag == "dl" and len(self.stack) > 1:
            self.stack.pop()
        elif tag == "ul" and self.current_key:
            self.stack[-1][self.current_key] = self.list_items
            self.current_key = None
            self.in_list = False

    def handle_data(self, data):
        data = data.strip()
        if not data: return
        if self.in_list:
            self.list_items.append(data)
        elif self.current_key is None:
            self.current_key = data
        else:
            self.stack[-1][self.current_key] = data
            self.current_key = None


@register
class HtmlToYaml(Converter):
    @property
    def supported_formats(self) -> tuple[str, str]:
        return ("html5", "yaml")
    
    @logging_decorator
    def convert(self, input_data: str) -> str:
        parser = HtmlToDictParser()
        parser.feed(input_data)
        parsed_dict = parser.stack[0]
        
        # 借用隔壁 TomlToYaml 的引擎輸出成 YAML 字串
        from converters.toml_yaml import TomlToYaml
        return TomlToYaml()._to_yaml(parsed_dict)