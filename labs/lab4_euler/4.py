# расчет функции Эйлера для m

from mainClass import Functions

mt = Functions()
m = int(input("m = "))
def Eiler(m):
    ps=mt.prime_factorization(m)
    first = True
    for prime, count in ps.items():
      if first:
        phi = (prime**count - prime**(count-1))
        first = False
      else:
        phi *= (prime**count - prime**(count-1))
    return phi

        
print(Eiler(m))
    