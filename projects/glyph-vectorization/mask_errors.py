"""Measure two different errors on already aligned binary glyph masks."""

from collections.abc import Sequence


def error_counts(reference: Sequence[str], prediction: Sequence[str]) -> tuple[int, int, int, int]:
    """Return missing ink, reference ink, added ink, and reference background."""
    if not reference or not reference[0] or len(reference) != len(prediction):
        raise ValueError("Provide two nonempty masks of the same shape")
    width = len(reference[0])
    missing = ink = added = background = 0
    for expected_row, actual_row in zip(reference, prediction):
        if len(expected_row) != width or len(actual_row) != width:
            raise ValueError("Masks must have equal and consistent row widths")
        for expected, actual in zip(expected_row, actual_row):
            if expected not in ".#" or actual not in ".#":
                raise ValueError("Use # for ink and . for background")
            if expected == "#":
                ink += 1
                missing += actual == "."
            else:
                background += 1
                added += actual == "#"
    return missing, ink, added, background


if __name__ == "__main__":
    reference = [".#.", "###", ".#."]
    prediction = ["##.", "##.", ".#."]
    missing, ink, added, background = error_counts(reference, prediction)
    print(f"Missing reference ink: {missing}/{ink} pixels")
    print(f"Background marked as ink: {added}/{background} pixels")
