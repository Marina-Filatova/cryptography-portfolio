class Functions:
    def gcd_extended(self, num1, num2):
        # """
        # Вычисляет НОД двух целых чисел num1 и num2,
        # а также их линейное разложение.

        # Args:
        #   num1: Первое целое число.
        #   num2: Второе целое число.

        # Returns:
        #   Кортеж, содержащий:
        #   - НОД(num1, num2)
        #   - Коэффициент x в линейном разложении
        #   - Коэффициент y в линейном разложении
        # """
        if num1 == 0:
            return (num2, 0, 1)
        else:
            div, x, y = self.gcd_extended(num2 % num1, num1)
            return (div, y - (num2 // num1) * x, x)

    def number_in_module(self, a, m):
        return a - m * (a // m)
    
    def prime_factorization(self, n):
        # """
        # Вычисляет каноническое разложение числа на простые множители.

        # Args:
        #   n: Целое число, которое нужно разложить.

        # Returns:
        #   Словарь, где ключи - простые множители,
        #   а значения - их кратности.
        # """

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
    

    def get_primes_only(self, factors):
        # """
        # Извлекает только простые множители из словаря.

        # Args:
        #     factors: Словарь, где ключи - простые множители,
        #     а значения - их кратности.

        # Returns:
        #     Список простых множителей.
        # """
        return list(factors.keys())

    def modular_inverse(self, a, m):
        # """
        # Вычисляет обратный элемент a в кольце Zm.

        # Args:
        # a: Целое число.
        # m: Модуль.

        # Returns:
        # Обратный элемент a в Zm, если он существует, иначе None.
        # """
        gcd, x, _ = self.gcd_extended(a, m)
        if gcd == 1:
            return x % m
        else:
            return None
    
    def is_prime(self, n):
    # """
    # Проверяет, является ли число n простым.

    # Args:
    #     n: Целое число.

    # Returns:
    #     True, если n - простое число, иначе False.
    # """

        if n <= 1:
            return False
        if n == 3 or n == 2:
            return True
        if n % 2 == 0 or n % 3 == 0:
            return False
        i = 5
        while i * i <= n:
            if n % i == 0 or n % (i + 2) == 0:
                return False
            i += 6
        return True

    def Eiler(self, m):
        ps=self.prime_factorization(m)
        first = True
        for prime, count in ps.items():
            if first:
                phi = (prime**count - prime**(count-1))
                first = False
            else:
                phi *= (prime**count - prime**(count-1))
        return phi