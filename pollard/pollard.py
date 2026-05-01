def ext_euclid(a, b):
    if b == 0:
        return a, 1, 0
    else:
        d, xx, yy = ext_euclid(b, a % b)
        x = yy
        y = xx - (a // b) * yy
        return d, x, y


def inverse(a, n):
    return int(ext_euclid(a, n)[1])


def xab(x, a, b, tuple):
    G, H, P, Q = tuple[0], tuple[1], tuple[2], tuple[3]

    sub = x % 3 # Subsets

    if sub == 0:
        x = x*G % P
        a = (a+1) % Q

    if sub == 1:
        x = x * H % P
        b = (b + 1) % Q

    if sub == 2:
        x = x*x % P
        a = a*2 % Q
        b = b*2 % Q
    return x, a, b

def pollard(G, H, P):
    Q = int((P - 1) // 2)  # sub group
    x = 1
    a = 0
    b = 0

    print("i: 0 | X0: 1 | u0: 0 | v0: 0") #Initial values

    X = x
    A = a
    B = b
    for i in range(1, P):
        x, a, b = xab(x, a, b, (G, H, P, Q))
        X, A, B = xab(X, A, B, (G, H, P, Q))
        X, A, B = xab(X, A, B, (G, H, P, Q))
        print(f"i: {i} | x{i}: {x} | u{i}: {a} | v{i}: {b}      |        X{i}: {X} | U{i}: {A} | V{i}: {B}") #Step-by-step output
        if x == X:
            break

    nom = a-A
    denom = B-b

    res = (inverse(denom, Q) * nom) % Q
    if verify(G, H, P, res):
        return res

    return res + Q

def verify(g, h, p, x):
    return pow(g, int(x), p) == h

A = 43
B = 730
M = 411
res = pollard(A, B, M)
print(f"\nResult: {res}")
