"""Data life cycle: capture, clean, store, analyze, share."""
raw=[" Ava,TEHRAN,120 ","ben,Shiraz,","CID,Tehran,95"]
clean=[]
for line in raw:
    name,city,amount=[x.strip() for x in line.split(",")]
    clean.append({"name":name.title(),"city":city.title(),"amount":float(amount) if amount else 0})
print(clean); print("total",sum(r["amount"] for r in clean))
