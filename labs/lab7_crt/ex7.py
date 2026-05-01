from mainClass import Functions

class CRT_Solver(Functions):
 def __init__(self):
  self.b = [] # Список коэффициентов
  self.m = [] # Список модулей
  self.res = 0 # Результат решения

 def add_equation(self):
  while True:
   try:
    equation = input("Введите числа для сравнений по порядку для формата a*x= b (mod m): ")
    a, b, m = map(int, equation.split())
    if self.gcd_extended(a, m)[0] != 1:
     print("Коэффициент a и модуль m должны быть взаимно просты. Введите другое сравнение.")
     continue
    break
   except ValueError:
    print("Некорректный ввод. Пожалуйста, введите сравнение в указанном формате.")

  print(f"Добавлено сравнение: {a}x = {b} (mod {m})")
  b = b*self.modular_inverse(a, m)
  a = a*self.modular_inverse(a, m)
    # Обработка a и b по модулю m
  a = self.number_in_module(a, m)
  b = self.number_in_module(b, m)
  print(f"Сравнение в формате для решения: {a}x = {b} (mod {m})")
    # Добавление в списки
  self.b.append(b) # b
  self.m.append(m) # m

 def solve(self):
  n = len(self.b)
  M = 1
  for i in range(n):
   M *= self.m[i]

  self.res = 0
  for i in range(n):
   Mi = M // self.m[i]
   y = pow(Mi, -1, self.m[i])
   self.res += self.b[i] * Mi * y

  return self.res % M

# if __name__ == '__main__':
#  solver = CRT_Solver()
# while True:
#    print("1. Добавить уравнение")
#    print("2. Решить систему сравнений")
#    print("3. Выход")
#    choice = input("Выберите действие: ")

#    if choice == '1':
#     solver.add_equation()
#    elif choice == '2':
#     if solver.b and solver.m:
#      # Вывод системы сравнений
#      print("Система сравнений:")
#      for i in range(len(solver.b)):
#       print(f"x = {solver.b[i]} (mod {solver.m[i]})")
#      solution = solver.solve()
#      M = 1
#      for i in range(len(solver.b)): 
#        M *= solver.m[i]
#      print(f"Решение системы сравнений: {solution} + {M}*k, k принадлежит Z")
#     else:
#      print("Введите хотя бы одно сравнение.")
#    elif choice == '3':
#     break
#    else:
#     print("Неверный выбор.")