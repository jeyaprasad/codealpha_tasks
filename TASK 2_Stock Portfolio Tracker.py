def track_portfolio():
    # Hardcoded dictionary of stock prices
    stock_prices = {
        "AAPL": 180, 
        "TSLA": 250, 
        "MSFT": 400, 
        "AMZN": 175, 
        "GOOGL": 150
    }
    
    portfolio = {}
    
    print("--- Stock Portfolio Tracker ---")
    print(f"Available stocks and prices: {stock_prices}\n")

    while True:
        ticker = input("Enter stock ticker symbol (or type 'done' to calculate): ").upper().strip()
        
        if ticker == 'DONE':
            break
            
        if ticker not in stock_prices:
            print("❌ Ticker not found in price database. Please try AAPL, TSLA, MSFT, AMZN, or GOOGL.")
            continue
            
        try:
            quantity = int(input(f"Enter number of shares for {ticker}: "))
            if quantity < 0:
                print("❌ Quantity cannot be negative.")
                continue
            
            # Save or update quantity in user portfolio
            portfolio[ticker] = portfolio.get(ticker, 0) + quantity
        except ValueError:
            print("❌ Invalid input. Please enter a whole number for quantity.")

    # Calculate values
    print("\n--- Portfolio Summary ---")
    total_portfolio_value = 0
    summary_lines = []

    for ticker, qty in portfolio.items():
        unit_price = stock_prices[ticker]
        total_value = qty * unit_price
        total_portfolio_value += total_value
        
        line = f"{ticker}: {qty} shares x ${unit_price} = ${total_value}"
        summary_lines.append(line)
        print(line)

    final_total_string = f"Total Portfolio Value: ${total_portfolio_value}"
    print("-" * len(final_total_string))
    print(final_total_string)

    # Optional: File Handling (Saving to .txt)
    save_choice = input("\nWould you like to save this report to a file? (yes/no): ").lower().strip()
    if save_choice in ['yes', 'y']:
        with open("portfolio_report.txt", "w") as file:
            file.write("--- STOCK PORTFOLIO REPORT ---\n")
            for line in summary_lines:
                file.write(line + "\n")
            file.write("-" * len(final_total_string) + "\n")
            file.write(final_total_string + "\n")
        print("💾 Report saved successfully to 'portfolio_report.txt'!")

if __name__ == "__main__":
    track_portfolio()