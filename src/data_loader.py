import pandas as pd


def load_data():

    df = pd.read_csv(
        "data/Superstore.csv",
        encoding="latin1"
    )

    if "Order Date" in df.columns:
        df["Order Date"] = pd.to_datetime(df["Order Date"])

    if "Ship Date" in df.columns:
        df["Ship Date"] = pd.to_datetime(df["Ship Date"])

    return df