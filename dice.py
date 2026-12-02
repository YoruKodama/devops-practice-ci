"""Utilities for comparing values of six-sided dice."""
SIDES = 6

def compare_dice(first: int, second: int) -> str:
    """Return a comparison sign after validating both dice."""
    if any(isinstance(v, bool) or not isinstance(v, int) or not 1 <= v <= SIDES
           for v in (first, second)):
        raise ValueError("Dice values must be integers between 1 and 6")
    return "=" if first == second else "<" if first < second else ">"
