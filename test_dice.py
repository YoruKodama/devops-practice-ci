"""Behavioral tests for dice comparison."""
import unittest
from dice import compare_dice

class DiceTests(unittest.TestCase):
    """Cover valid comparisons and rejected inputs."""
    def test_comparisons(self):
        """Each ordered pair has the mathematically correct sign."""
        for first in range(1, 7):
            for second in range(1, 7):
                expected = "=" if first == second else "<" if first < second else ">"
                self.assertEqual(compare_dice(first, second), expected)

    def test_invalid_values(self):
        """Reject values that cannot be rolled on a die."""
        for value in (0, 7, -1, True, 1.5, "3", None):
            with self.subTest(value=value), self.assertRaises(ValueError):
                compare_dice(value, 3)
            with self.subTest(second=value), self.assertRaises(ValueError):
                compare_dice(3, value)

if __name__ == "__main__":
    unittest.main()
