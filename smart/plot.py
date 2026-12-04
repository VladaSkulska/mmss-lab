import csv
import matplotlib.pyplot as plt

rows = list(csv.DictReader(open("results/load.csv", encoding="utf-8")))
rate = [float(r["rate"]) for r in rows]
mean = [float(r["lat_mean_ms"]) for r in rows]
p95 = [float(r["lat_p95_ms"]) for r in rows]
loss = [100 * float(r["loss"]) for r in rows]

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7, 5), sharex=True)
ax1.plot(rate, mean, "o-", label="???????")
ax1.plot(rate, p95, "s-", label="p95")
ax1.set_yscale("log")
ax1.set_ylabel("????????, ??")
ax1.legend()
ax1.grid(True, which="both", alpha=0.3)

ax2.plot(rate, loss, "o-", color="C3")
ax2.set_ylabel("??????, %")
ax2.set_xlabel("??????? ???????????, ???????????/?")
ax2.grid(True, alpha=0.3)

fig.tight_layout()
fig.savefig("results/latency.png", dpi=150)
print("????????? results/latency.png")
