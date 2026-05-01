# 12.нахождение порядка всех элементов в группе Z+m , Z*m
from mainClass import Functions
mt = Functions()

def order(a, m):
    # """Вычисляет порядок элемента a в группе Z_m"""
    if mt.gcd_extended(a, m)[0] != 1: 
        return 0
    i = 1
    while (a * i) % m != 1:
        i += 1
    return i

def ordermul(a, m):
    # """Вычисляет порядок элемента a в мультипликативной группе Z*m."""
    phi = mt.Eiler(m)
      # Генерируем делители phi, используя prime_factorization
    factors = mt.prime_factorization(phi)
    divisors_phi = [1]
    for p, count in factors.items():
        new_divisors = []
        for div in divisors_phi:
            for i in range(count + 1):
                new_divisors.append(div * (p**i))
        divisors_phi = new_divisors
    divisors_phi.sort()

    for k in divisors_phi:
        if pow(a, k, m) == 1:
            return k
    # Важная часть:  если порядок не найден среди делителей phi,  проверим phi
    if pow(a, phi, m) == 1:
        return phi
    else:
        # Это должно быть сообщение об ошибке, потому что что-то пошло не так
        return None # Или поднять исключение
   

def Zplusgroup(m):
#    """Выводит порядок всех элементов в аддитивной группе Z+m"""
    m = int(m)
    print(f"Порядки элементов аддитивной группы Z+{m}:")
    for a in range(m):
        ord_a = m // mt.gcd_extended(a, m)[0] #Порядок элемента a в аддитивной группе Z_m
        print(f"Порядок элемента {a}: {ord_a}")
        

def Zdeggroup(m):
#  """Выводит порядок всех элементов в мультипликативной группе Z*m"""
    m = int(m)
    print(f"Порядки элементов мультипликативной группы Z*{m}:")
    for a in range(1, m):
        if mt.gcd_extended(a, m)[0] == 1: #Только для элементов взаимно простых с m
            ord_a = ordermul(a, m)
            print(f"Порядок элемента {a}: {ord_a}")
        else:
             print(f"Элемент {a} не принадлежит группе Z*{m}")

while True:
   print("1. Порядок всех элементов для группы Z+m")
   print("2. Порядок всех элементов для группы Z*m")
   print("3. Выход")
   choice = input("Выберите действие: ")
   try:
        if choice == '1':
            m = input("Введите m: ")
            Zplusgroup(m)
        elif choice == '2':
            m = input("Введите m: ")
            Zdeggroup(m)
        elif choice == '3':
            break
        else:
            print("Дурак? Сказано 1, 2 или 3 введи")
   except ValueError:
        print("Некорректный ввод. Введите целое число.")
   except Exception as e:
        print(f"Произошла ошибка: {e}")