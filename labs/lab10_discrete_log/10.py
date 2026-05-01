# 10. Решение степенного (показательного) сравнения
import ex9
from mainClass import Functions
mt = Functions()
def first_solution():
    print("Решение сравнения a^x = b(mod m)")
    a = int(input("Введите a: "))
    b = int(input("Введите b: "))
    m = int(input("Введите m: "))
    print(f"Вы ввели: {a}^x = {b}(mod {m})")
    a = mt.number_in_module(a, m)
    b = mt.number_in_module(b, m)
    print(f"Ваше сравнение в нормальном виде: {a}^x = {b}(mod {m})")
    fi = mt.Eiler(m)
    g = ex9.find_primitive_root(m)
    system = ex9.generate_reduced_residue_system(g, m)
    print(f"ind{a}*x = ind{b}(mod {fi})")
    for key, value in system.items():
        if key == a:
            a_new = value
            break
    for key, value in system.items():
        if key == b:
            b_new = value
            break
    print(f"{a_new}*x = {b_new}(mod {fi})")
    nod = mt.gcd_extended(a_new, fi)[0]
    # print(nod)
    if b_new % nod == 0:
      a_new = a_new // nod
      b_new = b_new // nod
      m_new = fi // nod
      a_inv = mt.modular_inverse(a_new, m_new)
      a_new = mt.number_in_module(a_new*a_inv, m_new)
      b_new = mt.number_in_module((b_new * a_inv), m_new)
      print(f"x = {b_new}(mod{m_new})")
      print(f"Ответ: {b_new} + {m_new}k, k принадл Z")
    else:
        print("Нет решения")

def second_solution():
    print("Решение сравнения n*x^a = b(mod m)")
    n = int(input("Введите n: "))
    a = int(input("Введите a: "))
    b = int(input("Введите b: "))
    m = int(input("Введите m: "))
    print(f"Вы ввели: {n}*x^{a} = {b}(mod {m})")
    n = mt.number_in_module(n, m)
    a = mt.number_in_module(a, m)
    b = mt.number_in_module(b, m)
    print(f"Ваше сравнение в нормальном виде: {n}*x^{a} = {b}(mod {m})")
    fi = mt.Eiler(m)
    g = ex9.find_primitive_root(m)
    system = ex9.generate_reduced_residue_system(g, m)
    if n!=1:
       n_inv = mt.modular_inverse(n, m)
       n = mt.number_in_module(n * n_inv, m)
       b = mt.number_in_module(b * n_inv, m)
       print(f"{n}*x^{a} = {b}(mod {m})")
       print(f"{a}*ind x = ind{b}(mod {fi})")
    else:
        print(f"{a}*ind x = ind{b}(mod {fi})")
    
    nod = mt.gcd_extended(a, fi)[0]
    for key, value in system.items():
        if key == b:
            b_new = value
            break
    if b_new % nod == 0:
      a = a // nod
      b_new = b_new // nod
      m_new = fi // nod
      a_inv = mt.modular_inverse(a, m_new)
      a = mt.number_in_module(a*a_inv, m_new)
      b_new = mt.number_in_module((b_new * a_inv), m_new)
      print(f"Ответ: {g}^({b_new}+{m_new}*k), k принадл Z")
    else:
       print("Нет решения")


while True:
   print("1. Решить уравнение формата a^x = b(mod m)")
   print("2. Решить уравнение формата n*x^a = b(mod m)")
   print("3. Выход")
   choice = input("Выберите действие: ")
   if choice == '1':
    first_solution()
   elif choice == '2':
    second_solution()
   elif choice == '3':
    break
   else:
    print("Нету такова, выберите другое.")