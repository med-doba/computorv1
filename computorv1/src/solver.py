from decimal import Decimal
from typing import Optional
from .utils import sqrt_newton

def poly_degree(coeffs: dict[int, Decimal]) -> int:
    if not coeffs:
        return 0
    last_power = list(coeffs.keys())[-1] 
    return last_power if last_power >= 0 else 0

def handle_constant_cases(coeffs: dict[int, Decimal]) -> Optional[str]:
    any_nonzero = False
    any_nonconst_nonzero = False

    for power, coeff in coeffs.items():
        if coeff != 0:
            any_nonzero = True
            if power != 0:
                any_nonconst_nonzero = True

    if not any_nonzero:
        return "Any real number is a solution."

    if not any_nonconst_nonzero and coeffs.get(0, Decimal(0)) != 0:
        return "No solution."

    return None


def solve_deg1(b: Decimal, c: Decimal) -> None:
    if b == 0:
        print("No solution")
        # return
    else:
        solution = -c / b
        print("Polynomial degree: 1")
        print("The solution is:")
        print(solution)

def gcd_i(a: int, b: int) -> int:
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a or 1

def print_degree2_solutions(coeffs: dict[int, Decimal]) -> None:
    a = coeffs.get(2, Decimal(0))
    b = coeffs.get(1, Decimal(0))
    c = coeffs.get(0, Decimal(0))

    print("Polynomial degree: 2")

    delta = b*b - Decimal(4)*a*c

    if delta > 0:
        sqrt_delta = sqrt_newton(delta)
        two_a = Decimal(2) * a
        x1 = (-b - sqrt_delta) / two_a
        x2 = (-b + sqrt_delta) / two_a
        print("Discriminant is strictly positive, the two solutions are:")
        print(f"{x1:.6f}")
        print(f"{x2:.6f}")

    elif delta == 0:
        two_a = Decimal(2) * a
        x = (-b) / two_a
        print("Discriminant is zero, the solution is:")
        print(f"{x:.6f}")

    else:
        # Δ < 0: complex roots real ± imag i
        sqrt_abs = sqrt_newton(-delta)           
        two_a = Decimal(2) * a
        real = (-b) / two_a

        # abs(two_a) without methods
        abs_two_a = two_a if two_a >= 0 else -two_a
        imag = sqrt_abs / abs_two_a

        print("Discriminant is strictly negative, the two complex solutions are:")

        # Try to print exact fractions if integer-friendly
        if (a == a.to_integral_value() and
            b == b.to_integral_value() and
            c == c.to_integral_value() and
            sqrt_abs == sqrt_abs.to_integral_value()):
            two_a_i = int((Decimal(2) * a).to_integral_value())
            real_num, real_den = -int(b.to_integral_value()), two_a_i
            imag_num, imag_den = int(sqrt_abs.to_integral_value()), abs(two_a_i)

            # reduce fractions (no math.gcd)
            def gcd_i(x: int, y: int) -> int:
                x, y = abs(x), abs(y)
                while y:
                    x, y = y, x % y
                return x or 1

            g1 = gcd_i(real_num, real_den)
            real_num //= g1; real_den //= g1
            g2 = gcd_i(imag_num, imag_den)
            imag_num //= g2; imag_den //= g2

            # real like "-1/5" or "0" or "3"
            real_s = f"{real_num}" if real_den == 1 else f"{real_num}/{real_den}"
            imag_s = f"{imag_num}i" if imag_den == 1 else f"{imag_num}i/{imag_den}"

            print(f"{real_s} + {imag_s}")
            print(f"{real_s} - {imag_s}")
        else:
            print(f"{real:.6f} + {imag:.6f}i")
            print(f"{real:.6f} - {imag:.6f}i")
