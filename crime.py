import os
import argparse
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

sns.set(style="whitegrid")


def get_day_hours() -> list:
    """Denní hodiny: 6:00-20:59."""
    return list(range(6, 21))


def get_night_hours() -> list:
    """Noční hodiny: 21:00-05:59."""
    return list(range(0, 6)) + list(range(21, 24))


def compute_active_population(population: int) -> tuple:
    """Odhadne aktivní populaci ve dne (75 % z celku) a v noci (třetina denní)."""
    day_active = population * 0.75
    night_active = day_active / 3
    return day_active, night_active


def to_percentage(counts: pd.Series, total: int) -> pd.Series:
    """Přepočítá počty na procenta z total."""
    if total == 0:
        raise ValueError("Celkový počet záznamů musí být větší než 0.")
    return (counts / total) * 100


def victimization_rate(crime_count: int, active_population: float) -> float:
    """Podíl počtu trestných činů na aktivní populaci, v procentech."""
    if active_population == 0:
        raise ValueError("Aktivní populace nesmí být 0.")
    return (crime_count / active_population) * 100


def day_night_split(df: pd.DataFrame) -> tuple:
    """Rozdělí záznamy podle sloupce Hour na denní a noční a vrátí jejich počty."""
    day_count = df[df["Hour"].isin(get_day_hours())].shape[0]
    night_count = df[df["Hour"].isin(get_night_hours())].shape[0]
    return day_count, night_count


class CrimeAnalyzer:
    """Načte data o kriminalitě a vykreslí sadu grafů nad nimi."""

    def __init__(self, file_path: str, population: int = 2664000):
        self.file_path = file_path
        self.population = population
        self.df = None

    def load_data(self) -> pd.DataFrame:
        """Načte CSV a doplní sloupce Hour, DayOfWeek, Month, Year odvozené z Date."""
        if not os.path.exists(self.file_path):
            raise FileNotFoundError(f"Soubor nebyl nalezen: {self.file_path}")

        df = pd.read_csv(self.file_path)
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
        df["Hour"] = df["Date"].dt.hour
        df["DayOfWeek"] = df["Date"].dt.day_name()
        df["Month"] = df["Date"].dt.month_name()
        df["Year"] = df["Date"].dt.year

        self.df = df
        return df

    def plot_crime_type_distribution(self, top_n: int = 15):
        """Sloupcový graf top_n nejčastějších typů trestných činů."""
        plt.figure(figsize=(12, 6))
        self.df["Primary Type"].value_counts().head(top_n).plot(kind="bar", color="skyblue")
        plt.title(f"Distribution of Top {top_n} Types of Crime")
        plt.xlabel("Type of Offense")
        plt.ylabel("Number of Cases")
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()
        plt.show()

    def plot_top_locations(self, top_n: int = 10):
        """Top_n nejčastějších míst trestného činu, v procentech z celku."""
        top_locations = self.df["Location Description"].value_counts().head(top_n)
        pct = to_percentage(top_locations, self.df.shape[0]).reset_index()
        pct.columns = ["Location", "Percentage"]

        plt.figure(figsize=(10, 6))
        sns.barplot(data=pct, y="Location", x="Percentage", hue="Location", palette="cubehelix", legend=False)
        plt.title(f"Top {top_n} Locations by Percentage of Total Crimes")
        plt.xlabel("Percentage of Crimes (%)")
        plt.ylabel("Location")
        plt.tight_layout()
        plt.show()

    def plot_hourly_distribution(self):
        """Rozložení kriminality podle hodiny dne (0-23), v procentech z celku."""
        hourly_counts = self.df["Hour"].value_counts().reindex(range(24), fill_value=0).sort_index()
        hourly_pct = to_percentage(hourly_counts, self.df.shape[0])

        plt.figure(figsize=(10, 5))
        sns.barplot(x=hourly_pct.index, y=hourly_pct.values, hue=hourly_pct.index, palette="coolwarm", legend=False)
        plt.title("Crime Frequency by Hour (% of Total Crimes)")
        plt.xlabel("Hour of Day")
        plt.ylabel("Percentage (%)")
        plt.tight_layout()
        plt.show()

    def plot_weekday_distribution(self):
        """Rozložení kriminality podle dne v týdnu, v procentech z celku."""
        day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        weekday_counts = self.df["DayOfWeek"].value_counts().reindex(day_order, fill_value=0)
        weekday_pct = to_percentage(weekday_counts, self.df.shape[0])

        plt.figure(figsize=(10, 5))
        sns.barplot(x=weekday_pct.index, y=weekday_pct.values, hue=weekday_pct.index, palette="magma", legend=False)
        plt.title("Crime Frequency by Day of Week (% of Total Crimes)")
        plt.xlabel("Day")
        plt.ylabel("Percentage (%)")
        plt.tight_layout()
        plt.show()

    def plot_monthly_distribution(self):
        """Rozložení kriminality podle měsíce, v procentech z celku."""
        month_order = [
            "January", "February", "March", "April", "May", "June",
            "July", "August", "September", "October", "November", "December",
        ]
        month_counts = self.df["Month"].value_counts().reindex(month_order, fill_value=0)
        month_pct = to_percentage(month_counts, self.df.shape[0])

        plt.figure(figsize=(12, 5))
        sns.barplot(x=month_pct.index, y=month_pct.values, hue=month_pct.index, palette="plasma", legend=False)
        plt.title("Crime Frequency by Month (% of Total Crimes)")
        plt.xlabel("Month")
        plt.ylabel("Percentage (%)")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

    def plot_yearly_trend(self):
        """Vývoj počtu trestných činů podle roku."""
        yearly = self.df["Year"].value_counts().sort_index()

        plt.figure(figsize=(10, 5))
        sns.lineplot(x=yearly.index, y=yearly.values, marker="o", color="crimson")
        plt.title("Crime Trends Over Years")
        plt.xlabel("Year")
        plt.ylabel("Number of Crimes")
        plt.grid(alpha=0.3)
        plt.tight_layout()
        plt.show()

    def plot_day_vs_night(self):
        """Míra viktimizace den vs. noc: počet činů podělený aktivní populací dané doby."""
        day_active, night_active = compute_active_population(self.population)
        day_count, night_count = day_night_split(self.df)

        day_pct = victimization_rate(day_count, day_active)
        night_pct = victimization_rate(night_count, night_active)

        plt.figure(figsize=(6, 5.5))
        labels = ["Day (6–21)", "Night (21–6)"]
        sns.barplot(x=labels, y=[day_pct, night_pct], hue=labels, palette=["#009E73", "#E69F00"], legend=False)
        plt.title("Victimization Rate (% of Active Population)\nDay vs Night")
        for i, val in enumerate([day_pct, night_pct]):
            plt.text(i, val, f"{val:.2f}%", ha="center", va="bottom", fontsize=12)
        plt.tight_layout()
        plt.show()

    def plot_day_vs_night_by_type(self):
        """Stejná míra viktimizace den vs. noc, zvlášť pro každý typ trestného činu."""
        day_active, night_active = compute_active_population(self.population)
        crime_types = self.df["Primary Type"].dropna().unique()

        for crime in crime_types:
            df_crime = self.df[self.df["Primary Type"] == crime]
            day_count, night_count = day_night_split(df_crime)
            d_pct = victimization_rate(day_count, day_active)
            n_pct = victimization_rate(night_count, night_active)

            plt.figure(figsize=(6, 5.5))
            labels = ["Day", "Night"]
            sns.barplot(x=labels, y=[d_pct, n_pct], hue=labels, palette=["#5DADE2", "#AF7AC5"], legend=False)
            plt.title(crime, fontsize=10, wrap=True)
            plt.ylabel("% of Active Pop")
            for j, val in enumerate([d_pct, n_pct]):
                plt.text(j, val, f"{val:.3f}%", ha="center", va="bottom", fontsize=10)
            plt.tight_layout()
            plt.show()

    def run_all(self):
        """Načte data a postupně vykreslí všechny grafy."""
        self.load_data()
        self.plot_crime_type_distribution()
        self.plot_top_locations()
        self.plot_hourly_distribution()
        self.plot_weekday_distribution()
        self.plot_monthly_distribution()
        self.plot_yearly_trend()
        self.plot_day_vs_night()
        self.plot_day_vs_night_by_type()


def parse_arguments() -> argparse.Namespace:
    """Zpracuje argumenty příkazové řádky: cestu k souboru a odhad populace."""
    parser = argparse.ArgumentParser(
        description="Analýza kriminality z CSV souboru."
    )
    parser.add_argument(
        "file_path",
        nargs="?",
        default=None,
        help="Cesta k CSV souboru s daty o kriminalitě.",
    )
    parser.add_argument(
        "--population",
        type=int,
        default=2664000,
        help="Odhadovaná celková populace oblasti (výchozí 2664000).",
    )
    return parser.parse_args()


def get_file_path(args: argparse.Namespace) -> str:
    """Vrátí cestu k souboru z argumentu, jinak se na ni zeptá uživatele."""
    if args.file_path:
        return args.file_path
    return input("Zadejte cestu k CSV souboru s daty: ").strip()


def main():
    """Vstupní bod skriptu."""
    args = parse_arguments()
    file_path = get_file_path(args)

    analyzer = CrimeAnalyzer(file_path, population=args.population)
    analyzer.run_all()


if __name__ == "__main__":
    main()