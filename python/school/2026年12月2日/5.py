from datetime import datetime

def clock_in(employee_name, input_time):
    """
    员工上班打卡函数

    :param employee_name: 员工姓名 (字符串)
    :param input_time: 打卡时间 (字符串，格式如 "08:55" 或 "09:15")
    :return: 是否迟到 (布尔值，True表示迟到，False表示正常)
    """
    current_time = datetime.strptime(input_time, "%H:%M")
    
    standard_time = datetime.strptime("09:00", "%H:%M")
    
    is_late = current_time > standard_time
    
    status = "迟到" if is_late else "正常出勤"
    print(f"员工 [{employee_name}] 打卡时间: {input_time}，状态: {status}")
    
    return is_late

#测试
print("--- 打卡系统测试开始 ---")
# 测试正常打卡
# result1 = clock_in("浮士德", "08:55")
# print(f"返回值: {result1}\n")
clock_in("浮士德", "08:55")

# 测试迟到打卡
# result2 = clock_in("罗佳", "09:15")
# print(f"返回值: {result2}\n")
clock_in("罗佳", "09:15")

# 测试刚好9点打卡
# result3 = clock_in("默尔索", "09:00")
# print(f"返回值: {result3}")
clock_in("默尔索", "09:00")