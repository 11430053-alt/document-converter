import sys
import os
import logging

# 基礎日誌配置：設定為 INFO 等級，讓終端機輸出乾淨漂亮
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")

# 🔥 核心關鍵：必須先引入 converters 包！
# 這樣 Python 才會去執行裡面的 __init__.py，各個工人才會戴上 @register 帽子向中心報到。
import converters
from pipeline import convert, ConverterError

def main():
    # 檢查參數數量是否足夠（程式名 + 檔案路徑 + 目標格式）
    if len(sys.argv) < 3:
        print("\n❌ 錯誤：請提供正確的指令參數！")
        print("💡 使用方式：python main.py <輸入檔案路徑> <目標格式>")
        print("💡 範例：python main.py data.json html5\n")
        sys.exit(1)

    file_path = sys.argv[1]
    target_fmt = sys.argv[2].lower()

    # 檢查使用者的檔案是否存在
    if not os.path.exists(file_path):
        print(f"\n❌ 錯誤：找不到指定的檔案 '{file_path}'，請確認路徑是否正確！\n")
        sys.exit(1)

    # 【作業規格要求】：自動從副檔名偵測來源格式
    _, ext = os.path.splitext(file_path)
    source_fmt = ext.replace(".", "").lower()

    # 讀取檔案內容
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            input_data = f.read()
    except Exception as e:
        print(f"❌ 錯誤：讀取檔案時發生異常: {e}")
        sys.exit(1)

    # 呼叫全自動大腦進行轉換
    try:
        output_result = convert(input_data, source_fmt, target_fmt)
        
        # 完美印出成果
        print("\n" + "=" * 25 + " ✨ 轉換成果呈現 ✨ " + "=" * 25)
        print(output_result)
        print("=" * 66 + "\n")
        
    except ConverterError as e:
        print(f"\n⚠️  轉換失敗（業務邏輯錯誤）：{e}\n")
    except Exception as e:
        print(f"\n💥 系統發生未預期崩潰：{e}\n")

if __name__ == "__main__":
    main()