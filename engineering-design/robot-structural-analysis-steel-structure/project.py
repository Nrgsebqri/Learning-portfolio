"""Bill of quantities calculator."""
items = [("Concrete C25", 42.5, "m3", 180), ("Rebar", 3.8, "t", 950),
         ("Formwork", 310, "m2", 22), ("Masonry", 96, "m2", 35)]
total = 0
for name, qty, unit, rate in items:
    cost = qty*rate; total += cost; print(f"{name:15s} {qty:7.1f} {unit:3s} x {rate:5d} = {cost:10.2f}")
print(f"{'TOTAL':15s} {'':7s}     {'':5s}   {total:10.2f}")
