# def speak(msg):
#     print("----------")
#     print(msg)
#     print("----------")
# # speak('msg')

# def greet(name, msg):
#     print(f'我叫{name}，我想说话在下面：')
#     speak(msg)
#     print('嗯，我想说的结束了')
# greet('小王', 'hello')

# 函数嵌套调用测试2
def tast1():
    print('进入 test1 函数')
    tast2()
    print('退出 test1 函数')
def tast2():
        print('进入 test2 函数')
        tast3()
        print('退出 test2 函数')
def tast3():
            print('进入 test3 函数')
            print('***正在执行 test3 函数')
            print('退出 test3 函数')
tast1()