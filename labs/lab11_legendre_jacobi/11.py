# 11. Нахождение символа Лежандра и символа Якоби
from mainClass import Functions
mt = Functions()
def legendre(a, p): 
    if a >= p or a < 0:
        return legendre(a % p, p)
    elif a == 0 or a == 1:
        return a
    elif a == 2:
        if p % 8 == 1 or p % 8 == 7:
            return 1
        else:
            return -1
    elif a == p - 1:
        if p % 4 == 1:
            return 1
        else:
            return -1
    elif not mt.is_prime(a):
        factors = mt.get_primes_only(mt.prime_factorization(a))
        product = 1
        for pi in factors:
            product *= legendre(pi, p)
        return product
    else:
        if ((p - 1) / 2) % 2 == 0 or ((a - 1) / 2) % 2 == 0:
            return legendre(p, a)
        else:
            return (-1) * legendre(p, a)

def jacobi(a, n):
        assert(n > a > 0 and n%2 == 1)
        t = 1
        while a != 0:
            while a % 2 == 0:
                a /= 2
                r = n % 8
                if r == 3 or r == 5:
                    t = -t
            a, n = n, a
            if a % 4 == n % 4 == 3:
                t = -t
            a %= n
        if n == 1:
            return t
        else:
            return 0


print("Нахождение символа Лежандра и символа Якоби a (mod b)")
a = int(input("Введите a: "))
b = int(input("Введите b: "))
mt = Functions()
if mt.is_prime(b):
    print("Символ Лежандра: ", legendre(a, b))
else:
    print("Символ Якоби: ", jacobi(a, b))


