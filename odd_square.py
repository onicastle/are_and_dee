"""Certify a product's remainder without picking values for its inputs."""

from dataclasses import dataclass
from enum import Enum


class Unknown(Enum):
    VALUE = "Unknown"

    def __str__(self) -> str:
        return self.value

    def __bool__(self) -> bool:
        raise TypeError("An unknown remainder is not a truth value")


@dataclass(frozen=True, eq=False)
class Progression:
    """One unknown integer, chosen once from first + step*t for 0 <= t < count."""

    first: int
    step: int
    count: int

    def __post_init__(self) -> None:
        if not all(type(n) is int for n in (self.first, self.step, self.count)):
            raise TypeError("Progression parameters must be integers")
        if self.step <= 0 or self.count <= 0:
            raise ValueError("Step and count must be positive")

    def _samples(self, limit: int, modulus: int) -> list[int]:
        return [(self.first + i * self.step) % modulus for i in range(min(limit, self.count))]


def product_remainder(x: Progression, y: Progression, modulus: int) -> int | Unknown:
    """Return the common remainder, or Unknown.VALUE if valid choices disagree."""
    if type(modulus) is not int:
        raise TypeError("Modulus must be an integer")
    if modulus <= 0:
        raise ValueError("Modulus must be positive")

    if x is y:
        # A quadratic in one index is determined by three consecutive samples.
        products = (a * a % modulus for a in x._samples(3, modulus))
    else:
        # A bilinear product needs two samples along each independent axis.
        xs = x._samples(2, modulus)
        ys = y._samples(2, modulus)
        products = (a * b % modulus for a in xs for b in ys)

    first = next(products)
    return first if all(r == first for r in products) else Unknown.VALUE


if __name__ == "__main__":
    x = Progression(first=1, step=2, count=10**100)
    y = Progression(first=1, step=2, count=10**100)
    print("x * x modulo 8:", product_remainder(x, x, 8))
    print("x * y modulo 8:", product_remainder(x, y, 8))
