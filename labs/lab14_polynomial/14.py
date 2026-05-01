# from sympy import symbols, Poly, div, gcd, gcdex

# x = symbols('x')
# # f = Poly(x**5 + 2*x**4 + 4*x - 1, x)
# # g = Poly(x**3 + 2*x**2 - 2*x, x)
# f = Poly(x**5 - x**2 + x - 1, x)
# g = Poly(x**3 - x**2 + 1, x)
# m = 3  # Модуль

# q, r = div(f, g)
# print("Частное:", q)
# print("Остаток:", r)
# def modulo_operation(a, m):
#     a = a % m
#     if a < 0:
#         a += m
#     return a

# q_coeffs = [modulo_operation(coeff, m) for coeff in q.all_coeffs()]
# r_coeffs = [modulo_operation(coeff, m) for coeff in r.all_coeffs()]

# q_mod = Poly(q_coeffs, x)
# r_mod = Poly(r_coeffs, x)

# print("Частное (по модулю", m, "):", q_mod)
# print("Остаток (по модулю", m, "):", r_mod)
# # f1 = Poly(x**5 +2*x**4 -3*x**3 - x**2 + x - 2, x)
# # g1 = Poly(x**2 - 1, x)
# # print(gcd(f1, g1))
# # print(div(f1, g1))

# f1 = Poly(4*x**4 -2*x**3 + x**2 + 1, x)
# g1 = Poly(2*x**4 - x**3 + 2, x)
# print(gcd(f1, g1))
# print(gcdex(f1, g1))


from sympy import symbols, Poly, div, ZZ, gcdex

x = symbols('x')

def modulo_operation(a, m):
    a = a % m
    if a < 0:
        a += m
    return a

def modulo_poly(p, m):
    coeffs = [modulo_operation(coeff, m) for coeff in p.all_coeffs()]
    return Poly(coeffs, x)

def extended_gcd_poly_modulo_iterative(f, g, m):
    """
    Расширенный алгоритм Евклида для многочленов с модулем на каждом шаге с нормализацией коэффициентов.
    """
    if not isinstance(f, Poly) or not isinstance(g, Poly) or not isinstance(m, int):
        return None
    if m <= 1:
        return None

    if f.is_zero:
        return g, Poly(0, x), Poly(1, x)
    if g.is_zero:
        return f, Poly(1, x), Poly(0, x)

    r0, r1 = f, g
    s0, s1 = Poly(1, x), Poly(0, x)
    t0, t1 = Poly(0, x), Poly(1, x)

    while not r1.is_zero:
        q, r = div(r0, r1)
        r0, r1 = r1, modulo_poly(r, m)
        s0, s1 = s1, modulo_poly(s0 - q * s1, m)
        t0, t1 = t1, modulo_poly(t0 - q * t1, m)

    # Нормализация коэффициентов s0 и t0
    s0_coeffs = [modulo_operation(coeff, m) for coeff in s0.all_coeffs()]
    t0_coeffs = [modulo_operation(coeff, m) for coeff in t0.all_coeffs()]
    s0 = Poly(s0_coeffs, x)
    t0 = Poly(t0_coeffs, x)


    return r0, s0, t0


# # Примеры использования:
# f = Poly(x**5 +2*x**4 -3*x**3 - x**2 + x - 2, x)
# g = Poly(x**2 - 1, x)
# m = 3
# print(gcdex(f, g))
# d, a, b = extended_gcd_poly_modulo_iterative(f, g, m)

# print("НОД:", d)
# print("a:", a)
# print("b:", b)
# print(f"af + bg (mod {m}):", modulo_poly(a * f + b * g, m))  # Проверка


# f = Poly(x**5 +2*x**4 +  4*x - 1, x)
# g = Poly(x**3 +2*x**2 - 2*x, x)
# m = 5
f = Poly(x**3 + 2*x**2 + 6*x + 4, x)
g = Poly(x**2 + 5*x +1, x)
m = 7  # Модуль

print(gcdex(f, g))
d, a, b = extended_gcd_poly_modulo_iterative(f, g, m)

print("НОД:", d)
print("a:", a)
print("b:", b)
print(f"af + bg (mod {m}):", modulo_poly(a * f + b * g, m))  # Проверка

# f = Poly(x**2 + 1, x)
# g = Poly(x + 1, x)
# print(gcdex(f, g))
# m = 5
# d, a, b = extended_gcd_poly_modulo_iterative(f, g, m)
# print("НОД:", d)
# print("a:", a)
# print("b:", b)
# print(f"af + bg (mod {m}):", modulo_poly(a * f + b * g, m))  # Проверка

