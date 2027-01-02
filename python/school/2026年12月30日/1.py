# -*- coding: utf-8 -*-
# 实验六 文件的操作 —— 物联网传感器数据统计分析系统
import csv
import os
from collections import defaultdict
from statistics import mean

# ========== 全局配置(集中管理,便于修改) ==========
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "sensor.csv")
RESULT_PATH = os.path.join(BASE_DIR, "result.txt")

# 指标字段与中文名映射
METRICS = {
    "temperature": "温度",
    "humidity": "湿度",
    "air_quality": "空气质量"
}

# 正常阈值范围 (下限, 上限),None表示无限制
NORMAL_RANGES = {
    "temperature": (15, 35),
    "humidity": (30, 80),
    "air_quality": (80, None)
}

report_buffer = []  # 报告内容缓冲区


def emit(line):
    """统一输出:同时打印控制台 + 存入报告缓冲区"""
    print(line)
    report_buffer.append(line)


# ==================== 项目1+6:CSV数据读取与异常处理 ====================
def load_sensor_data(path):
    """
    项目1:读取CSV文件,完成数值类型转换
    项目6:全链路异常处理(文件不存在、表头错误、格式错误)
    """
    # 异常1:文件不存在
    if not os.path.exists(path):
        raise FileNotFoundError(f"找不到数据文件: {path}")

    expected_cols = set(METRICS.keys()) | {"date", "time", "device_id", "location"}
    records = []

    with open(path, "r", newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        # 异常2:表头不匹配
        if reader.fieldnames is None or not expected_cols.issubset(set(reader.fieldnames)):
            raise ValueError(f"CSV表头不匹配,当前表头: {reader.fieldnames}")

        for line_no, row in enumerate(reader, 2):
            # 去除首尾空格
            row = {k.strip() if k else k: v.strip() if v else v for k, v in row.items()}
            if not any(row.values()):
                continue
            # 异常3:数值转换失败
            try:
                for field in METRICS:
                    row[field] = float(row[field])
            except (KeyError, ValueError) as e:
                raise ValueError(f"第{line_no}行数据格式错误: {e}") from e
            records.append(row)

    if not records:
        raise ValueError("文件中无有效数据行")
    return records


# ==================== 项目1:基本信息统计 ====================
def calc_basic_stats(records):
    """统计温度、湿度、空气质量的最大值、最小值、平均值、变化范围"""
    result = {}
    for field, name in METRICS.items():
        values = [r[field] for r in records]
        max_v, min_v = max(values), min(values)
        result[name] = {
            "最大值": max_v,
            "最小值": min_v,
            "平均值": round(mean(values), 2),
            "变化范围": round(max_v - min_v, 2)
        }
    return result


# ==================== 项目2+3:通用分组统计 ====================
# 项目2:调用 group_avg(data, "device_id") 按设备分组
# 项目3:调用 group_avg(data, "location") 按位置分组
def group_avg(records, group_key):
    """按指定字段分组,计算温度、湿度平均值"""
    groups = defaultdict(list)
    for r in records:
        groups[r[group_key]].append(r)
    return {
        k: {
            "平均温度": round(mean(x["temperature"] for x in v), 2),
            "平均湿度": round(mean(x["humidity"] for x in v), 2),
            "数据量": len(v)
        }
        for k, v in groups.items()
    }


# ==================== 项目4:异常数据检测 ====================
def detect_anomalies(records):
    """按阈值识别异常数据,返回异常记录与原因"""
    anomalies = []
    for r in records:
        reasons = []
        for field, (low, high) in NORMAL_RANGES.items():
            val = r[field]
            if (low is not None and val < low) or (high is not None and val > high):
                reasons.append(f"{METRICS[field]}异常({val})")
        if reasons:
            anomalies.append((r, "、".join(reasons)))
    return anomalies


# ==================== 项目5:导出TXT报告 ====================
def export_report(basic_stats, device_stats, location_stats, anomalies):
    """将所有统计结果+实验总结写入 result.txt"""
    report_buffer.clear()

    emit("=" * 55)
    emit("物联网传感器数据统计分析报告")
    emit("=" * 55)

    # 项目1结果
    emit("\n【项目1 基本信息统计】")
    emit("-" * 40)
    for name, stats in basic_stats.items():
        emit(f"{name}:最大值={stats['最大值']} | 最小值={stats['最小值']} | "
             f"平均值={stats['平均值']} | 变化范围={stats['变化范围']}")

    # 项目2结果
    emit("\n【项目2 按设备ID分组统计】")
    emit("-" * 40)
    for dev, stat in sorted(device_stats.items()):
        emit(f"{dev}:平均温度={stat['平均温度']}℃ | 平均湿度={stat['平均湿度']}% | 共{stat['数据量']}条")

    # 项目3结果
    emit("\n【项目3 按房间位置分组统计】")
    emit("-" * 40)
    for loc, stat in sorted(location_stats.items()):
        emit(f"{loc}:平均温度={stat['平均温度']}℃ | 平均湿度={stat['平均湿度']}% | 共{stat['数据量']}条")

    # 项目4结果
    emit("\n【项目4 异常数据检测】")
    emit("-" * 40)
    if anomalies:
        emit(f"共检测到 {len(anomalies)} 条异常记录:")
        for i, (r, reason) in enumerate(anomalies, 1):
            emit(f"{i}. {r['device_id']}({r['location']}) {r['date']} {r['time']} → {reason}")
    else:
        emit("未检测到异常数据")

    # 实验总结
    emit("\n【实验总结】")
    emit("-" * 40)
    emit("1. 完成CSV文件读取与数值转换,掌握了文件打开、读取、关闭的基本操作。")
    emit("2. 实现了整体指标统计与多维度分组聚合,理解了数据处理的基本流程。")
    emit("3. 基于阈值规则完成异常检测,可快速定位超标传感器数据。")
    emit("4. 全流程加入异常处理,覆盖文件缺失、表头错误、格式异常等场景,提升程序健壮性。")
    emit("5. 最终将分析结果导出为txt报告,熟练掌握了文件写入操作。")
    emit("=" * 55)

    # 写入文件(项目6:写入异常捕获)
    try:
        with open(RESULT_PATH, "w", encoding="utf-8") as f:
            f.write("\n".join(report_buffer))
        print(f"\n✅ 报告已导出至: {RESULT_PATH}")
    except IOError as e:
        raise IOError(f"写入报告失败: {e}")


# ==================== 主程序入口 ====================
if __name__ == "__main__":
    try:
        # 项目0:路径检测
        print(f"当前工作目录:{os.getcwd()}")
        print(f"数据文件是否存在:{os.path.exists(CSV_PATH)}")

        data = load_sensor_data(CSV_PATH)               # 项目1+6
        basic = calc_basic_stats(data)                  # 项目1
        device = group_avg(data, "device_id")           # 项目2
        location = group_avg(data, "location")          # 项目3
        anomalies = detect_anomalies(data)              # 项目4
        export_report(basic, device, location, anomalies)  # 项目5+6

    # 项目6:全局异常兜底
    except Exception as e:
        print(f"\n❌ 程序运行出错:{e}")
