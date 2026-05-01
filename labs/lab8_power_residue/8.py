# нахождение вычета a^k(mod m) для простого и составного m
from ex7 import CRT_Solver
mt = CRT_Solver()
print("Нахождение вычета формата a^k(mod m)")
a = int(input("Введите a: "))
k = int(input("Введите k: "))
m = int(input("Введите m: "))
print(f"Вы ввели: {a}^{k}(mod {m})")
prime = mt.is_prime(m)
if prime: 
    print("m - простое")
    if mt.gcd_extended(a, m)[0] != 1:
        print("(a, m) =/= 1. Нет решений")
    else:
        k_new = mt.number_in_module(k, m-1)
        res = mt.number_in_module(a**k_new, m) # вычет a^k(mod m) для простого m
        print(f"Ответ: {a}^{k}(mod {m}) = {res}")
else:
    print("m - составное")
    factors = mt.get_primes_only(mt.prime_factorization(m))
    ki = []
    b_s = []
    for factor in factors:
        ki.append(mt.number_in_module(k, factor - 1))
    
    for i in range(len(factors)):
        factor = factors[i]
        ki_val = ki[i]
        # Вычисляем a**ki по модулю factor
        if ki_val == 0:
            b_s.append(0)
        else:
            b_s.append(mt.number_in_module(a**ki_val, factor))

    mt.b = b_s
    mt.m = factors
    # Решаем систему
    result = mt.solve()
    print(f"Ответ: {a}^{k}(mod {m}) = {result}")

    


