import logging
import time
from collections import deque
from functools import reduce
from typing import List, Tuple
from converter import Converter
from registry import ConverterRegistry

logger = logging.getLogger("ConverterFramework")

# 定義作業規定的自訂異常體系
class ConverterError(Exception): pass
class UnsupportedFormatError(ConverterError): pass
class PipelineError(ConverterError): pass

class Pipeline:
    """
    【作業要求：15 pts】組合管道流 (Pipeline Component)
    負責檢查工人相容性，並用函數式編程 reduce 串聯執行。
    """
    def __init__(self, converters: List[Converter]):
        if not converters:
            raise PipelineError("【建立失敗】管道內空空如也，無法建立生產線！")
        
        # 嚴格相容性驗證：第 N 個工人的輸出格式必須等於第 N+1 個工人的輸入格式
        for i in range(len(converters) - 1):
            current_out = converters[i].supported_formats[1]
            next_in = converters[i+1].supported_formats[0]
            if current_out != next_in:
                raise PipelineError(
                    f"【相容性錯誤】無法將 {converters[i].__class__.__name__} 的輸出格式({current_out}) "
                    f"對接到 {converters[i+1].__class__.__name__} 的輸入格式({next_in})！"
                )
        self.converters = converters

    def run(self, input_data: str) -> str:
        """利用 reduce 將前一個工人的輸出資料，做為下一個工人的輸入，一路傳接球下去"""
        return reduce(lambda data, conv: conv.convert(data), self.converters, input_data)


def resolve_chain(registry: ConverterRegistry, source_fmt: str, target_fmt: str) -> Pipeline:
    """
    【作業要求：15 pts】BFS 短路徑演算法與函數式封裝
    """
    if source_fmt == target_fmt:
        raise PipelineError("出錯：來源格式與目標格式相同，不需轉換。")

    available_pairs = registry.list_pairs()
    
    # BFS 佇列：存放 (當前格式節點, 走到這所累積的 (from, to) 軌跡列表)
    queue = deque([(source_fmt, [])])
    visited = {source_fmt}
    
    found_path: List[Tuple[str, str]] = None

    while queue:
        curr_node, current_path = queue.popleft()

        if curr_node == target_fmt:
            found_path = current_path
            break

        # 使用函數式風格的列表推導式取代 mutation-heavy 迴圈，找出所有鄰近可走的下一步
        next_steps = [(v, current_path + [(u, v)]) for u, v in available_pairs if u == curr_node and v not in visited]
        
        for next_fmt, next_path in next_steps:
            visited.add(next_fmt)
            queue.append((next_fmt, next_path))

    if found_path is None:
        logger.error(f"【路由失敗】從 {source_fmt} 到 {target_fmt} 沒有任何可達成的轉換路徑！")
        raise UnsupportedFormatError(f"系統不支援將 {source_fmt} 轉換為 {target_fmt} 格式。")

    # 【規格書指定特規】：必須使用 reduce 來從 BFS 找到的路線中建構出 Pipeline 實例
    converters_list = reduce(
        lambda acc, pair: acc + [registry.get_converter(pair[0], pair[1])],
        found_path,
        []
    )
    return Pipeline(converters_list)


def convert(input_data: str, source_fmt: str, target_fmt: str) -> str:
    """
    【作業要求】單一公共入口點 (The single public entry point)
    """
    registry = ConverterRegistry()
    
    # 檢查是否有直達車，如果沒有，依作業規定要觸發 WARNING 等級日誌
    if not registry.get_converter(source_fmt, target_fmt):
        logger.warning(f"⚠️  [警告] 未發現從 {source_fmt} 直達 {target_fmt} 的轉換器！即將自動啟動多級路由搜尋...")

    logger.info(f"🚀 轉換任務啟動：準備將資料從 [{source_fmt}] 轉換為 [{target_fmt}]")
    
    start_time = time.perf_counter()
    try:
        # 透過大腦演算法找出完美的 Pipeline 生産線
        pipeline = resolve_chain(registry, source_fmt, target_fmt)
        
        route_str = " -> ".join([c.__class__.__name__ for c in pipeline.converters])
        logger.info(f"🗺️  [路由成功] 解析出最佳流水線：{route_str}")
        
        # 開始運作生產線
        result = pipeline.run(input_data)
        
        elapsed_time = time.perf_counter() - start_time
        logger.info(f"✨ 轉換成功完成！總共耗時：{elapsed_time:.4f} 秒。")
        return result
        
    except Exception as e:
        logger.error(f"💥 轉換任務不幸失敗，原因：{str(e)}")
        raise