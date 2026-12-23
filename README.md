# Supply Chain Analytics Dashboard

A Power BI case study built around the DataCo Supply Chain dataset. The report brings sales, delivery performance, and product/market profitability into three pages so the same dataset can be viewed from both commercial and logistics perspectives.

## Questions explored

- How do orders, sales, profit, margin, and late delivery change over time?
- Which markets and product categories account for the largest shares of sales and profit?
- How do shipping modes and destinations compare on delivery performance?

## Report pages

| Page | Focus |
| --- | --- |
| Executive Overview | Orders, sales, profit, margin, late delivery, time trends, and market contribution. |
| Logistics Performance | Late/on-time delivery, shipping days, modes, country, and delivery status. |
| Product & Market Analysis | Category and market profitability, including average profit per order. |

The report documentation describes a `FactSupplyChain` fact table and `DimDate`, `DimCategory`, and `DimMarket` dimensions. Review the relationships and DAX definitions in the PBIX before reusing any measure.

## Explore the report

1. Download [Dashboard_Supply_chain.pbix](Dashboard_Supply_chain.pbix) and open it in Power BI Desktop.
2. Review the three report pages and use their slicers to compare periods, markets, and delivery categories.
3. The repository includes [the original named dataset](data/DataCoSupplyChainDataset.csv) and [a phase-one CSV](data/DataCoSupplyChainDataset_phase1.csv). If refresh asks for a local file path, update the Power Query source to the location of the CSVs on your machine.

## Verified figures

`python scripts/check_kpis.py` (needs pandas) recalculates these from the source CSV:

| Measure | Result |
| --- | ---: |
| Orders | 65,752 (180,519 order lines) |
| Sales | $36.8M |
| Profit margin | 10.8% |
| Average profit per order | $60.33 |
| Late delivery | 54.8% |
| On time or early | 40.8% |

Late delivery is 54% to 55% in every market, but it differs sharply by shipping mode: First Class 95.3%, Second Class 76.7%, Same Day 46.1%, Standard Class 38.1%.

**Correction:** the first version of the report showed 181K orders and a 24% late rate. It counted order lines as orders, and `shipping delay flag` marks orders that arrived *early*. The corrected measures are in [dax/corrected_measures.dax](dax/corrected_measures.dax). The PBIX and the captures dated 2026-06-08 still show the first version.

## Preview

The repository contains three dashboard captures: [view 1](Screenshot%202026-06-08%20022110.png), [view 2](Screenshot%202026-06-08%20022130.png), and [view 3](Screenshot%202026-06-08%20022149.png).

## Analytical cautions

- Compare shipping modes using a **late-delivery rate** as well as the number of late orders; raw counts depend on the number of orders handled.
- Sales fall at the end of the trend because, from October 2017, orders drop from about three lines each to one, and the last period covers January 2018 only. Compare periods up to September 2017.
- Canceled orders (4.3%) stay in the total and count as neither late nor on time.
- The repository labels the source as DataCo, but does not yet include an original download URL, license, or field-level data dictionary. Add those details when verified.

## Tools and files

Power BI Desktop, Power Query, and DAX. The PBIX is the interactive report; `data/` contains CSV inputs; `dax/` contains the corrected measures; `scripts/` contains the figure check; the PNG files show report views.
