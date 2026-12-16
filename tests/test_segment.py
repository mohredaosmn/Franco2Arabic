import unittest
from collections import Counter

from franco2egy.segment import _aligned_pairs


class SegmentAlignmentTests(unittest.TestCase):
    def test_drops_equal_count_sequence_when_filter_enabled(self):
        source = [
            "title one",
            "title two",
            "a long source paragraph " * 8,
            "another long source paragraph " * 8,
        ]
        target = [
            "a much longer introduction paragraph " * 4,
            "another introduction paragraph " * 3,
            "short title translation",
            "another short title translation",
        ]
        stats = Counter()

        pairs = _aligned_pairs(source, target, stats, "L1_", filter_low_confidence=True)

        self.assertEqual(pairs, [])
        self.assertEqual(stats["L1_dropped_low_confidence_equal_count"], 1)
        self.assertEqual(stats["L1_dropped_low_confidence_equal_count_units"], 4)

    def test_keeps_plausible_equal_count_pairs(self):
        source = ["a" * 20, "b" * 30]
        target = ["ا" * 18, "ب" * 28]

        pairs = _aligned_pairs(source, target, Counter(), "L1_")

        self.assertEqual(pairs, list(zip(source, target)))

    def test_preserves_existing_equal_count_behavior_by_default(self):
        source = ["a" * 100, "b" * 140]
        target = ["ا" * 170, "ب" * 70]

        pairs = _aligned_pairs(source, target, Counter(), "L1_")

        self.assertEqual(pairs, list(zip(source, target)))

    def test_preserves_valid_prefix_when_target_has_trailing_units(self):
        source = [
            "s0" + "a" * 100,
            "s1" + "a" * 56,
            "s2" + "a" * 119,
        ]
        target = [
            "t0" + "ا" * 110,
            "t1" + "ا" * 38,
            "t2" + "ا" * 122,
            "t3" + "ا" * 49,
        ]
        stats = Counter()

        pairs = _aligned_pairs(source, target, stats, "L1_")

        self.assertEqual(pairs, list(zip(source, target[:3])))
        self.assertEqual(stats["L1_dropped_insert_delete"], 1)

    def test_uses_dynamic_alignment_when_prefix_lengths_are_implausible(self):
        source = ["a" * 100, "b" * 100, "c" * 100]
        target = ["ا" * 15, "ب" * 100, "ج" * 100, "د" * 50]
        stats = Counter()

        _aligned_pairs(source, target, stats, "L1_")

        self.assertEqual(stats["L1_dp_aligned"], 1)


if __name__ == "__main__":
    unittest.main()
