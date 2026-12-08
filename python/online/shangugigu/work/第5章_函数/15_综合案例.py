# 函数综合案例：健身挑战赛程序
# 需求：完成一个健身挑战赛程序。
# 1. 定义 calc_total 函数，用于统计总运动量（参数：多天的运动数据）。
# 2. 定义 calc_avg 函数，用于统计平均运动量（参数：总运动量 和 天数）。
# 3. 定义 check_success 函数，用于反馈挑战是否成功（参数：总运动量 和 目标运动量）。
# 4. 定义 main 函数，用于启动一场挑战赛（参数：比赛标题 和 比赛持续天数）。
def calc_total(*nums):
    return sum(nums)# 求和
#思路：首先定义一个函数，在最后将用户填写的那几天的数字全部加起来

def calc_avg(total, days=3):
    return total / days# 求平均
#思路：把运动总量除以天数，得到平均值，只是求平均每天的运动量

def check_success(total, goal=120):
    #总运动量大于120时
    if total >= goal:
        return '恭喜，挑战成功！' 
    else:
        return '请继续努力！'
#思路：比大小

def main(title, duration, goal = 120):
    print(f'【{title}】【{duration}天】✊️挑战赛（请输入每天的数量）')
    num1 = int(input('第1天:'))
    num2 = int(input('第2天:'))
    num3 = int(input('第3天:'))
    total = calc_total(num1, num2, num3)#计算总数
    avg = calc_avg(total, duration)#计算平均值
    result = check_success(total, goal)#判断挑战是否成功,用result接收判断是否成功的返回值
    print(f'【{title}】运动【{duration}天】总结')
    print(f'总数：{total}，平均值：{avg:.1f}')
    print(result)
#思路：首先输出main调用时传入的参数(比赛标题和天数)
#接着输出并获取三天的运动分别运动了多少
#然后以total接受由calc_total函数计算的总运动量
#以avg接受由calc_avg函数计算出的平均运动量
#接着以result接受由check_success函数判断是否成功的返回值

main('健身挑战赛', 3)