


STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 175,
    "MSFT": 420,
    "AMZN": 190
}


def main():
    print("=" * 50)
    print("       STOCK PORTFOLIO TRACKER")
    print("=" * 50)
    print("\nAvailable stocks and prices:")

    for stock, price in STOCK_PRICES.items():
        print(f"{stock}: ${price}")

    portfolio = {}
    total_investment = 0

    try:
        number_of_stocks = int(input("\nHow many different stocks do you want to add? "))

        for i in range(number_of_stocks):
            stock_name = input(f"\nEnter stock name #{i + 1}: ").upper().strip()

            if stock_name not in STOCK_PRICES:
                print("Stock not available in the hardcoded price list.")
                print("Please choose from:", ", ".join(STOCK_PRICES.keys()))
                continue

            quantity = int(input(f"Enter quantity of {stock_name}: "))

            if quantity <= 0:
                print("Quantity must be greater than 0.")
                continue

            price = STOCK_PRICES[stock_name]
            investment = price * quantity

            portfolio[stock_name] = {
                "quantity": quantity,
                "price": price,
                "investment": investment
            }

            total_investment += investment

        print("\n" + "=" * 50)
        print("              PORTFOLIO SUMMARY")
        print("=" * 50)

        if not portfolio:
            print("No stocks were added.")
            return

        for stock, details in portfolio.items():
            print(
                f"{stock}: Quantity = {details['quantity']}, "
                f"Price = ${details['price']}, "
                f"Investment = ${details['investment']}"
            )

        print("-" * 50)
        print(f"TOTAL INVESTMENT VALUE: ${total_investment}")
        print("=" * 50)

        save = input("\nDo you want to save the result to a file? (y/n): ").lower()

        if save == "y":
            with open("portfolio.txt", "w") as file:
                file.write("STOCK PORTFOLIO TRACKER\n")
                file.write("=" * 50 + "\n")

                for stock, details in portfolio.items():
                    file.write(
                        f"{stock} | Quantity: {details['quantity']} | "
                        f"Price: ${details['price']} | "
                        f"Investment: ${details['investment']}\n"
                    )

                file.write("-" * 50 + "\n")
                file.write(f"Total Investment Value: ${total_investment}\n")

            print("Portfolio saved successfully in portfolio.txt")

    except ValueError:
        print("Invalid input. Please enter numbers for quantity.")


if __name__ == "__main__":
    main()
