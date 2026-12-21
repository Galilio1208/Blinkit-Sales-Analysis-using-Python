"""Calculate assortment comparisons and sensitivity to removing each outlet."""
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
PAGE = ROOT / "dashboard.html"
ITEM, TIER, STORE = "Item Identifier", "Outlet Location Type", "Outlet Identifier"
FORMAT, CATEGORY = "Outlet Type", "Item Type"
TIERS = ["Tier 1", "Tier 2", "Tier 3"]


def shared(frame):
    means = frame.groupby([ITEM, TIER]).Sales.mean().unstack().reindex(columns=TIERS)
    return means.dropna()


def profile(frame):
    matched = shared(frame)
    if matched.empty:
        raise ValueError("No common products")
    units = []
    for name, group in frame.groupby(STORE):
        if group[TIER].nunique() != 1 or group[FORMAT].nunique() != 1:
            raise ValueError("Conflicting outlet attributes")
        dropped = shared(frame[frame[STORE] != name])
        means = dropped.mean()
        units.append(dict(name=name, tier=group[TIER].iloc[0], kind=group[FORMAT].iloc[0],
                          n=len(group), avg=round(group.Sales.mean(), 6), retained=len(dropped),
                          gap=None if dropped.empty else round(means.iloc[2]-means.iloc[0], 6)))
    levels = []
    for tier in TIERS:
        subset = frame[frame[TIER] == tier]
        levels.append(dict(name=tier, n=len(subset), total=round(subset.Sales.sum(), 6),
                           avg=round(subset.Sales.mean(), 6), matched=round(matched[tier].mean(), 6)))
    return dict(listings=len(frame), products=frame[ITEM].nunique(), shared=len(matched),
                stores=units, levels=levels)


def payload():
    raw = pd.read_excel(ROOT / "BlinkIT Grocery Data.xlsx", sheet_name="BlinkIT Grocery Data")
    if raw.duplicated([ITEM, STORE]).any() or raw[[ITEM, STORE, CATEGORY, TIER, FORMAT, "Sales"]].isna().any().any():
        raise ValueError("Missing or repeated item and outlet pair")
    if set(raw[TIER]) != set(TIERS) or not np.isfinite(raw.Sales).all() or (raw.Sales < 0).any():
        raise ValueError("Unexpected tier or sales value")
    if raw.groupby(ITEM)[CATEGORY].nunique().gt(1).any():
        raise ValueError("Conflicting category")
    result = {}
    for label, frame in [("All formats", raw),
                         ("Supermarket Type1", raw[raw[FORMAT].eq("Supermarket Type1")])]:
        result[label] = {"All categories": profile(frame)}
        for category, group in frame.groupby(CATEGORY):
            result[label][category] = profile(group)
    return result


def rendered(payload):
    """Replace only the data island in the self-contained HTML report."""
    start = '<script type="application/json" id="data">'
    source = PAGE.read_text(encoding="utf-8")
    if source.count(start) != 1:
        raise ValueError("Missing data element")
    before, rest = source.split(start)
    _, after = rest.split("</script>", 1)
    data = json.dumps(payload, allow_nan=False, separators=(",", ":")).replace("<", r"\u003c")
    return before + start + data + "</script>" + after


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify without rewriting HTML")
    options = parser.parse_args()
    result = rendered(payload())
    if options.check:
        if result != PAGE.read_text(encoding="utf-8"):
            raise SystemExit("Stale dashboard. Run python refresh_dashboard.py")
        print("Verified embedded dashboard data")
    else:
        PAGE.write_text(result, encoding="utf-8")
        print("Refreshed dashboard.html")
