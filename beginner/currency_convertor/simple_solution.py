# Currency convertor arbitary currency rate
currency_converter = { "usd": {"eur": 0.9, "cad":1.25},
                       "eur": {"usd": 1.12, "cad": 1.50},
                       "cad": {"usd": 0.75, "eur": 0.55} 
                      }

while True:
    try:
        amount = float(input("Enter the amount: "))
        if amount <= 0:
            raise ValueError
        break
    except ValueError:
        print("Invalid value")

currencies = ["usd", "eur", "cad"]

while True:
    source = input("Enter the source currency (USD/EUR/CAD): ").lower()
    if source not in currencies:
        print("Invalid currency")
    else:
        break

while True:
    target = input("Enter the target currency (USD/EUR/CAD): ").lower()
    if target not in currencies:
        print("Invalid curreny")
    else:
        break   

if source == target:
    converted_sum = amount
else:
    converted_sum = amount * currency_converter[source][target]

print(f"{amount} {source} will {converted_sum:.2f} {target} ")    