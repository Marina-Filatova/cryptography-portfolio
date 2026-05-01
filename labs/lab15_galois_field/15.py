from sympy import symbols, Poly, GF

x = symbols('x')
# Неприводимый многочлен над GF(2)
g = Poly(x**2 + x + 1, domain=GF(2))

# Элементы поля
field_elements = [Poly(0, x, domain=GF(2)), Poly(1, x,  domain=GF(2)), Poly(x, x, domain=GF(2)), Poly(x + 1, x, domain=GF(2))]


def print_table(op, title):
    print(f"{title}:")
    for i in range(len(field_elements)):
        row = []
        for j in range(len(field_elements)):
            result = op(field_elements[i], field_elements[j])
            row.append(result)
        print(row)

# Сложение в поле GF(2^2)
def add_poly(p1, p2):
    return (p1 + p2) % g

# Умножение в поле GF(2^2)
def mul_poly(p1, p2):
    return (p1 * p2) % g


# Вывод таблиц Кэли
print_table(add_poly, "Таблица Кэли для сложения")
print_table(mul_poly, "Таблица Кэли для умножения")