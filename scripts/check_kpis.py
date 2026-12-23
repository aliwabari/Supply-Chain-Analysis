"""Recalculate the report's key figures from the source CSV."""
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data" / "DataCoSupplyChainDataset.csv"
COLUMNS = ["Order Id", "order date (DateOrders)", "Delivery Status", "Shipping Mode", "Market", "Sales", "Benefit per order"]


def main():
    lines = pd.read_csv(DATA, encoding="latin1", usecols=COLUMNS)
    orders = lines.drop_duplicates("Order Id")

    # The Power BI measure counts order timestamps, so each must match one order.
    if lines["order date (DateOrders)"].nunique() != len(orders):
        raise ValueError("Order timestamps no longer identify orders one to one")

    late = orders["Delivery Status"].eq("Late delivery")
    on_time = orders["Delivery Status"].isin(["Shipping on time", "Advance shipping"])
    sales, profit = lines["Sales"].sum(), lines["Benefit per order"].sum()

    print(f"Order lines:          {len(lines):,}")
    print(f"Orders:               {len(orders):,}")
    print(f"Sales:                ${sales:,.0f}")
    print(f"Profit margin:        {profit / sales:.1%}")
    print(f"Avg profit per order: ${profit / len(orders):.2f}")
    print(f"Late delivery:        {late.mean():.1%}")
    print(f"On time or early:     {on_time.mean():.1%}")
    for column in ("Shipping Mode", "Market"):
        print(f"\nLate delivery by {column.lower()}")
        for name, rate in late.groupby(orders[column]).mean().sort_values(ascending=False).items():
            print(f"  {name:<16}{rate:.1%}")


if __name__ == "__main__":
    main()
