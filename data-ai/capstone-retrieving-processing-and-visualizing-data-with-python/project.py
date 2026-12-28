"""Retrieve-process-visualize pipeline on embedded JSON records."""
import json, collections
raw = '[{"city":"Tehran","temp":31},{"city":"Shiraz","temp":35},{"city":"Tehran","temp":29},{"city":"Shiraz","temp":33}]'
rows=json.loads(raw); by=collections.defaultdict(list)
for r in rows: by[r["city"]].append(r["temp"])
for city, temps in by.items():
    bar="#"*int(sum(temps)/len(temps)); print(f"{city:8s} avg {sum(temps)/len(temps):.1f} {bar}")
