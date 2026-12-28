"""Spreadsheet logic in Python: filters, pivot-style totals, formulas."""
rows=[("Tehran","A",120),("Shiraz","B",80),("Tehran","B",95),("Tehran","A",60),("Shiraz","A",140)]
from collections import defaultdict
pivot=defaultdict(int)
for city,product,amount in rows: pivot[(city,product)]+=amount
for k in sorted(pivot): print(k,pivot[k])
print("grand total",sum(a for *_,a in rows),"average",sum(a for *_,a in rows)/len(rows))
