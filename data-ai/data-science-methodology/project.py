"""CRISP-DM project plan generator."""
stages=["Business understanding","Data understanding","Data preparation",
        "Modeling","Evaluation","Deployment"]
for i,s in enumerate(stages,1): print(f"{i}. {s}: define deliverable, owner, deadline")
print("Loop back whenever evaluation fails the business goal.")
