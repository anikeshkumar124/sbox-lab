import unittest

from sbox import differential_uniformity, logistic_sbox, nonlinearity, sac


class SBoxTests(unittest.TestCase):
    def test_is_permutation_and_deterministic(self):
        s = logistic_sbox()
        self.assertEqual(sorted(s), list(range(256)))
        self.assertEqual(s, logistic_sbox())

    def test_identity_is_weak(self):
        identity = list(range(256))
        self.assertEqual(nonlinearity(identity), 0)
        self.assertEqual(differential_uniformity(identity), 256)
        self.assertEqual(sac(identity), 0.125)

    def test_rejects_non_chaotic_parameters(self):
        with self.assertRaises(ValueError):
            logistic_sbox(r=2.0)


if __name__ == "__main__":
    unittest.main()
