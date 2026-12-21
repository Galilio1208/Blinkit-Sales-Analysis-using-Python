# Grocery assortment decision brief

**Decision owner** · Category manager<br>
**Current action** · Defer a Tier 3 range expansion. First verify what the Sales field measures and identify comparable stores for a trial.

Tier 3's reported total exceeds Tier 1's by **40.35%**, but its 962 additional listings explain 99.84% of that gap under the Tier 1 mean. Reweighting to the same 1,259 products reduces the difference in means to **+0.0029**. Removing a single outlet at a time and rebuilding the shared basket produces differences between **−0.0288 and +0.0111**. Even the direction is sensitive to store selection.

[Explore the store comparison](dashboard.html) · [Review the executed notebook](Blinkit_Sales_Analysis.ipynb)

## Business requirements

| ID | Requirement | Accountable role | Acceptance criterion |
| --- | --- | --- | --- |
| G1 | Explain the difference between totals and like-for-like results | Category analyst | Reconcile listings and total Sales to the source before applying any filter |
| G2 | Compare a category on equal product weights | Merchandising lead | Use only products in all three tiers and show how many remain |
| G3 | Check whether one outlet drives the conclusion | Retail operations | Rebuild the matched basket after excluding a selected store. Show unavailable if a tier disappears |
| G4 | Define the evidence needed before rollout | Finance partner | Confirm the Sales definition, transaction grain, time window and incremental profit measure |

The minimum shared-product control is a proposed screening rule. The default of 50 and the adjustable range are illustrative choices. Meeting the count alone cannot establish enough stores for an experiment.

## Data architecture

```mermaid
flowchart LR
    X["Excel listing snapshot"] --> C["Unique item and outlet pairs"]
    C --> A["Category and format filters"]
    C --> N["Notebook totals and quality checks"]
    A --> P["Average within item and tier"]
    A --> R["Remove one outlet and repeat"]
    R --> P
    P --> M["Keep items present in all three tiers"]
    M --> W["Equal-weight product means"]
    W --> H["Embedded comparison tables"]
    N --> T["Regression checks"]
    H --> T
    H --> D["Offline dashboard"]
```

One source row is a listing. The [notebook outputs](outputs/) aggregate the raw field and retain the number of products, listings and outlets. [The dashboard builder](refresh_dashboard.py) calculates 34 slices from 16 categories plus the overall view, each for the full sample and Supermarket Type1. Type1 is the only single format represented in every tier. The same product may appear in multiple outlets. Averaging within product and tier first avoids giving widely listed items a larger weight in the final comparison.

## Decision process

```mermaid
flowchart TD
    A["Check category and store mix"] --> B{"Enough shared items after removing one outlet?"}
    B -->|No| C["Request more comparable stores"]
    B -->|Yes| D{"Sales tied to dated receipts and units?"}
    D -->|No| E["Resolve field definition"]
    D -->|Yes| F["Design a paired-store trial"]
    F --> G{"Incremental profit covers rollout costs and service holds?"}
    G -->|Yes| H["Propose staged rollout"]
    G -->|No| I["Retain the current range"]
```

## Data quality and acceptance tests

| Check | Result or expected behavior |
| --- | --- |
| Row grain | 8,523 unique product-outlet pairs across 1,559 products and ten outlets |
| Measure behavior | The median within-item range is 2.90 across repeatedly listed products. The maximum is 4.00. Confirm whether Sales might represent a price |
| Store fields | Three outlet IDs have conflicting sizes. The notebook isolates them. The dashboard filters on format and tier |
| Matched means | Reset and select Shared basket. Tier means display 140.6297, 140.6324 and 140.6326 |
| Store removal | Excluding OUT018 leaves 1,169 shared products. The Tier 3 minus Tier 1 gap falls to −0.0288 |
| Coverage failure | Select Supermarket Type1 and remove OUT013. The 743-product basket disappears because no Tier 3 outlet remains |
| Category check | Select Seafood across all formats. Nine products are shared. The default threshold flags low coverage |

Execute the [notebook instructions](README.md#run-the-analysis), then run `python refresh_dashboard.py`, `python refresh_dashboard.py --check` and `python -m unittest -v`. The tests compare the dashboard inputs to the notebook CSV and check that categories partition the full selection.

## Staged delivery

1. **Establish the measure.** The data steward requests a product and outlet crosswalk, dated receipt lines, units, returns, currency and the reporting window. Reconcile item-store totals to net receipt values where the definitions agree. Keep price and volume separate. Resolve any mismatch before using the field for demand planning.
2. **Define the pilot.** Retail operations pairs eligible stores by format, baseline demand and footfall. Use historical store-week variability to determine the required number of pairs and weeks. Randomly assign one outlet in each pair to the wider range. Freeze the eligible list and trial window before launch.
3. **Assess economics.** Finance compares the change in category contribution per store-week across pilot and control outlets, allowing for cost of goods, markdowns, incremental waste, substitution and rollout costs without double counting. Record stockouts and availability. Expand only if the agreed profit and service criteria hold.

**Limits.** The workbook provides no dates, unit volumes or verified currency. The ten outlets do not establish a representative market sample. A changed basket after store removal combines a store effect and product selection. No realized gains or causal lift can be inferred.
