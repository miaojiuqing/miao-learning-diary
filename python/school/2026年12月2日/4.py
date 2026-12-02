import string
import random

def generate_captcha(length=6):
    """
    生成指定长度的随机验证码（数字+大小写字母）
    """
    characters = string.ascii_letters + string.digits
    
    captcha = ''.join(random.choice(characters) for _ in range(length))
    
    return captcha

my_captcha = generate_captcha()
print(f"生成的6位随机验证码: {my_captcha}")

print(f"生成的8位随机验证码: {generate_captcha(8)}")