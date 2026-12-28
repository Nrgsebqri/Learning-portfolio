"""Online lesson plan template with timing."""
lesson=[("Warm-up",5,"quick question in chat"),("Teach",15,"one concept, two examples"),
        ("Practice",15,"students solve in pairs"),("Check",5,"poll + feedback"),("Wrap-up",5,"summary and homework")]
total=0
for part,minutes,activity in lesson: total+=minutes; print(f"{part:9s} {minutes:2d} min  {activity}")
print("total",total,"minutes")
