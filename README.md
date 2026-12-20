# Grocery retail sales by outlet and assortment

**Saurabh Malik** · [Analytics portfolio](https://github.com/Galilio1208/ecommerce-dashboard/tree/main/portfolio) · [MRI capacity planning](https://github.com/Galilio1208/ecommerce-dashboard/tree/main/portfolio/hospital-capacity-review) · [Grid peak response](https://github.com/Galilio1208/ecommerce-dashboard/tree/main/portfolio/grid-peak-planning)

[Python notebook](Blinkit_Sales_Analysis%20.ipynb) · [Source workbook](BlinkIT%20Grocery%20Data.xlsx) · [Dependencies](requirements.txt)

## Does Tier 3 sell more per listing?

Tier 3 has the highest total sales in this dataset. Its average per item and outlet combination is almost identical to Tier 1 and Tier 2. **The difference in totals largely reflects how many item and outlet combinations appear in each tier.**

| Outlet tier | Item and outlet pairs | Total sales | Sales per pair |
| --- | ---: | ---: | ---: |
| Tier 1 | 2,388 | 336,397.81 | 140.87 |
| Tier 2 | 2,785 | 393,150.65 | 141.17 |
| Tier 3 | 3,350 | 472,133.03 | 140.94 |

The workbook contains 8,523 unique item and outlet pairs, 1,559 item identifiers and ten outlets. A row describes one pair. Transaction counts, units sold and time on shelf would require additional data.

![Total sales by grocery category](Images/total_sales_item_type.png)

## Implications for the category team

Fruit and vegetables lead on total sales at 178,124.08 across 1,232 pairs. Snack foods follow at 175,433.92 across 1,200 pairs and have slightly higher sales per pair. Test a wider assortment in comparable stores and track incremental gross profit, stockouts and waste before changing shelf space.

Explore [outlet size](Images/sales_by_outlet_size.png), [establishment year](Images/total_sales_by_outlet_establishment.png), [fat content](Images/total_sales_distribution_by_fatcontent.png) and [fat content by tier](Images/fat_content_by_outlet_tier_for_totalsales.png). Differences by establishment year may also reflect store type and size.

## Reproduce the comparison

Install the notebook dependencies with `python -m pip install -r requirements.txt openpyxl`. Launch Jupyter in the repository folder and replace the original machine-specific path in the import cell with the local workbook name.

```python
import pandas as pd

df = pd.read_excel("BlinkIT Grocery Data.xlsx")
assert not df.duplicated(["Item Identifier", "Outlet Identifier"]).any()
print(df.groupby("Outlet Location Type")["Sales"].agg(["count", "sum", "mean"]))
```

The notebook also standardises fat-content labels and explores sales and average ratings using pandas, Matplotlib and Seaborn.
