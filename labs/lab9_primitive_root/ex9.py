# 9. Нахождение первообразного корня (образующего элемента) и формирование с его
# помощью приведенной системы вычетов

from mainClass import Functions
import math
def is_primitive_root(g, p):
 mt = Functions()
#  """Проверяет, является ли g первообразным корнем по модулю p."""
 if not mt.gcd_extended(g, p)[0]:
  return False
 for i in range(1, p - 1):
  if pow(g, i, p) == 1:
   return False
 return True

def find_primitive_root(p):
 """Находит первообразный корень по модулю p."""
 if p == 2:
  return 1
 for g in range(2, p):
  if is_primitive_root(g, p):
   return g
 return None

def generate_reduced_residue_system(g, p):
 """Формирует приведенную систему вычетов по модулю p с помощью g."""
 reduced_system = {}
 for i in range(p - 1):
  reduced_system[pow(g, i, p)] = i # Сохраняем соответствие между значением и индексом
 return reduced_system

import math

# Введите модуль p
# p = int(input("Введите модуль p: "))

# # Находим первообразный корень g
# g = find_primitive_root(p)

# if g is not None:
#  print(f"Первообразный корень по модулю {p}: {g}")

#  # Формируем приведенную систему вычетов
#  reduced_system = generate_reduced_residue_system(g, p)
#  print(f"Приведенная система вычетов по модулю {p}: {reduced_system}")

#  # Введите индекс, для которого хотите найти значение
#  index = int(input("Введите индекс: "))

#  # Проверяем, есть ли такой индекс в приведенной системе вычетов
#  if index in reduced_system.values():
#   # Находим значение по ключу (индексу)
#   for key, value in reduced_system.items():
#    if key == index:
#     print(f"Значение, соответствующее индексу {index}: {value}")
#     break
#  else:
#   print(f"Индекс {index} не найден в приведенной системе вычетов.")
# else:
#  print(f"Первообразный корень по модулю {p} не существует.")
