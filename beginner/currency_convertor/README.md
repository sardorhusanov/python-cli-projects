# Currency Converter 💱

## Description

A simple Python command-line program that converts an amount of money between different currencies using predefined exchange rates.

This project includes **two versions of the solution**:

* **simple_solution.py** – a straightforward implementation focused on basic logic.
* **clean_solution.py** – a more structured and reusable version with improved organization.

## How It Works

1. The user enters the **amount of money** to convert.
2. The user selects the **source currency** (`USD`, `EUR`, or `CAD`).
3. The user selects the **target currency**.
4. The program uses predefined exchange rates stored in a dictionary.
5. The converted amount is calculated and displayed.

## Example

```id="x7j1vp"
Enter the amount: 100
Enter the source currency (USD/EUR/CAD): usd
Enter the target currency (USD/EUR/CAD): eur

100 usd will 90.00 eur
```

## Project Structure

```id="p9r0fz"
currency_converter/
│
├── simple_solution.py
├── clean_solution.py
└── README.md
```

## Requirements

* Python 3x
* No external libraries required

## What You Practice

* Working with **dictionaries** for data storage
* Handling **user input and validation**
* Using **loops** for repeated input checks
* Performing **basic calculations**
* Writing a simple **CLI-based utility**
