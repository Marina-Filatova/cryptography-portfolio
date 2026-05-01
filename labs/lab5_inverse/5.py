# 5. нахождение обратного элемента в Zm
from mainClass import Functions

mt=Functions()
def modular_inverse(a, m):
        # """
        # Вычисляет обратный элемент a в кольце Zm.

        # Args:
        # a: Целое число.
        # m: Модуль.

        # Returns:
        # Обратный элемент a в Zm, если он существует, иначе None.
        # """
        gcd, x, _ = mt.gcd_extended(a, m)
        if gcd == 1:
            return x % m
        else:
            return None

# Ввод числа
n = int(input("Введите число: "))
m = int(input("Введите модуль: "))

print(modular_inverse(n, m))