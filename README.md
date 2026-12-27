# are_and_dee

## Example 1: What can we prove without knowing the number?

Pick an odd integer `x` from `1, 3, 5, ...` and keep it secret. Can we
predict the remainder of `x * x` modulo 8? What if the second factor is a
separate choice `y` from the same set?

```console
$ python3 odd_square.py
x * x modulo 8: 1
x * y modulo 8: Unknown
```

`Progression(first=1, step=2, count=10**100)` describes the first `10**100`
odd positive integers without storing them. Reuse the same object to mean
the same choice. A second object with identical bounds describes an
independent choice, not a promise that the two values differ.

**Why three samples suffice.** Write `x = a + h*t`. The square is quadratic
in the integer index `t`, so its second difference is constant. For
`a=1, h=2`, the first three squares are `1, 9, 25`. The first difference
is 8 and the second difference is 8. Thus for every nonnegative index,

```text
x*x = 1 + 8*t + 8*(t*(t-1)/2).
```

The last factor is an integer, so the remainder is always 1. This is not
a guess based on three observations: expanding `(a+h*t)^2` proves the
identity with coefficients `a^2`, `2*a*h+h^2` and `2*h^2` for any start
and step. If there are fewer than three choices, check them all.

For independent choices the product `(a+h*t)*(b+k*u)` is linear in each
index separately. Checking indices 0 and 1 along each axis suffices:
equal remainders force the coefficients of `t`, `u` and `t*u` to vanish
modulo the requested modulus. A singleton axis needs only index 0.
Here `1*1` and `1*3` already disagree, so `Unknown` means there is no
single guaranteed remainder.

This is a small application of [finite differences and fixed divisors](https://arxiv.org/abs/1709.08026).
The implementation reduces the samples modulo the requested modulus before
multiplying. It checks at most three products for a square and four for
independent inputs, regardless of the number of choices.

Run `python3 -m unittest discover -s tests` to compare the rule against
exhaustive enumeration on small progressions. Python 3.10+; no dependencies.