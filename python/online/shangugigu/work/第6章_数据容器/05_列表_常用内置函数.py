# 1.使用内置的sorted 函数，返回一个排序后的新容器(不改变原容器，默认顺序:从小到大)
nums = [23, 11, 32, 30, 17]
sorted_nums = sorted(nums)
print(nums)  # 原容器不变
print(sorted_nums)
sorted_nums = sorted(nums, reverse=True)
print(sorted_nums)
# nums = [23, 11, 32, 30, 17,"淼九清"]#会报错
# numa = ['淼九清','焱无浊','森恒生']#按Unicode进行排序

# 2.使用内置的 1en函数，获取容器中元素的总数量，返回值是:元素总数量。
nums_len = [23, 11, 32, 30, 17, [1, 2, 3]]
print(len(nums_len))

# 3.使用内置的max 函数，获取容器中的最大值，返回值是:最大值。
nums_max1 = [23, 11, 32, 30, 17]
nums_max2 = (23, 11, 32, 30, 17)
print(max(nums_max2))
print(max(nums_max1))

# 4.使用内置的min函数，获取容器中的最小值，返回值是:最小值。

# 5.使用内置的sum 函数，对容器中的数据进行求和(元素只能是数值)
