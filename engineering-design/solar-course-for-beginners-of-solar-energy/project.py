"""Solar panel sizing calculator (educational estimate)."""
def size_system(daily_kwh, sun_hours=5.0, panel_w=400, losses=0.8):
    needed_kw = daily_kwh/(sun_hours*losses)
    panels = -(-needed_kw*1000//panel_w)
    return needed_kw, int(panels)
for use in [5,10,20]:
    kw,n = size_system(use); print(f"{use} kWh/day -> {kw:.2f} kW, about {n} x 400W panels")
