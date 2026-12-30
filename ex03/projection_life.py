import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from load_csv import load


def main():
    """Plot life expectancy against GDP per person for the year 1900."""
    income = load(
        "income_per_person_gdppercapita_ppp_inflation_adjusted.csv"
    )
    life = load("life_expectancy_years.csv")

    if income is None or life is None:
        return

    income_1900 = income[["country", "1900"]]
    life_1900 = life[["country", "1900"]]

    data = pd.merge(
        income_1900,
        life_1900,
        on="country"
    )
    data.columns = ["country", "gdp", "life_expectancy"]
    data = data.dropna(
        subset=["gdp", "life_expectancy"]
    )

    sns.scatterplot(
        data=data,
        x="gdp",
        y="life_expectancy",
    )

    plt.title("1900")
    plt.xlabel("Gross domestic product")
    plt.ylabel("Life Expectancy")
    plt.xscale("log")
    plt.savefig("projection_life.png")
    plt.show()


if __name__ == "__main__":
    main()
