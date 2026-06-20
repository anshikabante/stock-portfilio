# -*- coding: utf-8 -*-
"""
Created on Sat Jun 20 16:55:45 2026

@author: Asus
"""

stock_prices = {
    "AAPL":180,
    "TSLA":250,
    "GOOGLE":150,
    "AMZN":200
}

total = 0

print("===== Stock Portfolio Tracker =====")

while True:

    stock = input("Enter Stock Name: ").upper()

    if stock not in stock_prices:
        print("Stock not available")
        continue

    quantity = int(input("Enter Quantity: "))

    investment = stock_prices[stock] * quantity

    total += investment

    choice = input("Add another stock? yes/no: ").lower()

    if choice != "yes":
        break

print("\nTotal Investment Value =", total)