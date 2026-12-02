
import pandas as pd


def data_analyst_agent(file_path):

    df = pd.read_csv(file_path)

    print("\n FUTUREPULSE AI - DATA ANALYSIS REPORT\n")

    print("Dataset Preview:")
    print(df.head())

    print("\nDataset Information:")
    print(df.describe(include="all"))

    if "Sales" in df.columns:
        print("\nTotal Sales:", df["Sales"].sum())
        print("Average Sales:", df["Sales"].mean())

    if "Product" in df.columns and "Sales" in df.columns:
        print("\nHighest Sales Product:")
        print(df.groupby("Product")["Sales"].sum().idxmax())

        print("\nLowest Sales Product:")
        print(df.groupby("Product")["Sales"].sum().idxmin())

    return df


if __name__ == "__main__":
    data_analyst_agent("data/sales.csv")
