# 6. решение сравнений (для простого и составного m)
# Если m - простое, то просто умножить на обратный элемент для a, если составное то залупа. Находим нод (a, m), проверяем, делит ли этот нод b. Делим все на НОД, умножаем на обратный для a по модулю
from mainClass import Functions
mt = Functions()

print("Решение сравнений формата a*x=b(mod m)")
a = int(input("Введите a: "))
b = int(input("Введите b: "))
m = int(input("Введите m: "))
print(f"Ваше сравнение: {a}x = {b}(mod {m})")
a = mt.number_in_module(a, m)
b = mt.number_in_module(b, m)
print(f"Ваше сравнение в нормальном виде: {a}x = {b}(mod {m})")
prime = mt.is_prime(m)
if prime: 
    print("m - простое")
    if mt.gcd_extended(a, m)[0] != 1:
        print("(a, m) =/= 1. Система не имеет решений")
    else:
        print(f"Решение: x = {mt.number_in_module(b*mt.modular_inverse(a, m), m)} + {m}k, k принадлежит Z")
else:
    print("m - составное")
    nod = mt.gcd_extended(a, m)[0]
    if b % nod == 0:
        print(f"НОД({a}, {m}) = {nod}, сравнение имеет {nod} решений от x до x + ({nod} - 1)*m")
        a = a//nod
        b = b//nod
        m = m//nod
        print(f"Решение: x = {mt.number_in_module(b*mt.modular_inverse(a, m), m)} + {m}k, k принадлежит Z")
    else:
        print(f"{nod} не является делителем для {b}. Решений нет")
