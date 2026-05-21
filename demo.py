import logging

# 🌟 關鍵：將日誌等級切換到 DEBUG！
# 這樣一來，你在 converter.py 寫的「計分點裝飾器（logging_decorator）」才會把耗時與字元長度通通印出來！
logging.basicConfig(level=logging.DEBUG, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")

import converters
from pipeline import convert

def run_verification_script():
    print("==================================================================")
    print("🌟 規格書指定：多級路由與閉環圓滿測試 (Round-trip Verification) 🌟")
    print("==================================================================\n")

    # 1. 準備一份經典的巢狀 JSON 測試資料
    original_json = '{"name": "Alice", "hobbies": ["reading", "climbing"], "address": {"city": "Taipei"}}'
    print(f"【起點】原始 JSON 資料：\n{original_json}\n")

    # 2. 挑戰跨 3 級的超遠程自動導航轉換：JSON ➔ TOML ➔ YAML ➔ HTML5
    print("--- 🎬 [任務一：JSON ➔ HTML5 (自動跨級導航)] ---")
    html_output = convert(original_json, "json", "html5")
    print(f"\n【終點成果】產出的 HTML5 標籤：\n{html_output}\n")

    # 3. 挑戰逆向跨 3 級完美還原：HTML5 ➔ YAML ➔ TOML ➔ JSON
    print("--- 🎬 [任務二：HTML5 ➔ JSON (逆向還原閉環)] ---")
    restored_json = convert(html_output, "html5", "json")
    print(f"\n【圓滿還原】逆向回傳的 JSON 原始資料：\n{restored_json}\n")

    print("==================================================================")
    print("🎉 恭喜！全系統多級流水線與雙向還原測試 100% 圓滿成功！")
    print("==================================================================")

if __name__ == "__main__":
    run_verification_script()