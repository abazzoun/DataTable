import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from load_csv import load


def get_country_data(
        df: pd.DataFrame,
        country: str,
        years: list[str]) -> pd.DataFrame | None:
    """Extract population data for a country with its years."""
    country_data = df[df["country"] == country]

    if country_data.empty:
        return None

    return pd.DataFrame({
        "year": years,
        "population": country_data[years].iloc[0].values
    })


def main():
    """Plot population projections for the campus and another country."""
    df = load("population_total.csv")
    if df is None:
        return

    years = [str(year) for year in range(1800, 2051)]
    required_columns = ["country", *years]
    missing_columns = [column for column in required_columns
                       if column not in df.columns]
    if missing_columns:
        print("Error: The dataset is missing required columns.")
        return

    country1 = "Lebanon"
    country2 = "Belgium"

    population1 = get_country_data(df, country1, years)
    population2 = get_country_data(df, country2, years)

    if population1 is None or population2 is None:
        print("Country not found.")
        return

    population1["country"] = country1
    population2["country"] = country2

    plot_data = pd.concat([population1, population2], ignore_index=True)

    values = plot_data["population"].astype(str)
    values = values.str.replace("k", "e3", regex=False)
    values = values.str.replace("M", "e6", regex=False)
    values = values.str.replace("B", "e9", regex=False)

    plot_data["population"] = pd.to_numeric(
        values,
        errors="coerce"
    )

    plot_data["year"] = plot_data["year"].astype(int)

    sns.lineplot(
        data=plot_data,
        x="year",
        y="population",
        hue="country"
    )

    plt.title("Population Projections")
    plt.xlabel("Year")
    plt.ylabel("Population")
    plt.xlim(1800, 2050)

    plt.savefig("population.png")
    plt.show()


if __name__ == "__main__":
    main()
