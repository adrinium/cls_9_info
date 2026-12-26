"""Determinarea numerelor prime cu ajutorul unei functii."""

# Tipul de data acceptat este int, iar cel returnat este bool
def is_prime(number: int) -> bool:
    """Verifica daca ``number`` este numar prim.

    Un numar prim este mai mare decat 1 si este divizibil numai cu 1
    si cu el insusi.

    Args:
        number: Numarul intreg de verificat.

    Returns:
        True daca number este prim, altfel False.
    """
    if number < 2:
        return False

    # Este suficient sa cautam divizori pana la radicalul lui number.
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1

    return True

# if este necesar pentru a nu se executa la import din alt fisier
if __name__ == "__main__":
    n = int(input("Introduceti un numar pozitiv: "))
    print(is_prime(n))
