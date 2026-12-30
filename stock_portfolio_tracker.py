import csv
from datetime import datetime

# Hardcoded dictionary of stock prices (in USD)
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 410,
    "AMZN": 175,
    "META": 480,
    "NVDA": 850,
    "NFLX": 600,
}


def display_available_stocks():
    """Prints the list of available stocks and their prices."""
    print("\n--- Available Stocks & Prices ---")
    print(f"{'Ticker':<10} {'Price ($)':>10}")
    print("-" * 22)
    for ticker, price in STOCK_PRICES.items():
        print(f"{ticker:<10} ${price:>9.2f}")
    print("-" * 22)


def get_portfolio_input():
    """Collects stock names and quantities from the user."""
    portfolio = {}
    print("\nEnter your stocks (type 'done' when finished):")

    while True:
        stock = input("\nEnter stock symbol (e.g., AAPL): ").strip().upper()

        if stock == "DONE":
            break

        if stock not in STOCK_PRICES:
            print(f"❌ '{stock}' is not in our list. Please choose from the available stocks.")
            continue

        try:
            quantity = int(input(f"Enter quantity of {stock}: ").strip())
            if quantity <= 0:
                print("❌ Quantity must be a positive whole number.")
                continue
        except ValueError:
            print("❌ Invalid input. Please enter a whole number for quantity.")
            continue

        # Add to existing quantity if the stock was already entered
        portfolio[stock] = portfolio.get(stock, 0) + quantity
        print(f"✅ Added {quantity} share(s) of {stock} (Current total: {portfolio[stock]}).")

    return portfolio


def calculate_and_display_summary(portfolio):
    """Calculates individual and total investment values and prints a summary."""
    print("\n" + "=" * 48)
    print(f"{'STOCK PORTFOLIO SUMMARY':^48}")
    print("=" * 48)
    print(f"{'Stock':<10} {'Quantity':<10} {'Price ($)':<12} {'Value ($)':>12}")
    print("-" * 48)

    total_investment = 0
    rows = []

    for stock, quantity in portfolio.items():
        price = STOCK_PRICES[stock]
        value = price * quantity
        total_investment += value
        rows.append((stock, quantity, price, value))
        print(f"{stock:<10} {quantity:<10} ${price:<11.2f} ${value:>11.2f}")

    print("-" * 48)
    print(f"{'TOTAL INVESTMENT VALUE:':<34} ${total_investment:>11.2f}")
    print("=" * 48)

    return rows, total_investment


def save_to_txt(rows, total_investment, filename="portfolio_summary.txt"):
    """Saves the portfolio summary to a .txt file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(filename, mode="w", encoding="utf-8") as file:
        file.write(f"Stock Portfolio Summary (Generated on {timestamp})\n")
        file.write("=" * 48 + "\n")
        file.write(f"{'Stock':<10} {'Quantity':<10} {'Price ($)':<12} {'Value ($)':>12}\n")
        file.write("-" * 48 + "\n")
        for stock, quantity, price, value in rows:
            file.write(f"{stock:<10} {quantity:<10} ${price:<11.2f} ${value:>11.2f}\n")
        file.write("-" * 48 + "\n")
        file.write(f"{'TOTAL INVESTMENT VALUE:':<34} ${total_investment:>11.2f}\n")
        file.write("=" * 48 + "\n")
    print(f"💾 Portfolio successfully saved to '{filename}'.")


def save_to_csv(rows, total_investment, filename="portfolio_summary.csv"):
    """Saves the portfolio summary to a .csv file."""
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Stock", "Quantity", "Price ($)", "Value ($)"])
        for stock, quantity, price, value in rows:
            writer.writerow([stock, quantity, f"{price:.2f}", f"{value:.2f}"])
        writer.writerow([])
        writer.writerow(["TOTAL INVESTMENT VALUE", "", "", f"{total_investment:.2f}"])
    print(f"💾 Portfolio successfully saved to '{filename}'.")


def main():
    print("Welcome to the Stock Portfolio Tracker!")
    display_available_stocks()

    portfolio = get_portfolio_input()
    if not portfolio:
        print("\nNo stocks were added. Exiting program.")
        return

    rows, total_investment = calculate_and_display_summary(portfolio)

    # Optional file saving
    while True:
        save_choice = input("\nWould you like to save this summary? (yes/no): ").strip().lower()
        if save_choice in ("yes", "y"):
            file_format = input("Choose format — type 'txt' or 'csv': ").strip().lower()
            if file_format == "txt":
                save_to_txt(rows, total_investment)
                break
            elif file_format == "csv":
                save_to_csv(rows, total_investment)
                break
            else:
                print("❌ Invalid format. Please type 'txt' or 'csv'.")
        elif save_choice in ("no", "n"):
            print("Okay, summary not saved. Goodbye!")
            break
        else:
            print("❌ Please answer 'yes' or 'no'.")


if __name__ == "__main__":
    main()
