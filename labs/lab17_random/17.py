import math
import random

def lcm_generator(seed, a, c, m):
    """Генератор псевдослучайных чисел методом линейной конгруэнтности."""
    x = seed
    while True:
        x = (a * x + c) % m
        yield x / m


def gcd(a, b):
    """Наибольший общий делитель (НОД) двух чисел."""
    while b:
        a, b = b, a % b
    return a


def prime_factors(n):
    """Все простые делители числа n."""
    i = 2
    factors = set()
    while i * i <= n:
        while n % i == 0:
            factors.add(i)
            n //= i
        i += 1
    if n > 1:
        factors.add(n)
    return factors


def find_good_params(m, max_iterations=1000):
    """Ищет хорошие параметры a и c, не гарантируя максимальный период."""
    if m % 2 == 0:
        m //= 2
        while m % 2 == 0:
            m //= 2  # Убираем множители 2 из m

    if m <= 1:
        return None

    factors = prime_factors(m)
    
    
    for _ in range(max_iterations):
        a = random.randrange(1, m)
        if all((a - 1) % p == 0 for p in factors): 
            for c in range(1, m, 100): 
                if gcd(c, m) == 1:
                    return (a, c)
    return None


# Пример использования:
m = 100  # Для больших m  поиск может занять много времени

params = find_good_params(m)
if params:
    a, c = params
    print(f"Найдены параметры: a = {a}, c = {c}, m = {m}")
    generator = lcm_generator(seed=12345, a=a, c=c, m=m)
    output_string = " ".join(map(str, [next(generator) for _ in range(50)]))
    print("Псевдослучайные числа:", output_string)
else:
    print(f"Не удалось найти подходящие параметры для m = {m}")


