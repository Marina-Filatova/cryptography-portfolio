from sympy import symbols, Poly, div, gcd, gcdex

x = symbols('x')
f = Poly(x**3 + 2*x**2 + 6*x + 4, x)
g = Poly(x**2 + 5*x +1, x)
m = 7  # Модуль

q, r = div(f, g)
print("Частное:", q)
print("Остаток:", r)
def modulo_operation(a, m):
    a = a % m
    if a < 0:
        a += m
    return a

q_coeffs = [modulo_operation(coeff, m) for coeff in q.all_coeffs()]
r_coeffs = [modulo_operation(coeff, m) for coeff in r.all_coeffs()]

q_mod = Poly(q_coeffs, x)
r_mod = Poly(r_coeffs, x)

print("Частное (по модулю", m, "):", q_mod)
print("Остаток (по модулю", m, "):", r_mod)
# f1 = Poly(x**5 +2*x**4 -3*x**3 - x**2 + x - 2, x)
# g1 = Poly(x**2 - 1, x)
# print(gcd(f1, g1))
# print(div(f1, g1))