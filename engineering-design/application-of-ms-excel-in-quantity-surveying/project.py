"""Quantity surveying: wall area, bricks, mortar estimate."""
length,height,thickness=12.0,3.0,0.2; openings=4.5
net_area=length*height-openings; volume=net_area*thickness
bricks=int(volume/0.002)  # approx bricks per m3 with mortar joints
print(f"net wall area {net_area:.1f} m2  volume {volume:.2f} m3  approx bricks {bricks}")
