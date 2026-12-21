# Blinkit grocery sales and assortment review

[Interactive case study](https://galilio1208.github.io/Galilio1208/cases/grocery.html) · [2-minute walkthrough](https://galilio1208.github.io/Galilio1208/cases/grocery.html#film) · [Offline dashboard](dashboard.html) · [Implementation plan and acceptance tests](IMPLEMENTATION.md)

[![Verify analysis](https://github.com/Galilio1208/Blinkit-Sales-Analysis-using-Python/actions/workflows/analysis.yml/badge.svg?branch=main)](https://github.com/Galilio1208/Blinkit-Sales-Analysis-using-Python/actions/workflows/analysis.yml) · [Portfolio](https://galilio1208.github.io/Galilio1208/)

**[Saurabh Malik](https://github.com/Galilio1208)** · [Executed notebook](Blinkit_Sales_Analysis.ipynb) · [Source workbook](BlinkIT%20Grocery%20Data.xlsx) · [Tier results](outputs/tier_comparison.csv) · [Category results](outputs/category_comparison.csv)

**Should Tier 3 get a wider assortment?** Hold that decision. Tier 3 leads Tier 1 by 40.35% on the sum of `Sales`. It also has four outlets to Tier 1’s three and 962 more listings. When each tier gets the same product mix and each product counts equally, all three averages round to 140.63.

![Tier 3 has 3,350 listings against 2,388 in Tier 1. All tiers average 140.63 on the same 1,259 products.](Images/tier_comparison.png)

## Explore the decision

Try **Supermarket Type1** and exclude OUT013. The comparison loses its only Tier 3 outlet. Across all formats, excluding one outlet at a time moves the matched Tier 3 minus Tier 1 gap from −0.0288 to +0.0111.

Download the HTML file and open it locally to use the dashboard offline. Run `python refresh_dashboard.py` after rebuilding the analysis, then `python refresh_dashboard.py --check` and `python -m unittest -v` to verify the report.

## What explains the difference?

The workbook contains **8,523 unique item and outlet pairs** across 1,559 products and ten outlets. Each pair counts as one listing. Units sold and transaction counts are unavailable.

- **Listing count.** At Tier 1’s average, the 962 additional listings account for 135,517.04 of the 135,735.22 difference. The change in the mean accounts for the remaining 218.18. This breakdown attributes 99.84% of the gap to the listing count.
- **Assortment.** The analysis averages each product across outlets in its tier and gives equal weight to the 1,259 products present in all three tiers. The largest difference between tier averages is below 0.01.
- **Store format.** Restricting the comparison to Supermarket Type1 leaves 743 shared products. The tier averages differ by less than 0.04, although only one Tier 3 outlet has that format.

## Verify the sales measure first

Of 1,550 products carried in multiple outlets, the largest within-product range in `Sales` is just 4.00. The median range is 2.90. Product means account for 99.97% of the variation in this sample. The workbook supplies no definition, transaction dates or currency. A price field could produce this pattern. Confirm the definition with the source owner and reconcile it against receipts before reporting revenue or estimating demand.

The notebook also flags **three outlet IDs with conflicting store sizes** and isolates them in the [size comparison](Images/sales_by_outlet_size.png). It retains rows with missing weights and excludes household, hygiene and unclassified items from the [fat-content comparison](Images/fat_content_by_outlet_tier_for_totalsales.png). [Opening years](Images/total_sales_by_outlet_establishment.png) group stores by vintage and cannot establish sales growth.

## What the category team could test

[Fruit and vegetables](Images/total_sales_item_type.png) lead on total Sales at 178,124.08 across 1,232 listings. Snack foods follow at 175,433.92 across 1,200 listings and average slightly more per listing. Both categories contain 220 distinct products.

After verifying the metric, pair stores with similar formats, footfall and baseline sales. Randomly assign one store per pair to test a wider range. Compare changes in gross profit per store-week after waste, markdowns and substitution. Track stockouts alongside profit and expand only if the gain covers rollout costs without reducing service.

## Run the analysis

Tested with Python 3.12. From the repository root, create an environment and execute the notebook with the [pinned dependencies](requirements.txt).

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.record_timing=False Blinkit_Sales_Analysis.ipynb
```

On Windows PowerShell use `.venv\Scripts\Activate.ps1` for activation. The notebook checks listing uniqueness, valid ratings, stable outlet attributes, totals and matched-product counts. It regenerates six charts in [Images](Images/) and two CSV summaries in [outputs](outputs/) from the included workbook. The checks use this workbook’s expected values and will flag a changed extract.
