import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "sales_data.csv")

# ==================== 项目1:字典生成数据并保存CSV ====================
data = {
    'order_id': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'customer': ['A', 'B', 'C', 'A', 'B', 'C', 'D', 'E', 'F', 'G'],
    'product': ['Laptop', 'Mouse', 'Keyboard', 'Laptop', 'Mouse', 'Mouse', 'Monitor', 'Keyboard', 'Laptop', 'Mouse'],
    'quantity': [1, 2, 1, 1, 3, 2, 1, 1, 1, 20],
    'price': [1200, 25, 45, 1200, 25, 25, 300, 45, 1200, 25],
    'sales_date': ['2024-01-01', '2024-01-02', '2024-01-02', '2024-01-03',
                   '2024-01-03', '2024-01-04', '2024-01-05', '2024-01-05',
                   '2024-01-06', '2024-01-07']
}

df = pd.DataFrame(data)
df.to_csv(CSV_PATH, index=False, encoding='utf-8-sig')
print("【项目1】CSV文件已生成，原始数据:")
print(df, "\n")

# ==================== 项目2:导入CSV，添加重复行与缺失值 ====================
df = pd.read_csv(CSV_PATH)
# 追加2条重复行
df = pd.concat([df, df.iloc[[1, 2]]], ignore_index=True)
# 将第5、8行价格设为空值
df.loc[[4, 7], 'price'] = None
print("【项目2】添加重复行与缺失值后的数据:")
print(df, "\n")

# ==================== 项目3:数据清洗（缺失值+去重） ====================
print("【项目3】数据清洗")
print("缺失值统计:")
print(df.isnull().sum(), "\n")

# 缺失值填充0 + 删除重复行 + 重置索引
df['price'] = df['price'].fillna(0)
df = df.drop_duplicates().reset_index(drop=True)
print("清洗后数据:")
print(df, "\n")

# ==================== 项目4:描述性统计 ====================
print("【项目4】描述性统计结果:")
print(df.describe().round(2), "\n")

# ==================== 项目5:按产品分组统计 ====================
df['amount'] = df['quantity'] * df['price']
product_stats = df.groupby('product').agg(
    总销量=('quantity', 'sum'),
    平均单价=('price', 'mean'),
    总销售额=('amount', 'sum'),
    订单数=('order_id', 'count')
).round(2)

print("【项目5】按产品分组统计结果:")
print(product_stats)
