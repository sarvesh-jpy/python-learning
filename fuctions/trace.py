def add_vat(price, vat_rate):
    return price * (100 + vat_rate) / 100

orders = [100, 200, 300, 400, 500]

for price in orders:
    final_price = add_vat(price, 10)
    print(f"Final price including VAT: {final_price}")
