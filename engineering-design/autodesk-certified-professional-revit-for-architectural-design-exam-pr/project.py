"""BIM schedule sketch: rooms, areas, finishes from model data."""
rooms=[("Living",28.5,"parquet"),("Kitchen",12.0,"tile"),("Bedroom",16.4,"parquet"),("Bath",6.2,"tile")]
for name,area,finish in rooms: print(f"{name:8s} {area:5.1f} m2  {finish}")
print("total area",sum(a for _,a,_ in rooms),"m2; schedules update when the model changes")
