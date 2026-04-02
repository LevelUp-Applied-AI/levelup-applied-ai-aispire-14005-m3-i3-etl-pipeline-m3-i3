"""ETL Pipeline — Amman Digital Market Customer Analytics

Extracts data from PostgreSQL, transforms it into customer-level summaries,
validates data quality, and loads results to a database table and CSV file.
"""
from sqlalchemy import create_engine
import pandas as pd
import os


def extract(engine):
    customers = pd.read_sql("SELECT * FROM customers", engine)
    products = pd.read_sql("SELECT * FROM products", engine)
    orders = pd.read_sql("SELECT * FROM orders", engine)
    order_items = pd.read_sql("SELECT * FROM order_items", engine)

    print("✅ Extracted tables:")
    print("customers:", len(customers))
    print("products:", len(products))
    print("orders:", len(orders))
    print("order_items:", len(order_items))

    return {
        "customers": customers,
        "products": products,
        "orders": orders,
        "order_items": order_items,
    }


def transform(data_dict):

    customers = data_dict["customers"]
    products = data_dict["products"]
    orders = data_dict["orders"]
    order_items = data_dict["order_items"]

    # join orders + order_items
    df = orders.merge(order_items, on="order_id")

    # join products
    df = df.merge(products, on="product_id")

    # filter cancelled orders
    df = df[df["status"] != "cancelled"]

    # filter suspicious quantities
    df = df[df["quantity"] <= 100]

    # compute line total
    df["line_total"] = df["quantity"] * df["unit_price"]

    # -------- customer aggregations --------

    customer_summary = df.groupby("customer_id").agg(
        total_orders=("order_id", "nunique"),
        total_revenue=("line_total", "sum"),
    ).reset_index()

    customer_summary["avg_order_value"] = (
        customer_summary["total_revenue"]
        / customer_summary["total_orders"]
    )

    # -------- top category --------
    cat_rev = (
        df.groupby(["customer_id", "category"])["line_total"]
        .sum()
        .reset_index()
    )

    top_category = (
        cat_rev.sort_values(
            ["customer_id", "line_total"],
            ascending=[True, False]
        )
        .drop_duplicates("customer_id")
        [["customer_id", "category"]]
        .rename(columns={"category": "top_category"})
    )

    customer_summary = customer_summary.merge(
        top_category, on="customer_id"
    )

    # add customer info
    customer_summary = customer_summary.merge(
        customers[["customer_id", "customer_name", "city"]],
        on="customer_id"
    )

    print("✅ Transform complete:", len(customer_summary), "customers")

    return customer_summary

def validate(df):

    results = {}

    results["no_null_ids"] = (
        df["customer_id"].notnull().all()
        and df["customer_name"].notnull().all()
    )

    results["positive_revenue"] = (df["total_revenue"] > 0).all()

    results["no_duplicates"] = not df["customer_id"].duplicated().any()

    results["positive_orders"] = (df["total_orders"] > 0).all()

    for k, v in results.items():
        print(f"{k}: {'PASS' if v else 'FAIL'}")

    if not all(results.values()):
        raise ValueError("❌ Data validation failed")

    print("✅ Validation passed")

    return results

def load(df, engine, csv_path):

    os.makedirs(os.path.dirname(csv_path), exist_ok=True)

    df.to_sql(
        "customer_analytics",
        engine,
        if_exists="replace",
        index=False
    )

    df.to_csv(csv_path, index=False)

    print(f"✅ Loaded {len(df)} rows")

def main():

    db_url = os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg://postgres:postgres@localhost:5432/amman_market"
    )

    engine = create_engine(db_url)

    print("🚀 Starting ETL pipeline")

    data = extract(engine)
    transformed = transform(data)
    validate(transformed)

    load(
        transformed,
        engine,
        "output/customer_analytics.csv"
    )

    print("🎉 ETL pipeline completed")

if __name__ == "__main__":
    main()
