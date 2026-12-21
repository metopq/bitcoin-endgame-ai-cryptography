"""
Educational Small Finite-Field Elliptic-Curve Laboratory.

Demonstrates finite fields F_p, short Weierstrass curve y^2 = x^3 + 7 (mod p),
point addition, point doubling, scalar multiplication, group order |E(F_p)|,
cyclic subgroups, and toy discrete-logarithm solving strictly on tiny primes (p=17, 97).
"""

from __future__ import annotations

from typing import List, Optional, Tuple

Point = Optional[Tuple[int, int]]


class ToyCurve:
    def __init__(self, p: int, a: int = 0, b: int = 7) -> None:
        self.p = p
        self.a = a
        self.b = b
        disc = (-16 * (4 * a**3 + 27 * b**2)) % p
        if disc == 0:
            raise ValueError("Singular elliptic curve over F_p.")

    def is_on_curve(self, pt: Point) -> bool:
        if pt is None:
            return True
        x, y = pt
        return (y * y - (x * x * x + self.a * x + self.b)) % self.p == 0

    def add(self, p1: Point, p2: Point) -> Point:
        if p1 is None:
            return p2
        if p2 is None:
            return p1
        x1, y1 = p1
        x2, y2 = p2
        if x1 == x2 and (y1 + y2) % self.p == 0:
            return None
        if p1 == p2:
            slope = ((3 * x1 * x1 + self.a) * pow(2 * y1, -1, self.p)) % self.p
        else:
            slope = ((y2 - y1) * pow(x2 - x1, -1, self.p)) % self.p
        x3 = (slope * slope - x1 - x2) % self.p
        y3 = (slope * (x1 - x3) - y1) % self.p
        return (x3, y3)

    def mul(self, k: int, pt: Point) -> Point:
        if k == 0 or pt is None:
            return None
        if k < 0:
            x, y = pt
            return self.mul(-k, (x, (-y) % self.p))
        result: Point = None
        addend: Point = pt
        while k:
            if k & 1:
                result = self.add(result, addend)
            addend = self.add(addend, addend)
            k >>= 1
        return result

    def enumerate_points(self) -> List[Point]:
        pts: List[Point] = [None]
        for x in range(self.p):
            rhs = (x**3 + self.a * x + self.b) % self.p
            for y in range(self.p):
                if (y * y) % self.p == rhs:
                    pts.append((x, y))
        return pts

    def point_order(self, g: Point) -> int:
        acc = g
        k = 1
        while acc is not None:
            acc = self.add(acc, g)
            k += 1
        return k

    def toy_dlog_bruteforce(self, g: Point, q: Point) -> int:
        """Solve k * g == q by brute force (educational toy primes ONLY)."""
        acc: Point = None
        for k in range(self.p * 2 + 10):
            if acc == q:
                return k
            acc = self.add(acc, g)
        raise ValueError("Discrete log not found in subgroup.")


def main() -> None:
    print("=== Educational Finite-Field Elliptic-Curve Laboratory ===")
    for p in (17, 97):
        curve = ToyCurve(p=p, a=0, b=7)
        pts = curve.enumerate_points()
        g = next(pt for pt in pts if pt is not None)
        order = curve.point_order(g)
        cofactor = len(pts) / order
        assert curve.mul(order, g) is None
        secret = 7 % order or 1
        pub = curve.mul(secret, g)
        recovered = curve.toy_dlog_bruteforce(g, pub)
        assert recovered == secret
        print(
            f"  F_{p:<2}: |E(F_p)|={len(pts):<3} | G={g} | ord(G)={order:<3} | "
            f"cofactor={cofactor:.1f} | toy ECDLP {secret}*G={pub} -> recovered k={recovered}"
        )


if __name__ == "__main__":
    main()
