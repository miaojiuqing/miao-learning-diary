def statistics(num_list, decimal_places=2):
    """
    计算列表的最大值、最小值、平均值和总和
    
    :param num_list: 包含数字的列表
    :param decimal_places: 保留的小数位数,默认为2
    :return: 返回一个包含4个元素的元组 (最大值, 最小值, 平均值, 总和)
    """
    if not num_list:
        raise ValueError("列表不能为空")

    max_val = max(num_list)
    min_val = min(num_list)
    sum_val = sum(num_list)
    # 计算平均值并按要求保留小数位
    avg_val = round(sum_val / len(num_list), decimal_places)

    return max_val, min_val, avg_val, sum_val


# --- 调用函数进行测试 ---
my_list = [12, 45, 78, 23, 56, 89, 34]

# 使用解包方式接收返回的4个值
m_max, m_min, m_avg, m_sum = statistics(my_list)

print(f"列表数据: {my_list}")
print(f"最大值: {m_max}")
print(f"最小值: {m_min}")
print(f"平均值: {m_avg}")
print(f"总和: {m_sum}")

print("-" * 30)

m_max, m_min, m_avg, m_sum = statistics([1, 2, 3], decimal_places=3)
print(f"列表 [1, 2, 3] 的平均值 (保留3位小数): {m_avg}")