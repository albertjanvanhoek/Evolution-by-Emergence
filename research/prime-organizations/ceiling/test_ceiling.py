"""Fast checks for ceiling/model.py. Run from research/prime-organizations: python3 -m unittest ceiling.test_ceiling"""
import unittest
from math import fsum

from ceiling import model as cm


class Ceiling(unittest.TestCase):
    def test_arms(self):
        self.assertEqual(len(cm.arm("R")[0]), 12)
        self.assertEqual(len(cm.arm("A")[0]), 13)
        self.assertEqual(len(cm.arm("AB")[0]), 14)
        self.assertEqual(len(cm.arm("X")[0]), 51)

    def test_regimes_agree_without_charge(self):
        c = cm.capacity(cm.arm("AB")[0], 9)
        mx = [12.0 * ci for ci in c]
        a = cm.matrix("AB", mx, "U", 0.0)
        for regime in ("F", "F3"):
            self.assertEqual(a, cm.matrix("AB", mx, regime, 0.0))

    def test_charge_order(self):
        # F3 never charges more than F, and F never more than U.
        for regime_lo, regime_hi in (("F3", "F"), ("F", "U")):
            lo, hi = cm.charges("X", regime_lo, 1.0), cm.charges("X", regime_hi, 1.0)
            for rl, rh in zip(lo, hi):
                for a, b in zip(rl, rh):
                    if a is None:
                        continue
                    self.assertIsNotNone(b)
                    self.assertTrue(all(x <= y + 1e-12 for x, y in zip(a, b)))

    def test_matches_survival_certificate(self):
        # PR 178: at cap 9 and harvest 12.25, rings and A are subcritical, B is not.
        for name, sub in (("R", True), ("A", True), ("B", False)):
            c = cm.capacity(cm.arm(name)[0], 9)
            self.assertEqual(cm.subcritical(cm.matrix(name, [12.25 * ci for ci in c])), sub)

    def test_perron(self):
        res = cm.critical("R", 9, rel=1e-12)
        self.assertAlmostEqual(fsum(res["pi"]), 1.0, places=12)
        self.assertGreater(min(res["pi"]), 0)
        c = cm.capacity(cm.arm("R")[0], 9)
        M = cm.matrix("R", [res["H_c"] * ci for ci in c])
        back = [fsum(res["pi"][i] * M[i][j] for i in range(12)) for j in range(12)]
        for a, b in zip(back, res["pi"]):
            self.assertLess(abs(a - b), 1e-8)

    def test_half_perimeter(self):
        self.assertAlmostEqual(cm.half_perimeter([0, 1, 1j]), (2 + 2 ** 0.5) / 2)


if __name__ == "__main__":
    unittest.main()
