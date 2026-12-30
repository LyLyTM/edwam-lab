import unittest
from fractions import Fraction

import edwam_lab as e


class TestEdwam(unittest.TestCase):
    def test_time_remaining(self):
        self.assertEqual(e.time_remaining(e.LIBERO), Fraction(10, 17))
        self.assertEqual(e.time_remaining(e.ROBOTWIN), Fraction(2, 7))

    def test_time_saved(self):
        self.assertEqual(e.time_saved(e.LIBERO), Fraction(7, 17))
        self.assertEqual(e.time_saved(e.ROBOTWIN), Fraction(5, 7))

    def test_benchmark_ratio(self):
        self.assertEqual(e.benchmark_ratio(), Fraction(35, 17))
        self.assertAlmostEqual(float(e.benchmark_ratio()), 2.0588, places=4)

    def test_rounding(self):
        self.assertEqual(e.rounding_interval(e.LIBERO),
                         (Fraction(33, 20), Fraction(7, 4)))
        self.assertEqual(e.rounding_interval(e.ROBOTWIN),
                         (Fraction(69, 20), Fraction(71, 20)))

    def test_amdahl_floor(self):
        self.assertEqual(e.amdahl_min_denoising_fraction(e.LIBERO), Fraction(7, 17))
        self.assertEqual(e.amdahl_min_denoising_fraction(e.ROBOTWIN), Fraction(5, 7))

    def test_required_cut_at_f80(self):
        # f=4/5: LIBERO needs cut 35/68, RoboTwin needs 25/28
        self.assertEqual(e.required_denoising_cut(e.LIBERO, Fraction(4, 5)),
                         Fraction(35, 68))
        self.assertEqual(e.required_denoising_cut(e.ROBOTWIN, Fraction(4, 5)),
                         Fraction(25, 28))

    def test_executed_steps_pure_denoising(self):
        self.assertEqual(e.executed_step_fraction(e.LIBERO), Fraction(10, 17))
        self.assertEqual(e.executed_step_fraction(e.ROBOTWIN), Fraction(2, 7))

    def test_mean_ambiguity(self):
        mor, rom = e.toy_mean_ambiguity()
        self.assertEqual(mor, Fraction(27, 10))
        self.assertEqual(rom, Fraction(134, 60))
        self.assertLess(rom, mor)

    def test_average_hides_drops(self):
        avg, lo, hi = e.toy_average_success_hides_drops()
        self.assertEqual(avg, 0)
        self.assertEqual((lo, hi), (Fraction(-4), Fraction(4)))

    def test_detectable_diff(self):
        self.assertAlmostEqual(e.detectable_diff_pp(100), 13.86, places=2)
        self.assertAlmostEqual(e.detectable_diff_pp(1000), 4.38, places=2)

    def test_prefix_and_hz(self):
        self.assertEqual(e.prefix_ceiling(Fraction(1, 4)), 4)
        self.assertEqual(e.control_hz(Fraction(100)), 10)
        self.assertEqual(e.control_hz(Fraction(350) / e.ROBOTWIN), 10)


if __name__ == "__main__":
    unittest.main()
