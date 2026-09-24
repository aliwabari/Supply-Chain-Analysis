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

## Preview

The repository contains three dashboard captures: [view 1](Screenshot%202026-06-08%20022110.png), [view 2](Screenshot%202026-06-08%20022130.png), and [view 3](Screenshot%202026-06-08%20022149.png).

## Analytical cautions

- Compare shipping modes using a **late-delivery rate** as well as the number of late orders; raw counts depend on the number of orders handled.
- Validate what constitutes an order, how profit is calculated, and whether delivery status and late-delivery flags agree before treating a chart as a business conclusion.
- The repository labels the source as DataCo, but does not yet include an original download URL, license, or field-level data dictionary. Add those details when verified.

## Tools and files

Power BI Desktop, Power Query, and DAX. The PBIX is the interactive report; `data/` contains CSV inputs; the PNG files show report views.
