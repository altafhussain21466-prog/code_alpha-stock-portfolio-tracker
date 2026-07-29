"""
Stock Portfolio Tracker
Lets the user enter stock names and quantities, calculates total
investment value using hardcoded stock prices, and saves the result
to a .txt file.

Key concepts used: dictionary, input/output, basic arithmetic, file handling.
"""

# Hardcoded dictionary of stock prices (price per share)
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 410,
    "AMZN": 185,
    "META": 470,
}


def show_available_stocks():
    """Print the list of stocks the user can choose from."""
    print("\nAvailable stocks and prices per share:")
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol}: ${price}")


def get_portfolio_from_user():
    """
    Ask the user to enter stock symbols and quantities one at a time.
    Returns a dictionary like {"AAPL": 10, "TSLA": 5}.
    """
    portfolio = {}

    print("\nEnter your stock holdings (type 'done' when finished).")

    while True:
        symbol = input("\nStock symbol (or 'done' to finish): ").upper().strip()

        if symbol == "DONE":
            break

        if symbol not in STOCK_PRICES:
            print(f"'{symbol}' not found in price list. Please choose from the available stocks.")
            continue

        quantity_input = input(f"Quantity of {symbol}: ").strip()

        if not quantity_input.isdigit():
            print("Please enter a valid whole number for quantity.")
            continue

        quantity = int(quantity_input)

        # If the stock is entered again, add to the existing quantity
        if symbol in portfolio:
            portfolio[symbol] += quantity
        else:
            portfolio[symbol] = quantity

        print(f"Added: {quantity} share(s) of {symbol}")

    return portfolio


def calculate_investment(portfolio):
    """
    Calculate the value of each holding and the total investment.
    Returns (details_list, total_value).
    details_list is a list of tuples: (symbol, quantity, price, value)
    """
    details = []
    total_value = 0

    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = price * quantity
        details.append((symbol, quantity, price, value))
        total_value += value

    return details, total_value


def display_summary(details, total_value):
    """Print a formatted summary of the portfolio."""
    print("\n" + "=" * 45)
    print("PORTFOLIO SUMMARY")
    print("=" * 45)
    print(f"{'Stock':<8}{'Qty':<6}{'Price':<10}{'Value':<10}")
    print("-" * 45)

    for symbol, quantity, price, value in details:
        print(f"{symbol:<8}{quantity:<6}${price:<9}${value:<9}")

    print("-" * 45)
    print(f"Total Investment Value: ${total_value}")
    print("=" * 45)


def save_to_file(details, total_value, filename="portfolio_summary.txt"):
    """Save the portfolio summary to a text file."""
    with open(filename, "w") as file:
        file.write("PORTFOLIO SUMMARY\n")
        file.write("=" * 45 + "\n")
        file.write(f"{'Stock':<8}{'Qty':<6}{'Price':<10}{'Value':<10}\n")
        file.write("-" * 45 + "\n")

        for symbol, quantity, price, value in details:
            file.write(f"{symbol:<8}{quantity:<6}${price:<9}${value:<9}\n")

        file.write("-" * 45 + "\n")
        file.write(f"Total Investment Value: ${total_value}\n")

    print(f"\nSummary saved to: {filename}")


def main():
    print("=" * 45)
    print("Stock Portfolio Tracker")
    print("=" * 45)

    show_available_stocks()

    portfolio = get_portfolio_from_user()

    if not portfolio:
        print("\nNo stocks entered. Exiting.")
        return

    details, total_value = calculate_investment(portfolio)
    display_summary(details, total_value)

    save_choice = input("\nSave this summary to a file? (y/n): ").lower().strip()
    if save_choice == "y":
        save_to_file(details, total_value)


if __name__ == "__main__":
    main()
