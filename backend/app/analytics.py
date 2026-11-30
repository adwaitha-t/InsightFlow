import pandas as pd


def calculate_total_sales(df: pd.DataFrame) -> float:
    """Calculate total sales."""
    if "sales" not in df.columns:
        return 0.0

    sales = pd.to_numeric(df["sales"], errors="coerce")
    return float(sales.sum())


def calculate_total_profit(df: pd.DataFrame) -> float:
    """Calculate total profit."""
    if "profit" not in df.columns:
        return 0.0

    profit = pd.to_numeric(df["profit"], errors="coerce")
    return float(profit.sum())


def calculate_average_sales(df: pd.DataFrame) -> float:
    """Calculate average sales."""
    if "sales" not in df.columns:
        return 0.0

    sales = pd.to_numeric(df["sales"], errors="coerce")
    return float(sales.mean()) if sales.notna().any() else 0.0


def calculate_total_records(df: pd.DataFrame) -> int:
    """Calculate total number of records."""
    return int(len(df))
def fill_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """Fill missing numeric values with column means."""

    df = df.copy()

    numeric_columns = df.select_dtypes(include="number").columns

    for column in numeric_columns:
        if df[column].isnull().any():
            mean_value = df[column].mean()

            if pd.notna(mean_value):
                df[column] = df[column].fillna(mean_value)

    return df


def calculate_sales_by_region(df: pd.DataFrame) -> dict:
    if "sales" not in df.columns or "region" not in df.columns:
        return {}

    result = df.groupby("region")["sales"].sum()

    return {
        str(region): float(sales)
        for region, sales in result.items()
    }

def calculate_sales_by_product(df: pd.DataFrame) -> dict:
    if "sales" not in df.columns or "product" not in df.columns:
        return {}

    result = df.groupby("product")["sales"].sum()

    return {
        str(product): float(sales)
        for product, sales in result.items()
    }

def calculate_sales_by_category(df: pd.DataFrame) -> dict:
    required = {"category", "sales", "profit"}

    if not required.issubset(df.columns):
        return {}

    result = df.groupby("category")[["sales", "profit"]].sum()

    return {
        str(category): {
            "sales": float(row["sales"]),
            "profit": float(row["profit"])
        }
        for category, row in result.iterrows()
    }

def calculate_top_products(df: pd.DataFrame, limit: int = 5) -> dict:
    if "product" not in df.columns or "sales" not in df.columns:
        return {}

    result = (
        df.groupby("product")["sales"]
        .sum()
        .sort_values(ascending=False)
        .head(limit)
    )

    return {
        str(product): float(sales)
        for product, sales in result.items()
    }

