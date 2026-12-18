 Stock Portfolio Tracker

 Project Goal

Build a simple Python stock portfolio tracker that calculates the total investment value using manually defined stock prices.

Simplified Scope

- User enters stock names.
- User enters the quantity of each stock.
- Stock prices are stored in a hardcoded Python dictionary.
- The program calculates investment for each stock.
- The program displays the total investment value.
- The result can optionally be saved in a `.txt` file.
 Key Concepts Used

1. **Dictionary** - Stores stock names and their prices.
2. **Input/Output** - Takes stock names and quantities from the user and displays results.
3. **Basic Arithmetic** - Calculates:

   `Investment = Stock Price × Quantity`

4. **File Handling** - Optionally saves the portfolio summary to `portfolio.txt`.
5. **Loops** - Allows the user to enter multiple stocks.
6. **Conditional Statements** - Checks whether a stock is available and whether the quantity is valid.
7. **Exception Handling** - Handles invalid numeric input.

 Files

```text
Stock_Portfolio_Tracker/
│
├── stock_portfolio_tracker.py
├── README.md
└── portfolio.txt        # created after choosing to save
```

How to Run

 Step 1: Install Python

Make sure Python is installed on your computer.

Check it using:

```bash
python --version
```

Step 2: Open the Project

Open the project folder in VS Code.
 Step 3: Run the Program

Open the terminal in VS Code and run:

```bash
python stock_portfolio_tracker.py
```

 Example

Suppose the user enters:

```text
How many different stocks do you want to add? 2

Enter stock name #1: AAPL
Enter quantity of AAPL: 5

Enter stock name #2: TSLA
Enter quantity of TSLA: 2
```

The calculation is:

```text
AAPL = 180 × 5 = $900
TSLA = 250 × 2 = $500

Total Investment = $1400
```

 Hardcoded Stock Prices

The program currently uses:

```python
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 175,
    "MSFT": 420,
    "AMZN": 190
}
```

These are manually defined example prices, not live market prices.

 Output File

If the user chooses `y` when asked whether to save the result, the program creates:

```text
portfolio.txt
```

The file contains the portfolio summary and total investment value.

 Important Note

This is an educational project. The stock prices are hardcoded example values and are not real-time stock market prices.
