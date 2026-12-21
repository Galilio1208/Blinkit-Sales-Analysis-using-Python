"""Independent tests of product weighting, store exclusion and published totals."""
import unittest
import pandas as pd

from refresh_dashboard import ITEM, PAGE, ROOT, STORE, TIER, payload, rendered, shared


class Assortment(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = payload()

    def test_unequal_store_weights_and_missing_tier(self):
        frame = pd.DataFrame({ITEM: ["A", "A", "A", "A", "B"],
                              TIER: ["Tier 1", "Tier 1", "Tier 2", "Tier 3", "Tier 3"],
                              STORE: ["x", "y", "z", "w", "w"],
                              "Sales": [8, 12, 15, 16, 1000]})
        self.assertEqual(shared(frame).loc["A"].tolist(), [10, 15, 16])
        self.assertEqual(list(shared(frame).index), ["A"])
        self.assertTrue(shared(frame[frame[STORE] != "z"]).empty)

    def test_category_and_store_partitions(self):
        for rows in self.data.values():
            base = rows["All categories"]
            categories = [r for k, r in rows.items() if k != "All categories"]
            for field in ("listings", "products", "shared"):
                self.assertEqual(sum(r[field] for r in categories), base[field])
            for r in rows.values():
                self.assertEqual(sum(s["n"] for s in r["stores"]), r["listings"])
                self.assertTrue(all(s["retained"] <= r["shared"] for s in r["stores"]))

    def test_notebook_agreement(self):
        base = self.data["All formats"]["All categories"]
        notebook = pd.read_csv(ROOT / "outputs/tier_comparison.csv").set_index(TIER)
        for r in base["levels"]:
            row = notebook.loc[r["name"]]
            self.assertEqual((row.listings, row.total, row.shared_mean),
                             (r["n"], r["total"], r["matched"]))
        self.assertEqual(base["shared"], 1259)
        gaps = [s["gap"] for s in base["stores"]]
        self.assertEqual((min(gaps), max(gaps)), (-0.0288, 0.011089))

    def test_no_imputation_after_removing_only_type1_tier3_outlet(self):
        sub = self.data["Supermarket Type1"]["All categories"]
        self.assertEqual(sub["shared"], 743)
        self.assertEqual([s["name"] for s in sub["stores"] if s["gap"] is None], ["OUT013"])

    def test_dashboard_matches_current_inputs(self):
        self.assertEqual(rendered(self.data), PAGE.read_text(encoding="utf-8"))
