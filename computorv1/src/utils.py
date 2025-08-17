from decimal import Decimal, getcontext

# getcontext().prec = 50

def sqrt_newton(S: Decimal) -> Decimal:
    S = Decimal(S)
    if S < 0:
        print("sqrt expects non-negative")
        return 0
    if S in (0, 1):
        return S
    x = S if S >= 1 else Decimal(1)
    for _ in range(60):         
        x = (x + S / x) / 2
    return +x