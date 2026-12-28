"""Chart gallery with honest scales; saves chart.svg."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
years = np.arange(2019,2027); values = [12,15,14,19,24,23,29,34]
fig, ax = plt.subplots(figsize=(8,4))
ax.bar(years, values, color="#4c78a8"); ax.set_ylim(0, max(values)*1.15)
ax.set_title("Example metric by year (axis starts at zero)"); ax.set_ylabel("units")
fig.tight_layout(); fig.savefig("chart.svg"); print("saved chart.svg")
