from decimal import Decimal

# step 3
def move_rhs_to_lhs(lhs, rhs) -> dict[int, Decimal]:
    result = {}
    all_powers = set(lhs.keys()) | set(rhs.keys())
    for power in all_powers:
        result[power] = lhs.get(power, Decimal(0)) - rhs.get(power, Decimal(0))
    return result

# step 4
def reduced_form_string(coeffs: dict[int, Decimal], powers_in_input: set[int]) -> str:
    result = ["Reduced form: "]
    powers = sorted(set(coeffs) | set(powers_in_input))
    first = True
    for power in powers:
        coeff = coeffs.get(power, Decimal(0))
        if coeff == 0 and power not in powers_in_input:
            continue
        if first:
            if coeff < 0:
                result.append(f"-{-coeff} * X^{power}")
            else:
                result.append(f"{coeff} * X^{power}")
            first = False
        else:
            if coeff < 0:
                result.append(f"- {-coeff} * X^{power}")
            else:
                result.append(f"+ {coeff} * X^{power}")
    if  len(result) == 0:
        result.append("0 * X^0")
    result.append("= 0")
    return " ".join(result)

