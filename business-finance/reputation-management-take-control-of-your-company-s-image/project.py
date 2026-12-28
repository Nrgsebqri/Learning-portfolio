"""Reputation audit: average rating, review themes, response checklist."""
reviews = [(5,"fast support"),(4,"good quality"),(2,"slow delivery"),(5,"great support"),(3,"average price")]
avg = sum(r for r,_ in reviews)/len(reviews)
print(f"reviews {len(reviews)}  average {avg:.2f}  negative share {sum(r<=2 for r,_ in reviews)/len(reviews):.0%}")
for r, text in reviews:
    if r <= 3: print("respond to:", r, text, "-> apologize, fix, follow up publicly")
