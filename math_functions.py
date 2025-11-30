# math_functions.py
def calculate(x, y):
    if x > 0 and y > 0:
        return x + y  # 分支1：两数均为正数
    elif x < 0 or y < 0:
        return x - y  # 分支2：至少一个负数
    else:
        return 0      # 分支3：至少一个为0