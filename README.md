# Superstore Retail Sales Analysis

End-to-end analysis of 9,900+ retail orders from a Superstore dataset — combining Python-based exploratory data analysis with an interactive Power BI dashboard covering sales trends, regional/category performance, and the relationship between discounting and profitability.

## Tools Used
- Python (Pandas, Matplotlib)
- Power BI, DAX

## Key Insights
1. Sales grew ~50% from 2014 to 2017, with a slight dip in 2015.
2. Strong seasonality: Sep–Dec generates 3–5x higher sales than Jan–Feb.
3. ~18.7% of orders (1,871 out of 9,994) were loss-making.
4. Loss-making orders carried a 48% average discount vs. 15.6% overall — discounts above ~40% consistently erode profitability.
5. West and East regions are the most profitable; Central is the weakest.
6. Consumer segment drives over half (50.6%) of total sales.

## Python EDA

Exploratory analysis performed in `superstore_analysis.py` — data cleaning, groupby analysis (category, region, segment, discount), loss-order analysis, and time-based trend analysis, with 6 visualizations built in Matplotlib.

| Year-wise Sales | Month-wise Seasonality |
|---|---|
| ![Year Sales](year_wise_sales.png) | ![Month Trend](Month_wise_sales_trend.png) |

| Region-wise Profit | Segment-wise Sales |
|---|---|
| ![Region Profit](Region_wise_profit.png) | ![Segment Sales](segment_sales_pie.png) |

| Discount vs Profit |
|---|
| ![Discount vs Profit](discount_vs_profit_scatter.png) |

## Power BI Dashboard

Interactive dashboard (`superstore_dashboard.pbix`) with KPI cards (Total Sales, Total Profit, Order Count, Loss Orders %), a monthly sales trend, region/category breakdowns, segment distribution, and a discount-vs-profit scatter analysis with custom DAX measures.

![Dashboard](dashboard_screenshot.png)

## Dataset
[Sample Superstore Dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final) (Kaggle)
