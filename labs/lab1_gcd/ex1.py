# # 1. нахождение НОД и его линейного разложения по расширенному алгоритму Эвклида
def gcd_extended(num1, num2):
    if num1 == 0:
        return (num2, 0, 1)
    else:
        div, x, y = gcd_extended(num2 % num1, num1)
    return (div, y - (num2 // num1) * x, x)

# Ввод двух целых чисел
a = int(input("Введите первое целое число: "))
b = int(input("Введите второе целое число: "))
res = gcd_extended(a, b)
print(f"\nНОД({a}, {b}) = {res[0]}")
print(f"Линейное разложение: {a} * {res[1]} + {b} * {res[2]} = {res[0]}")
