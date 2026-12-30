import pandas as pd


def load(path: str) -> pd.DataFrame | None:
    """Load a CSV file and return its DataFrame."""
    try:
        df = pd.read_csv(path)
        print(f"Loading dataset of dimensions {df.shape}")
        return df

    except (
        FileNotFoundError, PermissionError, pd.errors.ParserError,
        pd.errors.EmptyDataError, UnicodeDecodeError
    ):
        print("Error: Could not load the dataset.")
        return None


def test():
    """tester"""
    df = load("life_expectancy_years.csv")
    if df is not None:
        print(df)


if __name__ == "__main__":
    test()
