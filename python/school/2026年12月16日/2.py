from abc import ABC, abstractmethod


# 1. 定义抽象基类 Animal
class Animal(ABC):
    def __init__(self, name, age, species):
        self.name = name
        self.age = age
        self.species = species

    def eat(self):
        print(f"{self.name}正在吃东西")

    def sleep(self):
        print(f"{self.name}正在睡觉")

    def show_info(self):
        print(f"动物信息: 姓名={self.name}, 年龄={self.age}, 种类={self.species}")

    @abstractmethod
    def make_sound(self):
        pass


# 2. 定义 Mammal 类，继承 Animal
class Mammal(Animal):
    def __init__(self, name, age, species, fur_color):
        super().__init__(name, age, species)
        self.fur_color = fur_color

    def make_sound(self):
        print(f"{self.name}发出哺乳动物的声音(哺乳~)")

    def nurse(self):
        print(f"{self.name}正在哺乳幼崽")

    def show_info(self):
        super().show_info()
        print(f"  毛发颜色: {self.fur_color}")


# 3. 定义 Bird 类，继承 Animal
class Bird(Animal):
    def __init__(self, name, age, species, wing_span):
        super().__init__(name, age, species)
        self.wing_span = wing_span

    def make_sound(self):
        print(f"{self.name}发出鸟叫声(咕咕 嘎嘎！)")

    def fly(self):
        print(f"{self.name}正在飞翔，翼展{self.wing_span}米")

    def show_info(self):
        super().show_info()
        print(f"  翼展: {self.wing_span}米")


# 4. 主程序执行
if __name__ == "__main__":
    zoo_animals = []
    # 创建5个实例放入列表(2只哺乳动物，3只鸟类)
    zoo_animals.append(Mammal("狮子", 5, "猫科动物", "金黄色"))
    zoo_animals.append(Bird("老鹰", 3, "猛禽", 2.5))
    zoo_animals.append(Mammal("大象", 10, "长鼻目", "灰色"))
    zoo_animals.append(Bird("鹦鹉", 2, "鹦鹉科", 0.5))
    zoo_animals.append(Bird("高松灯", 4, "企鹅科", 0.6))

    flying_count = 0

    print("--- 动物园动物列表及行为 ---")
    for animal in zoo_animals:
        animal.show_info()  # 调用公共方法(多态)
        animal.eat()  # 调用公共方法
        animal.sleep()  # 调用公共方法
        animal.make_sound()  # 调用抽象方法(多态)

        if isinstance(animal, Bird):
            animal.fly()  # 鸟类特有方法
            flying_count += 1
        elif isinstance(animal, Mammal):
            animal.nurse()  # 哺乳类特有方法
        print("-" * 30)

    print(f"\n统计结果:动物园中共有 {flying_count} 只会飞的动物(鸟类)")
