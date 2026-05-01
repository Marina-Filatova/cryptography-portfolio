# 3. Каноническое разложение числа на простые множители (с помощью алгоритмов,
# которые вы готовили на доклады) + приложить презентацию
def prime_factorization(n):
#   """
#   Вычисляет каноническое разложение числа на простые множители.

#   Args:
#     n: Целое число, которое нужно разложить.

#   Returns:
#     Словарь, где ключи - простые множители,
#     а значения - их кратности.
#   """

  factors = {}
  i = 2
  while i * i <= n:
    while n % i == 0:
      if i in factors:
        factors[i] += 1
      else:
        factors[i] = 1
      n //= i
    i += 1

  if n > 1:
    factors[n] = 1

  return factors

# Ввод числа
n = int(input("Введите число: "))

# Вычисление канонического разложения
factors = prime_factorization(n)

# Вывод результата
print(f"Каноническое разложение {n}: ", end="")
first = True
for prime, count in factors.items():
  if first:
    first = False
  else:
    print(" * ", end="")
  print(f"{prime}^{count}", end="")