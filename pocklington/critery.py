import math

def gcd(x, y):
    """Вычисление НОД."""
    while y != 0:
        t = y
        y = x % y
        x = t
    return x

def is_prime(n):
    """Проверка числа на простоту."""
    if n <= 1:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def main():
    n = int(input("Введите число: "))
    n -= 1  # т.к. большинство формул задействуют n-1

    # Поиск простых делителей
    q = 0
    for i in range(1, n + 1):
        if n % i == 0:
            if is_prime(i) and i > (math.sqrt(n) - 1) and i != n:
                print(f"Выбран делитель {i}")
                q = i

    # Проверка условия 1
    b_one = False
    for a in range(2, n+1):
        f_a = 1
        for i in range(n):
            f_a *= a
            f_a %= (n + 1)
        if f_a == 1:
            b_one = True
            print(f"a = {a}")
            break

    # Если нет простых делителей, то число составное
    if q == 0:
        print("N - составное")
        return

    # Проверка условия 2
    b_two = False
    f_nq = (n) / q
    for a in range(2, n):
        i_anq = pow(a, f_nq) - 1
        if gcd(n+1, i_anq) == 1:
            b_two = True
            print(f"НОД = {gcd(n+1, i_anq)}")
            break

    print("Условие 1", "выполнено!" if b_one else "не выполнено!")
    print("Условие 2", "выполнено!" if b_two else "не выполнено!")

    if b_one and b_two:
        print("N - простое.")
    else:
        print("N - составное.")

if __name__ == "__main__":
    main()
