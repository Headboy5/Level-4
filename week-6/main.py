import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pathlib import Path


employmentFile = r"C:\Users\steph\Downloads\Employment rate.xls"
populationFile = r"C:\Users\steph\Downloads\pop.xlsx"


def lectureReview() -> None:
    answers = [
        "Data is recorded information. Four types are nominal, ordinal, interval, and ratio.",
        "Data analysis examines data to find meaning. The six steps are ask, prepare, process, analyse, share, and act.",
        "The four types are descriptive, diagnostic, predictive, and prescriptive analysis.",
        "Data visualisation presents data graphically. It makes patterns, comparisons, trends, and outliers easier to see.",
        "Bar charts compare categories. Line charts show change over time. Scatter plots show relationships.",
        "Histograms show distributions. Box plots compare distributions. Heatmaps use colour to show values in a matrix.",
        "A bar chart presents values for separate categories and is appropriate when comparing groups.",
        "A line chart presents change or trends and is appropriate for ordered or time-based data.",
        "A pie chart presents parts of one whole and is appropriate for a small number of categories.",
        "A scatter plot presents the relationship between two numeric variables.",
        "A histogram groups numeric values into bins to show their distribution.",
        "A box plot shows the median, quartiles, spread, and possible outliers.",
        "A heatmap uses colour intensity to show values, such as a correlation matrix.",
    ]

    for number, answer in enumerate(answers, 1):
        print(f"{number}. {answer}")


def analyseTips() -> None:
    tips = sns.load_dataset("tips")
    tips = tips.rename(columns={"sex": "gender"})

    print("Tips dataset")
    print("-------------------------")
    print(tips)
    print()
    print(f"Mean total bill: {tips['total_bill'].mean():.2f}")
    print(f"Median total bill: {tips['total_bill'].median():.2f}")
    print(f"Maximum total bill: {tips['total_bill'].max():.2f}")
    print(f"Minimum total bill: {tips['total_bill'].min():.2f}")
    print()
    print("Average tip by gender")
    print(tips.groupby("gender", observed=True)["tip"].mean())
    print()
    print("Average tip by smoker status")
    print(tips.groupby("smoker", observed=True)["tip"].mean())


def getYearColumn(data: pd.DataFrame) -> str:
    for column in data.columns:
        name = str(column).strip().lower()
        if name in {"year", "date", "time"}:
            return column
    return data.columns[0]


def getNumericColumns(data: pd.DataFrame, yearColumn: str) -> list[str]:
    columns = []
    for column in data.columns:
        if column != yearColumn:
            values = pd.to_numeric(data[column], errors="coerce")
            if values.notna().any():
                columns.append(column)
    return columns


def getRegionalColumns(data: pd.DataFrame, numericColumns: list[str]) -> list[str]:
    regions = ["Scotland", "England", "Wales", "Northern Ireland"]
    selected = []
    for region in regions:
        matches = [
            column for column in numericColumns
            if str(column).strip().lower().startswith(
                f"{region.lower()} population"
            )
        ]
        if matches:
            selected.append(matches[0])
    return selected


def prepareData(path: str) -> tuple[pd.DataFrame, str, list[str]]:
    filePath = Path(path)
    if not filePath.exists():
        raise FileNotFoundError(f"File not found: {filePath}")

    data = pd.read_excel(filePath, engine="calamine")
    yearColumn = getYearColumn(data)
    data["_period"] = data[yearColumn].astype(str).str.strip()
    data[yearColumn] = pd.to_numeric(
        data[yearColumn].astype(str).str.extract(r"(\d{4})")[0],
        errors="coerce",
    )
    data = data.dropna(subset=[yearColumn])
    data[yearColumn] = data[yearColumn].astype(int)
    numericColumns = getNumericColumns(data, yearColumn)
    return data, yearColumn, numericColumns


def employmentRates() -> None:
    data, yearColumn, numericColumns = prepareData(employmentFile)
    if not numericColumns:
        raise ValueError("No numeric employment-rate column was found.")

    rateColumn = numericColumns[0]
    data[rateColumn] = pd.to_numeric(data[rateColumn], errors="coerce")
    historical = data[data[yearColumn].between(1971, 2025)].dropna(subset=[rateColumn])
    recent = data[data[yearColumn].between(2026, 2026)].dropna(subset=[rateColumn])
    monthsInOrder = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul",
                     "Aug", "Sep", "Oct", "Nov", "Dec"]
    recentMonths = recent["_period"].str.split().str[-1].str.title()
    recent = recent[recentMonths.isin(monthsInOrder)].copy()
    recentMonths = recent["_period"].str.split().str[-1].str.title()
    recent["_month"] = pd.Categorical(
        recentMonths, categories=monthsInOrder, ordered=True
    )
    recent = recent.sort_values("_month")
    if historical.empty:
        raise ValueError("No employment-rate data was found for 1971-2025.")
    annualHistorical = (
        historical.groupby(yearColumn, as_index=False)[rateColumn]
        .mean()
        .sort_values(yearColumn)
    )

    print("Employment rate statistics, 1971-2025")
    print("-------------------------")
    print(f"Mean: {historical[rateColumn].mean():.2f}")
    print(f"Median: {historical[rateColumn].median():.2f}")
    print(f"Maximum: {historical[rateColumn].max():.2f}")
    print(f"Minimum: {historical[rateColumn].min():.2f}")

    outputDirectory = Path("week6_lab1_plots")
    outputDirectory.mkdir(parents=True, exist_ok=True)

    figure, axis = plt.subplots(figsize=(10, 5))
    axis.plot(annualHistorical[yearColumn], annualHistorical[rateColumn], marker="o")
    axis.set_title("Employment Rate, 1971-2025")
    axis.set_xlabel("Year")
    axis.set_ylabel("Employment rate")
    axis.grid(True)
    figure.tight_layout()
    figure.savefig(outputDirectory / "employment_rate_trend.png", dpi=150)
    plt.close(figure)

    if not recent.empty:
        figure, axis = plt.subplots(figsize=(9, 5))
        months = recent["_month"].astype(str)
        axis.bar(months, recent[rateColumn])
        axis.set_title("Employment Rates in 2026")
        axis.set_xlabel("Month")
        axis.set_ylabel("Employment rate")
        minimumRate = recent[rateColumn].min()
        maximumRate = recent[rateColumn].max()
        axis.set_ylim(minimumRate - 0.1, maximumRate + 0.1)
        for index, value in enumerate(recent[rateColumn]):
            axis.text(index, value + 0.02, f"{value:.1f}", ha="center")
        figure.tight_layout()
        figure.savefig(outputDirectory / "employment_rate_2026.png", dpi=150)
        plt.close(figure)

    print(f"Charts saved to {outputDirectory}")


def populationData() -> None:
    data, yearColumn, numericColumns = prepareData(populationFile)
    if len(numericColumns) < 3:
        raise ValueError("At least three population-area columns are required.")

    selectedColumns = getRegionalColumns(data, numericColumns)
    if len(selectedColumns) < 3:
        selectedColumns = numericColumns[:3]
    for column in selectedColumns:
        data[column] = pd.to_numeric(data[column], errors="coerce")
    shortNames = {
        column: str(column).split(" population")[0].replace(" mid-year estimate", "")
        for column in selectedColumns
    }

    outputDirectory = Path("week6_lab1_plots")
    outputDirectory.mkdir(parents=True, exist_ok=True)

    pieYear = int(input("Enter a year for the pie chart (1971-2025): "))
    pieData = data[data[yearColumn] == pieYear].set_index(yearColumn)[selectedColumns]
    if pieData.empty:
        raise ValueError(f"No population data was found for {pieYear}.")

    figure, axis = plt.subplots(figsize=(7, 7))
    axis.pie(
        pieData.iloc[0],
        labels=[shortNames[column] for column in selectedColumns],
        autopct="%1.1f%%",
    )
    axis.set_title(f"Population Distribution, {pieYear}")
    figure.tight_layout()
    figure.savefig(outputDirectory / "population_pie.png", dpi=150)
    plt.close(figure)

    figure, axis = plt.subplots(figsize=(9, 5))
    data[selectedColumns].rename(columns=shortNames).boxplot(ax=axis)
    axis.set_title("Population Distributions")
    axis.set_ylabel("Population (log scale)")
    axis.set_yscale("log")
    axis.tick_params(axis="x", rotation=20)
    figure.tight_layout()
    figure.savefig(outputDirectory / "population_boxplot.png", dpi=150)
    plt.close(figure)

    scatterYears = [1990, 1995, 2000, 2005, 2010, 2015, 2020, 2025]
    scatterData = data[data[yearColumn].isin(scatterYears)]
    figure, axis = plt.subplots(figsize=(9, 5))
    scatterColumn = selectedColumns[0]
    axis.scatter(scatterData[yearColumn], scatterData[scatterColumn])
    axis.set_title(f"{shortNames[scatterColumn]} Population over Time")
    axis.set_xlabel("Year")
    axis.set_ylabel("Population")
    figure.tight_layout()
    figure.savefig(outputDirectory / "population_scatter.png", dpi=150)
    plt.close(figure)

    figure, axes = plt.subplots(2, 2, figsize=(11, 8))
    for axis, column in zip(axes.flat, selectedColumns):
        axis.hist(data[column].dropna(), bins=8, edgecolor="black")
        axis.set_title(shortNames[column])
        axis.set_xlabel("Population")
        axis.set_ylabel("Frequency")
        axis.ticklabel_format(axis="x", style="sci", scilimits=(6, 6))
    figure.suptitle("Population Distributions by Area")
    figure.tight_layout()
    figure.tight_layout()
    figure.savefig(outputDirectory / "population_histogram.png", dpi=150)
    plt.close(figure)

    print(f"Charts saved to {outputDirectory}")
    print("A histogram is suitable because it shows the frequency distribution of population values.")


def main() -> None:
    while True:
        print("\nCOM4043 Week 6 Lab 1")
        print("1. Lecture review answers")
        print("2. Tips dataset statistics")
        print("3. Employment rates")
        print("4. UK population data")
        print("0. Exit")
        choice = input("Choose an exercise: ")

        try:
            if choice == "1":
                lectureReview()
            elif choice == "2":
                analyseTips()
            elif choice == "3":
                employmentRates()
            elif choice == "4":
                populationData()
            elif choice == "0":
                print("Goodbye")
                break
            else:
                print("Invalid choice. Select a number from 0 to 4.")
        except (FileNotFoundError, ValueError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
