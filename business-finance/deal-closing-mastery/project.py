"""Deal-closing pipeline tracker: stages, probabilities, weighted forecast."""
deals = [("Ava Co", 4000, "discovery"), ("Ben Ltd", 9000, "proposal"),
         ("Cid Group", 2500, "negotiation"), ("Dana Inc", 12000, "closed")]
prob = {"discovery":0.2, "proposal":0.5, "negotiation":0.8, "closed":1.0}
for name, value, stage in deals:
    print(f"{name:10s} {stage:12s} value {value:6d}  weighted {value*prob[stage]:8.0f}")
print("weighted pipeline:", sum(v*prob[st] for _,v,st in deals))
print("next actions: discovery=book demo, proposal=follow up in 2 days, negotiation=send contract")
