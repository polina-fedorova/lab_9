from math import isqrt


class Calculator:
    @staticmethod
    def add(a: int | float, b: int | float) -> int | float:
        return a + b

    @staticmethod
    def divide(a: int | float, b: int | float) -> float:
        if b == 0:
            raise ZeroDivisionError("Деление на ноль")
        return a / b

    @staticmethod
    def is_prime_number(number: int) -> bool:
        if number < 2:
            return False
        return all(number % divisor != 0 for divisor in range(2, isqrt(number) + 1))
