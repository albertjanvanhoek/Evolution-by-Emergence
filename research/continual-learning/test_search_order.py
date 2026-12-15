"""Small independent checks on the exploratory replay of #179."""
from fractions import Fraction as F
from hashlib import sha256
from io import BytesIO
from itertools import permutations
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from search_order import URL, compare, ranks, read_inputs


class SearchOrder(unittest.TestCase):
    def test_equal_counts_share_mean_position(self):
        scores = {"a": 8, "b": 8, "c": 2, "d": 1}
        self.assertEqual(ranks(tuple(scores), scores),
                         {"a": F(3, 2), "b": F(3, 2), "c": 3, "d": 4})

    def test_no_use_of_current_counts(self):
        counts = {0: {"a": 9, "b": 1}, 1: {"a": 1, "b": 9}}
        _, frozen, lagged, static, yearly, _ = compare(("a", "b"), counts, 1, 1)
        self.assertEqual((frozen, lagged, static, yearly), (19, 19, 11, 11))

    def test_predictable_switch_can_beat_best_single_order(self):
        counts = {0: {"a": 9, "b": 1}, 1: {"a": 9, "b": 1},
                  2: {"a": 4, "b": 5}, 3: {"a": 1, "b": 9}}
        _, _, lagged, static, yearly, pairs = compare(("a", "b"), counts, 1, 3)
        self.assertEqual((static - yearly, lagged - yearly, static - lagged), (8, 1, 7))
        self.assertEqual(pairs, [(7, "a", "b", 8, 1)])

    def test_hindsight_costs_by_brute_force(self):
        tools = ("a", "b", "c", "d")
        counts = {i: dict(zip(tools, row)) for i, row in enumerate(
            [(4, 4, 0, 3), (2, 0, 3, 8), (9, 2, 5, 5), (1, 1, 7, 0)])}
        _, _, _, static, yearly, _ = compare(tools, counts, 1, 3)
        costs = [[sum(k * counts[t][p] for k, p in enumerate(order, 1))
                  for t in (1, 2, 3)] for order in permutations(tools)]
        self.assertEqual(min(map(sum, costs)), static)
        self.assertEqual(sum(map(min, zip(*costs))), yearly)

    def test_offline_input_rejects_modified_file(self):
        with TemporaryDirectory() as folder, patch("search_order.HASHES", {
                "data": sha256(b"original").hexdigest()}):
            path = Path(folder) / "data"
            path.write_bytes(b"original")
            self.assertEqual(read_inputs(path.parent), {"data": "original"})
            path.write_bytes(b"modified")
            with self.assertRaises(ValueError):
                read_inputs(path.parent)

    def test_download_uses_pinned_path_and_same_digest_check(self):
        with patch("search_order.HASHES", {"data": sha256(b"original").hexdigest()}), \
                patch("search_order.urlopen", side_effect=[BytesIO(b"original"),
                                                          BytesIO(b"modified")]) as get:
            self.assertEqual(read_inputs(), {"data": "original"})
            get.assert_called_once_with(URL + "data", timeout=30)
            with self.assertRaises(ValueError):
                read_inputs()


if __name__ == "__main__":
    unittest.main()
