# Retail sales & profitability

Which categories retain margin after discounts?

**Synthetic portfolio study** · 5,000 unique records from 2025. All relationships reflect simulation choices. No personal records or external API calls.

## Explore

Download and extract this repository. Open **dashboard.html** in a browser. Select a region or period and compare groups. All figures respond to the same filters. The dashboard runs offline.

## What the sample shows

Each row is a sale in INR. Furniture has the highest simulated cost share. Check the 20% and 30% discount bands for losses. Margin divides total profit by net sales, weighting large transactions appropriately. Discount is in percentage points. Format Margin as a percentage. Demand response and overhead are excluded.

First rows of the unfiltered SQL result, in query order

```csv
category,band,sales,profit,margin_pct
Furniture,30%,7720090,-1334966,-17.29
Technology,30%,6970670,-384712,-5.52
Furniture,20%,8588160,-214693,-2.5
Technology,20%,8515760,641362,7.53
Furniture,10%,9671310,884990,9.15
```

## Reproduce

From this directory with Python 3.11 or 3.12

```sh
python -m pip install -r requirements.txt
python run.py
```

The script overwrites generated files. It creates raw.csv with 25 duplicate exports, normalizes area labels, validates the data, writes facts.csv and executes analysis.sql in SQLite to produce numbered summary CSVs. It embeds the cleaned records in template.html to regenerate dashboard.html. Edit the template to change the design. The SQL also targets PostgreSQL using the same facts table and numeric types for quantities and amounts.

## Power BI Desktop

1. Import facts.csv as **facts**. Set event_date to Date, month to Text and id to Whole number. Keep amounts and coordinates numeric.
2. Add each line of measures.dax separately with Modeling → New measure. Place each measure on a card.
3. Add slicers for area, month, category, band. Plot the first measure by month sorted ascending. Build a matrix with the row hierarchy area → category → band and enable drill down. Compare the remaining measures at each level.
4. Check unfiltered numbers against the SQL summaries and browser dashboard before saving the report. The repository supplies build instructions and measures, without a native PBIX file.
