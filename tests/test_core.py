import math
import unittest

from spurs import GeneralBasic, DiscreteMaths, MultiopBasic, Logarithms
from spurs import BasicStatistics, Dispersion, Coordinates, Length


class SpursRegressionTests(unittest.TestCase):
    def test_factorial_zero_and_combinatorics(self):
        d = DiscreteMaths()
        self.assertEqual(d.fact(0), 1)
        self.assertEqual(d.comb(5, 2), 10)
        self.assertEqual(d.perm(5, 0), 1)
        with self.assertRaises(ValueError): d.comb(3, 4)

    def test_lcm_and_root(self):
        g = GeneralBasic()
        self.assertEqual(g.lcm(0, 9), 0)
        self.assertEqual(g.lcm(-6, 8), 24)
        self.assertAlmostEqual(g.root(-27, 3), -3)

    def test_multiop_empty_inputs(self):
        m = MultiopBasic()
        self.assertEqual(m.add(), 0)
        self.assertEqual(m.mul(), 1)
        with self.assertRaises(ValueError): m.sub()

    def test_log_helpers(self):
        l = Logarithms()
        self.assertEqual(l.ilog(81, 3), 4)
        self.assertIsNone(l.ilog(80, 3))
        self.assertAlmostEqual(l.log1p(1e-12), math.log1p(1e-12))
        with self.assertRaises(ValueError): l.ilog(2, 1)

    def test_geometric_mean_and_sample_variance(self):
        s = BasicStatistics()
        self.assertAlmostEqual(s.geo_mean([2, 8]), 4)
        self.assertEqual(s.geo_mean([0, 2]), 0)
        with self.assertRaises(ValueError): s.geo_mean([-1, 2])
        with self.assertRaises(ValueError): Dispersion().sample_variance([3])

    def test_coordinate_axes_and_conversion(self):
        c = Coordinates()
        self.assertIsNone(c.in_quadrant((0, 5)))
        self.assertEqual(c.in_quadrant((-2, 3)), 2)
        self.assertAlmostEqual(Length().convert("km", "m", 1.25), 1250)


if __name__ == "__main__":
    unittest.main()
