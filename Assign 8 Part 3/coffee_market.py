# Page's Coffee Co.
# Assignment 8 Part 3 - Coffee Market Analyzer

import requests
import pandas as pd
from io import StringIO
from pathlib import Path

# Data source: https://datahub.io/core/us-coffee-prices

url = "https://datahub.io/core/us-coffee-prices/_r/-/data/coffee-prices.csv"

try:
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    df = pd.read_csv(StringIO(response.text))

    # Convert the date column
    df["date"] = pd.to_datetime(df["date"])

    # Select coffee data from 2020 through 2024
    df = df[
        (df["date"] >= "2020-01-01") &
        (df["date"] < "2025-01-01")
    ]

    # Select the columns for our analysis
    df = df[[
        "date",
        "coffee_usd_per_lb",
        "coffee_usd_per_lb_real_oct2026",
        "cpi_u_coffee"
    ]].copy()

    # Rename the columns
    df.columns = [
        "Date",
        "Price per Pound ($)",
        "Inflation-Adjusted Price ($)",
        "Coffee Price Index"
    ]

    # Sort the data by date
    df = df.sort_values("Date").reset_index(drop=True)

    # Validate the collected data
    expected_dates = pd.date_range(
        "2020-01-01", "2024-12-01", freq="MS"
    )

    if df["Date"].tolist() != expected_dates.tolist():
        raise ValueError("Some monthly records are missing or duplicated.")

    if df.isnull().any().any():
        raise ValueError("The dataset contains missing values.")

    # Calculate coffee price metrics
    prices = df["Price per Pound ($)"]

    average_price = prices.mean()
    highest_price = prices.max()
    lowest_price = prices.min()

    highest_date = df.loc[prices.idxmax(), "Date"]
    lowest_date = df.loc[prices.idxmin(), "Date"]

    starting_price = prices.iloc[0]
    ending_price = prices.iloc[-1]

    percentage_change = (
        (ending_price - starting_price) / starting_price
    ) * 100

    # Create a formatted copy for the terminal
    display_df = df.copy()

    display_df["Date"] = display_df["Date"].dt.strftime("%b %Y")

    display_df.columns = [
        "Month",
        "Price/lb",
        "Adj. Price",
        "CPI"
    ]

    display_df["Price/lb"] = display_df["Price/lb"].map(
        lambda price: f"${price:.3f}"
    )

    display_df["Adj. Price"] = display_df["Adj. Price"].map(
        lambda price: f"${price:.3f}"
    )

    # Display the collected data
    print("========================================")
    print("          Page's Coffee Co.")
    print("         Coffee Market Analyzer")
    print("========================================")
    print("Coffee Price Data: 2020-2024")
    print()
    print("Data retrieved successfully!")
    print(f"Total records collected: {len(df)}")
    print(f"Total data fields: {len(df.columns)}")
    print()
    print(display_df.to_string(index=False))
    print()
    print("Adjusted prices are in October 2026 dollars.")
    print("CPI = Coffee Consumer Price Index")

    # Display the coffee market analysis
    print()
    print("========================================")
    print("          Coffee Market Analysis")
    print("========================================")
    print(f"Average Price: ${average_price:.2f}/lb")
    print(f"Highest Price: ${highest_price:.2f}/lb")
    print(f"Recorded in: {highest_date:%B %Y}")
    print(f"Lowest Price: ${lowest_price:.2f}/lb")
    print(f"Recorded in: {lowest_date:%B %Y}")
    print()
    print(f"Starting Price: ${starting_price:.2f}/lb")
    print(f"Ending Price: ${ending_price:.2f}/lb")
    print(f"Overall Price Change: {percentage_change:+.2f}%")

    # Export the collected data to a CSV file
    output_file = Path(__file__).resolve().parent / "coffee_market_data.csv"

    df.to_csv(output_file, index=False, date_format="%Y-%m-%d")

    print()
    print("========================================")
    print("              Data Export")
    print("========================================")
    print("Data exported successfully!")
    print(f"File: {output_file.name}")
    print(f"Records exported: {len(df)}")
    print("========================================")
    print("Have a brew-tiful day!")

except (requests.RequestException, ValueError, KeyError, OSError) as error:
    print(f"Unable to retrieve, process, or export coffee data: {error}")