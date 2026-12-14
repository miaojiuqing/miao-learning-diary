# 1.使用index 方法，查找指定元素在列表中第一次出现的下标，返回值是:元素下标。
fruits = ["香蕉", "苹果", "橙子", "香蕉"]
resuies = fruits.index("香蕉")
print(resuies)

# 2.使用count 方法，统计某个元素在列表中出现的次数，返回值是:元素出现的次数。
bilibili = [22, 22, 33, 33, 33]
resuies = bilibili.count(22)
print(resuies)

# 3.使用reverse 方法，对列表进行反转(会改变原列表)
num = [1, 2, 3, 4, 5, 6, 7, 8, 9]
num.reverse()
print(num)
# 4.使用 sort 方法，对列表排序(默认从小到大)，若想从大到小，可以将reverse参数设为True。
# 列表中同时存在字符串和数字就会报错
nums = [9, 12, 6, 7, 4, 54, 674, 56]
nums.sort(reverse=True)
print(nums)
nums.sort(reverse=False)
print(nums)
# 4.3若列表中的元素:都是字符串，则按照字符串的unicode编码大小进行排序
chain = ["淼九清", "焱无浊", "森空净"]
chain.sort()
print(chain)


# 所有列表方法不会深入到里层结构
