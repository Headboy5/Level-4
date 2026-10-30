from math import ceil, pi
from pathlib import Path


def functionDomainsAndRanges() -> None:
    print("g(t) = 3t^2 + 2t + 1")
    print("Domain: [-2, 2]")
    print("Range: [2/3, 17]")
    print()
    print("h(x) = -2x + 2")
    print("Domain: [-5, 10]")
    print("Range: [-18, 12]")


def plotFunctions(outputDirectory: str = "week4_lab2_plots") -> None:
    import matplotlib.pyplot as plt
    import numpy as np

    outputPath = Path(outputDirectory)
    outputPath.mkdir(parents=True, exist_ok=True)
    functions = [
        (
            np.linspace(-10, 10, 400),
            lambda x: 3 * x**3 + 2 * x + 1,
            "f(x) = 3x^3 + 2x + 1",
            "cubic_function.png",
        ),
        (
            np.linspace(-5, 5, 400),
            lambda x: x**4 - 4 * x**2,
            "f(x) = x^4 - 4x^2",
            "quartic_function.png",
        ),
        (
            np.linspace(-pi, pi, 400),
            lambda x: 2 * np.sin(3 * x),
            "f(x) = 2sin(3x)",
            "sine_function.png",
        ),
        (
            np.linspace(-5, 5, 400),
            lambda x: np.exp(-(x**2) / 2),
            "f(x) = e^(-x^2/2)",
            "gaussian_function.png",
        ),
        (
            np.linspace(0, 20, 400),
            lambda x: np.exp(-0.2 * x) * np.sin(3 * x),
            "f(x) = e^(-0.2x)sin(3x)",
            "damped_sine_function.png",
        ),
        (
            np.linspace(-4 * pi, 4 * pi, 800),
            lambda x: x * np.sin(x),
            "f(x) = xsin(x)",
            "x_sine_function.png",
        ),
    ]

    for xValues, function, label, filename in functions:
        figure, axis = plt.subplots(figsize=(8, 6))
        axis.plot(xValues, function(xValues), label=label)
        axis.axhline(0, color="black", linewidth=0.8)
        axis.axvline(0, color="black", linewidth=0.8)
        axis.set_title(label)
        axis.set_xlabel("x")
        axis.set_ylabel("f(x)")
        axis.grid(True)
        axis.legend()
        figure.tight_layout()
        figure.savefig(outputPath / filename, dpi=150)
        plt.close(figure)

    print(f"Saved {len(functions)} graphs to {outputPath}")


def cafeProfit(price: float) -> float:
    cupsSold = 160 - 20 * price
    return (price - 1) * cupsSold - 80


def plotCafeProfit() -> None:
    import matplotlib.pyplot as plt
    import numpy as np

    prices = np.linspace(0, 8, 400)
    profits = cafeProfit(prices)
    optimalPrice = 4.5
    maximumProfit = cafeProfit(optimalPrice)

    figure, axis = plt.subplots(figsize=(8, 6))
    axis.plot(prices, profits, label="P(p) = -20p² + 180p - 240")
    axis.scatter([optimalPrice], [maximumProfit], color="red", zorder=2)
    axis.annotate(
        f"Maximum: £{maximumProfit:.2f} at £{optimalPrice:.2f}",
        (optimalPrice, maximumProfit),
        xytext=(10, 10),
        textcoords="offset points",
    )
    axis.set_title("Café Daily Profit")
    axis.set_xlabel("Price per cup (£)")
    axis.set_ylabel("Profit (£)")
    axis.grid(True)
    axis.legend()
    figure.tight_layout()
    figure.savefig("cafe_profit.png", dpi=150)
    plt.close(figure)

    print("Demand model: q(p) = 160 - 20p")
    print("Profit model: P(p) = -20p^2 + 180p - 240")
    print(f"Maximum profit: £{maximumProfit:.2f} at £{optimalPrice:.2f} per cup")
    print("Cups sold at the optimum:", int(160 - 20 * optimalPrice))


def fuelConsumption(speed: float) -> float:
    return 12 + 0.0015 * (speed - 60) ** 2


def analyseFuelConsumption() -> None:
    speeds = [50, 55, 60, 65, 70]
    print("Speed (mph) | Fuel consumption (L/100 miles)")
    print("---------------------------------------------")
    for speed in speeds:
        print(f"{speed:>11} | {fuelConsumption(speed):.4f}")

    optimalSpeed = 60
    litresForJourney = fuelConsumption(optimalSpeed) * 120 / 100
    print()
    print("Model: f(v) = 12 + 0.0015(v - 60)^2")
    print("Domain: 40 <= v <= 70")
    print("The squared term is minimised when v = 60, so the minimum is 12 L/100 miles.")
    print(f"Fuel for the 120-mile journey at 60 mph: {litresForJourney:.1f} litres")


def modelLunchCosts(days: int) -> tuple[float, float]:
    if days < 0:
        raise ValueError("days cannot be negative")
    groceryShops = ceil(days / 10)
    homeCost = 25 * groceryShops
    purchasedCost = 4 * days
    return homeCost, purchasedCost


def analyseLunchModel() -> None:
    print("Decision variable: d = number of lunches needed per week, d >= 0")
    print("Assumption: £25 of groceries provides up to 10 homemade lunches")
    print("Home-prepared model for the first shop: H(d) = 25")
    print("Purchased model: B(d) = 4d")
    print("Break-even: £25 / £4 = 6.25 lunches")
    print("Homemade lunches become cheaper from the 7th lunch.")
    for days in range(1, 11):
        homeCost, purchasedCost = modelLunchCosts(days)
        print(f"{days} day(s): home £{homeCost:.2f}, purchased £{purchasedCost:.2f}")


def main() -> None:
    while True:
        print("\nCOM4043 Week 4 Lab 2")
        print("1. Domains and ranges")
        print("2. Plot the six functions")
        print("3. Café profit model")
        print("4. Fuel-consumption model")
        print("5. Homemade versus purchased lunch")
        print("0. Exit")
        choice = input("Choose an exercise: ")

        match choice:
            case "1":
                functionDomainsAndRanges()
            case "2":
                plotFunctions()
            case "3":
                plotCafeProfit()
            case "4":
                analyseFuelConsumption()
            case "5":
                analyseLunchModel()
            case "0":
                print("Goodbye")
                break
            case _:
                print("Invalid choice. Select a number from 0 to 5.")


if __name__ == "__main__":
    main()
