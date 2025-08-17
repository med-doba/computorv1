import sys
# import re
from decimal import Decimal
from typing import Optional


def split_equation(equation: str) -> tuple[str, str]:
    countEqual = equation.count("=")
    if countEqual != 1:
        print(f"Invalid equation format: {equation}")
        sys.exit(1)
    lhs, rhs = equation.split('=', 1)
    return lhs.strip(), rhs.strip()

def parse_side(lhs: str) -> tuple[dict[int, Decimal], set[int]]:
    new_lhs = lhs.replace('-', '+-')
    coeffs: dict[int, Decimal] = {}
    powers: set[int] = set()
    parts = new_lhs.split('+')
    for part in parts:
        part = part.strip()
        if not part:
            continue
        part = part.replace(' ', '')
        if 'X' not in part:
            continue
        else:
            if '*' in part:
                coeff = part.split('*', 1)[0]
            else:
                coeff = -1 if part.startswith('-X') else 1
            if '^' in part:
                power = int(part.split('^')[1])
            else:
                power = 1
            powers.add(power)
            coeffs[power] = coeffs.get(power, Decimal(0)) + Decimal(coeff)
    return coeffs, powers