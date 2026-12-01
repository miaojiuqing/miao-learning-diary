def calc_total(*nums):#/ 计算总数
    '''
    计算总运动量

    :return: 总运动量
    :param nums: 每天的运动量(可变参数)
    '''
    #sum可对元组中的元素求和
    return sum(nums)

retuen = calc_total(1,1,1)#计算实参总和

print(retuen)#输出实参总和

def calcavg(pj,days):
    '''
    平均每天运动量

    :return: 平均每天运动量
    :param pj: 平均每天运动量
    :param days: 天数
    '''
def check_success(zy,my):
    '''
    挑战是否成功

    :return: 挑战是否成功
    :param zy: 总运动量
    :param my: 目标运动量
    '''
def main(title,chixu):
    '''
    主函数

    :param title: 运动计划标题
    :参数 chixu: 运动计划持续时间
    '''
    if chixu == 0:
        return 1
    else:
        main(title,chixu-1)
    print(f'第{chixu}天:',end='')
    td = int(input())
    print(f'{td}')

# main('仰卧起坐',3)