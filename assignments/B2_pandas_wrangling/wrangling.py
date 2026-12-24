"""Assignment B2: Pandas wrangling on the Bazaar Online shop data.

Twelve business questions. Each function receives the DataFrames it needs, loaded with
`load_shop` (dates already parsed). Revenue counts DELIVERED orders only; a line's revenue is
quantity * unit_price.

    uv run pytest -v
"""

from pathlib import Path

import pandas as pd


def load_shop(data_dir: Path = Path("data/shop")) -> dict[str, pd.DataFrame]:  # keep
    """Given to you."""
    return {
        "customers": pd.read_csv(data_dir / "customers.csv", parse_dates=["signup_date"]),
        "products": pd.read_csv(data_dir / "products.csv"),
        "orders": pd.read_csv(data_dir / "orders.csv", parse_dates=["order_date"]),
        "order_items": pd.read_csv(data_dir / "order_items.csv"),
    }


def _lines(orders: pd.DataFrame, items: pd.DataFrame) -> pd.DataFrame:  # keep
    """Given to you: every order line joined to its order, with a revenue column (all statuses)."""
    return items.assign(revenue=items["quantity"] * items["unit_price"]).merge(orders, on="order_id")


def payment_method_share(orders: pd.DataFrame) -> pd.Series:
    """% of DELIVERED orders paid with each method, rounded to 1, largest first."""
  
    delivered_orders = orders[orders["status"] == "DELIVERED"]
    payment_counts = delivered_orders["payment_method"].value_counts()
    total_delivered = payment_counts.sum()
    return (payment_counts / total_delivered * 100).round(1).sort_values(ascending=False)


def average_order_value(orders: pd.DataFrame, items: pd.DataFrame) -> int:
    """Mean total of a delivered order, rounded to the nearest rupee (int)."""
    delivered_orders = orders[orders["status"] == "DELIVERED"]
    total_revenue = delivered_orders["revenue"].sum()
    total_orders = delivered_orders.shape[0]
    return round(total_revenue / total_orders) if total_orders > 0 else 0


def aov_by_segment(orders: pd.DataFrame, items: pd.DataFrame, customers: pd.DataFrame) -> pd.Series:
    """Average delivered order value per customer segment, rounded to the nearest rupee, highest first."""
    # TODO: write your code here
    delivered_orders = orders[orders["status"] == "DELIVERED"]
    aov = delivered_orders.groupby("customer_id")["revenue"].sum() / delivered_orders.groupby("customer_id").size()
    return aov.round(0).sort_values(ascending=False)


def return_rate_by_category(orders: pd.DataFrame, items: pd.DataFrame, products: pd.DataFrame) -> pd.Series:
    """% of order LINES in each category whose order was Returned (out of all lines, any status),
    rounded to 1, highest first."""
    lines = items.merge(orders[["order_id", "status"]], on="order_id").merge(
        products[["product_id", "category"]], on="product_id"
    )
    return (
        lines.assign(returned=lines["status"] == "Returned")
        .groupby("category")["returned"]
        .mean()
        .mul(100)
        .round(1)
        .sort_values(ascending=False)
    )


def repeat_customer_share(orders: pd.DataFrame) -> float:
    """Among customers with at least one delivered order, the % with two or more, rounded to 1."""
    
    delivered_orders = orders[orders["status"] == "DELIVERED"]
    customer_order_counts = delivered_orders.groupby("customer_id").size()
    repeat_customers = customer_order_counts[customer_order_counts >= 2].count()
    total_customers = customer_order_counts.count()
    return round((repeat_customers / total_customers) * 100, 1) 
    


def top_city_per_category(orders, items, products, customers) -> pd.DataFrame:
    """For each category, the city with the highest delivered revenue.

    Columns: category, city, revenue. One row per category, sorted by category A-Z, fresh index.
    Hint: groupby both, then sort and drop_duplicates("category"), or idxmax.
    """
    lines = _lines(orders, items).merge(products[["product_id", "category"]], on="product_id").merge(
        customers[["customer_id", "city"]], on="customer_id"
    )
    revenue_by_category_city = lines.groupby(["category", "city"])["revenue"].sum()
    top_cities = revenue_by_category_city.groupby("category").idxmax().reset_index()
    top_cities.columns = ["category", "city"]
    top_cities["revenue"] = top_cities.apply(lambda row: revenue_by_category_city[row["category"], row["city"]], axis=1)
    return top_cities.sort_values("category").reset_index(drop=True)
    


def first_order_month_counts(orders: pd.DataFrame) -> pd.Series:
    """How many customers placed their FIRST order (any status) in each month ("2025-01"...), in month order."""
    
    first_orders = orders.sort_values("order_date").drop_duplicates("customer_id", keep="first")
    first_orders["first_order_month"] = first_orders["order_date"].dt.to_period("M").astype(str)
    return first_orders.groupby("first_order_month").size().sort_index()    



def sale_uplift(orders: pd.DataFrame, items: pd.DataFrame) -> float:
    """Average daily delivered revenue during the 11.11 sale (9-13 November 2025, inclusive) divided by
    the average daily delivered revenue in October 2025, rounded to 2."""
    delivered_lines = _lines(orders, items)
    delivered_lines = delivered_lines[delivered_lines["status"] == "Delivered"]
    daily_revenue = delivered_lines.groupby("order_date")["revenue"].sum()

    sale_days = pd.date_range("2025-11-09", "2025-11-13")
    october_days = pd.date_range("2025-10-01", "2025-10-31")
    sale_average = daily_revenue.reindex(sale_days, fill_value=0).mean()
    october_average = daily_revenue.reindex(october_days, fill_value=0).mean()
    return round(sale_average / october_average, 2)


def discounted_line_share(items: pd.DataFrame, products: pd.DataFrame) -> float:
    """% of order lines sold below the product's list price, rounded to 1."""
    lines = items.merge(products[["product_id", "price"]], on="product_id")
    return round(lines["unit_price"].lt(lines["price"]).mean() * 100, 1)


def products_never_sold(items: pd.DataFrame, products: pd.DataFrame) -> list[str]:
    """Names of products that appear in no order line at all, sorted A-Z."""
    # TODO: write your code here
    sold_product_ids = items["product_id"].unique()
    never_sold_products = products[~products["product_id"].isin(sold_product_ids)]
    return sorted(never_sold_products["name"].tolist())
    raise NotImplementedError


def month_over_month_growth(orders: pd.DataFrame, items: pd.DataFrame) -> pd.Series:
    """% change in delivered revenue from each month to the next, rounded to 1, indexed by the later
    month ("2025-02"...). The first month has no previous month, so it is not included."""
    # TODO: write your code here
    delivered_lines = _lines(orders, items)
    delivered_lines = delivered_lines[delivered_lines["status"] == "Delivered"]
    monthly_revenue = delivered_lines.groupby(delivered_lines["order_date"].dt.to_period("M"))["revenue"].sum()
    monthly_growth = monthly_revenue.pct_change().dropna() * 100
    monthly_growth.index = monthly_growth.index.astype(str)
    return monthly_growth.round(1)
    raise NotImplementedError


def top_customers(orders, items, customers, n: int) -> pd.DataFrame:
    """The n customers with the most delivered revenue. Columns: rank (1..n), customer_id, name, city,
    revenue. Ties broken by customer_id. Fresh index."""
    # TODO: write your code here
    delivered_lines = _lines(orders, items)
    delivered_lines = delivered_lines[delivered_lines["status"] == "Delivered"]
    revenue_by_customer = delivered_lines.groupby("customer_id")["revenue"].sum().reset _index()
    revenue_by_customer = revenue_by_customer.merge(customers[["customer_id", "name", "city"]], on="customer_id")
    revenue_by_customer = revenue_by_customer.sort_values(by=["revenue", "customer_id"], ascending=[False, True]).head(n)
    revenue_by_customer["rank"] = range(1, len(revenue_by_customer) + 1)
    return revenue_by_customer[["rank", "customer_id", "name", "city", "revenue"]].reset_index(drop=True)
    raise NotImplementedError
