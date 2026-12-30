import matplotlib.pyplot as plt
import seaborn as sns
from load_csv import load


def main():
    df = load("life_expectancy_years.csv")
    if df is None:
        return

    country_data = df[df["country"] == "Lebanon"]
    if country_data.empty:
        print("Country not found.")
        return

    data = country_data.melt(
        id_vars="country",
        var_name="year",
        value_name="life_expectancy"
    )
    data["year"] = data["year"].astype(int)

    sns.lineplot(
        data=data,
        x="year",
        y="life_expectancy",
        label="Lebanon"
    )

    plt.title("Life expectancy over the years")
    plt.xlabel("Year")
    plt.ylabel("Life expectancy")
    plt.savefig("life_expectancy.png")
    plt.show()


if __name__ == "__main__":
    main()
