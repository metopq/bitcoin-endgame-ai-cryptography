"""Experiment 4: Educational Small Finite-Field Elliptic-Curve Laboratory."""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

Point = Optional[Tuple[int, int]]


class FiniteFieldCurve:
    """Short Weierstrass curve y^2 = x^3 + a*x + b (mod p) for small educational primes."""

    def __init__(self, p: int, a: int = 0, b: int = 7) -> None:
        if p < 5:
            raise ValueError("Prime p must be >= 5.")
        disc = (-16 * (4 * a**3 + 27 * b**2)) % p
        if disc == 0:
            raise ValueError("Curve parameters produce a singular curve.")
        self.p = p
        self.a = a
        self.b = b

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

    def double(self, pt: Point) -> Point:
        return self.add(pt, pt)

    def scalar_mult(self, k: int, pt: Point) -> Point:
        if k == 0 or pt is None:
            return None
        if k < 0:
            x, y = pt
            return self.scalar_mult(-k, (x, (-y) % self.p))
        res: Point = None
        addend: Point = pt
        while k:
            if k & 1:
                res = self.add(res, addend)
            addend = self.add(addend, addend)
            k >>= 1
        return res

    def all_points(self) -> List[Point]:
        pts: List[Point] = [None]
        for x in range(self.p):
            rhs = (x**3 + self.a * x + self.b) % self.p
            for y in range(self.p):
                if (y * y) % self.p == rhs:
                    pts.append((x, y))
        return pts

    def orbit(self, g: Point) -> List[Point]:
        seq: List[Point] = []
        acc: Point = g
        while acc is not None:
            seq.append(acc)
            acc = self.add(acc, g)
        seq.append(None)
        return seq


def run_demo() -> Dict[str, object]:
    out = {}
    for p in (17, 97):
        curve = FiniteFieldCurve(p=p, a=0, b=7)
        pts = curve.all_points()
        g = next(pt for pt in pts if pt is not None)
        orb = curve.orbit(g)
        order = len(orb)
        out[f"F_{p}"] = {
            "group_size": len(pts),
            "generator": g,
            "generator_order": order,
            "cofactor": round(len(pts) / order, 2),
            "doubled_G": curve.double(g),
            "five_G": curve.scalar_mult(5, g),
            "order_times_G_is_infinity": curve.scalar_mult(order, g) is None,
        }
    return out
