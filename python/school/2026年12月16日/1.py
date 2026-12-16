class BankAccount:
    """银行账号类,实现存款、取款、登录和余额查询功能。"""

    def __init__(self, accountOwner, username, password, balance=0):
        """
        初始化银行账号对象。
        :param accountOwner: 账户所有者姓名(公有属性)
        :param username: 登录用户名(私有属性)
        :param password: 登录密码(私有属性)
        :param balance: 初始余额(私有属性,默认为0)
        """
        self.accountOwner = accountOwner  # 公有属性：账户拥有者,可直接访问
        self.__username = username  # 私有属性：登录用户名,类外不易直接访问
        self.__password = password  # 私有属性：登录密码
        self.__balance = balance  # 私有属性：存储余额

    def login(self, username, password):
        """
        登录验证。同时校验用户名和密码,两者都正确才返回True。
        :param username: 输入的用户名
        :param password: 输入的密码
        :return: 验证结果 (True/False)
        """
        if self.__username == username and self.__password == password:
            return True
        else:
            return False

    def get_balance(self):
        """
        查询当前余额。提供受控的余额读取入口。
        :return: 当前余额
        """
        return self.__balance

    def deposit(self, amount):
        """
        存款。校验金额为正后,再修改私有余额。
        :param amount: 存款金额
        """
        if amount > 0:
            self.__balance += amount
            print(f"存款成功,存入 {amount}。当前余额: {self.__balance}")
        else:
            print("存款失败：金额必须为正数。")

    def withdraw(self, amount):
        """
        取款。依次校验金额为正、余额充足,再扣款。
        :param amount: 取款金额
        """
        if amount > 0:
            if amount <= self.__balance:
                self.__balance -= amount
                print(f"取款成功,取出 {amount}。当前余额: {self.__balance}")
            else:
                print("取款失败：余额不足。")
        else:
            print("取款失败：金额必须为正数。")


if __name__ == "__main__":
    print("--- 创建银行账号 ---")
    # 创建一个银行账号实例
    # 账户所有者: 淼九清, 用户名: miaojiuqing, 密码: 123456, 初始余额: 1000
    my_account = BankAccount("淼九清", "miaojiuqing", "123456", 1000)
    print(f"账户所有者是: {my_account.accountOwner}")  # 访问公有属性
    # print(f"用户名是: {my_account.__username}") # 尝试访问私有属性会报错,演示私有化

    print("\n--- 测试登录功能 ---")
    # 测试正确登录
    if my_account.login("miaojiuqing", "123456"):
        print("登录成功：用户名和密码均正确。")
    else:
        print("登录失败。")

    # 测试错误用户名
    if my_account.login("lisi", "123456"):
        print("登录成功。")
    else:
        print("登录失败：用户名错误。")

    # 测试错误密码
    if my_account.login("miaojiuqing", "654321"):
        print("登录成功。")
    else:
        print("登录失败：密码错误。")

    print("\n--- 测试查询余额功能 ---")
    current_balance = my_account.get_balance()
    print(f"当前余额为: {current_balance}")

    print("\n--- 测试存款功能 ---")
    # 正常存款(正数)
    my_account.deposit(500)
    # 非法存款(负数)
    my_account.deposit(-100)
    # 非法存款(零)
    my_account.deposit(0)

    print("\n--- 测试取款功能 ---")
    # 正常取款(金额正且余额充足)
    my_account.withdraw(200)
    # 非法取款(金额正但余额不足)
    my_account.withdraw(2000)  # 此时余额为1300,取款2000会失败
    # 非法取款(负数)
    my_account.withdraw(-50)
    # 非法取款(零)
    my_account.withdraw(0)

    print("\n--- 最终状态 ---")
    print(f"账户所有者: {my_account.accountOwner}")
    print(f"最终余额: {my_account.get_balance()}")
