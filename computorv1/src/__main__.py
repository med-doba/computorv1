import sys
from decimal import Decimal

from .parsing import split_equation, parse_side
from .reduction import move_rhs_to_lhs, reduced_form_string
from .solver import poly_degree, handle_constant_cases, solve_deg1, print_degree2_solutions

def main() -> int:
    # 1) Read the single argument
    if len(sys.argv) != 2:
        print('Usage: python -m computor "a * X^p [+/- ...] = a * X^p [+/- ...]"')
        return 1

    expr = sys.argv[1]

    # 2) Split at '='
    try:
        lhs, rhs = split_equation(expr)
    except Exception as e:
        print(str(e))
        return 1

    # 3) Parse each side
    try:
        lcoeffs, lseen = parse_side(lhs)
        rcoeffs, rseen = parse_side(rhs)
    except Exception as e:
        print(f"Invalid term: {e}")
        return 1

    # 4) Reduce to LHS
    coeffs = move_rhs_to_lhs(lcoeffs, rcoeffs)
    seen_powers = lseen | rseen

    # 5) Print reduced form
    print(reduced_form_string(coeffs, seen_powers))

    # 6) Constant edge cases
    msg = handle_constant_cases(coeffs)
    if msg:
        print(msg)
        return 0

    # 7) Degree
    deg = poly_degree(coeffs)

    if deg > 2:
        print(f"Polynomial degree: {deg}")
        print("The polynomial degree is strictly greater than 2, I can't solve.")
        return 0

    if deg == 1:
        b = coeffs.get(1, Decimal(0))
        c = coeffs.get(0, Decimal(0))
        solve_deg1(b, c)
        return 0

    if deg == 2:
        print_degree2_solutions(coeffs)
        return 0

    return 0

if __name__ == "__main__":
    sys.exit(main())
