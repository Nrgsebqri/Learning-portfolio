"""Exercise physiology: heart-rate zones sketch."""
age=23; max_hr=220-age
for name,lo,hi in [("easy",0.5,0.6),("aerobic",0.6,0.7),("tempo",0.7,0.8),("hard",0.8,0.9)]:
    print(f"{name:8s} {int(max_hr*lo)}-{int(max_hr*hi)} bpm")
print("Adaptation needs progressive overload plus sleep and protein.")
