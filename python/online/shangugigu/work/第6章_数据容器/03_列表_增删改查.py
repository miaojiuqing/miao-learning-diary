# 增
# 方法一:append
num = [0,1,2,3]
num.append(4)
print(num)

# 方法二：insert
num = [0,1,2,4]
num.insert(3,3)
print(num)

# 方法三：extend
n = [0,1,2]
n.extend("淼九清")
n.extend([3,4,5])
n.extend(range(6,10))
print(n)

# 删
print("删")
# 方法一：pop
dep = [0,1,2,3,4]
# dep.pop(0)
result = dep.pop(0)
# print(dep)
print(result)

# 方法二；remove
der = [0,1,0,2,3,4]
der.remove(0)
print(der)

# 方法三：clear
dec = [0,1,2,3,4]
dec.clear()
print(dec)

# 方法四：del
dell = [0,1,2,3,4]
del dell[0]
print(dell)

# 修改
num1 = [0,1,2,3,4]
num1[0] = 5
print(num1)

# 查询
num2 = [0,1,2,3,4]
print(num2[0])