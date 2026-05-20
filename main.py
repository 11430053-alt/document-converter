from registry import ConverterRegistry
from json_converter import JsonToTomlConverter
from csv_converter import CsvToJsonConverter  # 1. 引入我們剛寫好的 CSV 新工人

def initialize_system() -> ConverterRegistry:
    """
    【系統初始化】蓋好外交部，把兩位真工人都找來登記！
    """
    registry = ConverterRegistry()

    # 登記一號工人：JSON -> TOML
    json_worker = JsonToTomlConverter()
    registry.register(json_worker)

    # 2. 登記二號工人：CSV -> JSON
    csv_worker = CsvToJsonConverter()
    registry.register(csv_worker)
    
    return registry


def main():
    # 啟動中心，工人們都登記好了
    registry = initialize_system()

    print("=" * 50)
    print("🚀 頂級多國語系轉換系統：雙工人正式開工！")
    print("=" * 50)

    # --------------------------------------------------
    # 🔥 測試一：測試原本的 JSON 轉 TOML 工人
    # --------------------------------------------------
    json_input = '{"name": "Gemini", "is_ai": true, "version": 3.0}'
    print(f"\n📥 [測試一] 收到原始 JSON 資料：\n{json_input}")
    
    # 向中心要人
    worker1 = registry.get_converter("json", "toml")
    if worker1:
        print(f"📤 轉換成功的 TOML 成果：\n{worker1.convert(json_input)}")
    
    print("-" * 50)

    # --------------------------------------------------
    # 🔥 測試二：測試全新的 CSV 轉 JSON 工人
    # --------------------------------------------------
    # 模擬一段標準的 CSV 表格字串（第一行是欄位，第二行是資料）
    csv_input = "name,is_ai,version\nGemini,True,3.0"
    print(f"\n📥 [測試二] 收到原始 CSV 資料：\n{csv_input}")
    
    # 向中心要人（老闆點餐：我要 csv 轉 json）
    worker2 = registry.get_converter("csv", "json")
    if worker2:
        print(f"📤 轉換成功的 JSON 成果：\n{worker2.convert(csv_input)}")

    print("=" * 50)


if __name__ == "__main__":
    main()