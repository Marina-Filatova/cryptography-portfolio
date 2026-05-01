from sympy import gcd, Mod

def subgroups_additive(n):
    """Находит подгруппы для аддитивной группы Z_n."""
    subgroups_list = []
    for i in range(1, n + 1):
        for j in range(n):  #Проверяем все возможные генераторы
            sg = set()
            el = 0
            for k in range(i):
                el = (el + j) % n
                sg.add(el)
            is_subgroup = True
            for a in sg:
                for b in sg:
                    if (a + b) % n not in sg:
                        is_subgroup = False
                        break
                if not is_subgroup:
                    break
            if is_subgroup and sg not in subgroups_list:
                subgroups_list.append(sg)
    return subgroups_list

def subgroups_multiplicative(n):
    """Находит подгруппы для мультипликативной группы Z_n*."""
    group = [i for i in range(1, n) if gcd(i, n) == 1]
    subgroups_list = []
    for i in range(1, len(group) + 1):
        for j in group: #Проверяем все возможные генераторы
            sg = set()
            el = 1
            for k in range(i):
                el = (el * j) % n
                sg.add(el)
            is_subgroup = True
            for a in sg:
                for b in sg:
                    if (a * b) % n not in sg:
                        is_subgroup = False
                        break
                if not is_subgroup:
                    break
            if is_subgroup and sg not in subgroups_list and len(sg) > 0:
                subgroups_list.append(sg)
    return subgroups_list

def cosets(group, subgroup, operation):
    """Вычисляет смежные классы."""
    cosets_list = []
    visited = set()
    for a in group:
        coset = set()
        for b in subgroup:
            coset.add(operation(a, b))
        if not coset.intersection(visited):
            cosets_list.append(coset)
            visited.update(coset)
    return cosets_list

def main():
    m = int(input("Введите m: "))
    print("Выберите: 1.Z^+m 2.Z^*m: ")
    choice = int(input())

    if choice == 1:
        group = list(range(m))
        all_subgroups = subgroups_additive(m)
        print_subgroups_and_cosets(group, all_subgroups, lambda x, y: (x + y) % m, "+")

    elif choice == 2:
        group = [i for i in range(1, m) if gcd(i, m) == 1]
        all_subgroups = subgroups_multiplicative(m)
        print_subgroups_and_cosets(group, all_subgroups, lambda x, y: (x * y) % m, "*")

def print_subgroups_and_cosets(group, subgroups, operation, symbol):
  for subgroup in subgroups:
    print(f"Подгруппа порядка {len(subgroup)}: {list(subgroup)}")
    cosets_list = cosets(group, list(subgroup), operation)
    print("Смежные классы:")
    for c in cosets_list:
        print(f"{symbol} H: {list(c)}")
    print()

if __name__ == "__main__":
    main()
