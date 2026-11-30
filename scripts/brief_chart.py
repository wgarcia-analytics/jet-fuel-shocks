import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

JET = "#2a78d6"
DIESEL = "#eb6834"
INK = "#191919"
MUTED = "#666666"
LIGHT = "#c2c2c2"

prices = pd.read_csv("data/clean/jet_vs_diesel.csv", parse_dates=["date"])
recent = prices[prices["date"] >= "2026-01-01"]
dates = recent["date"]
gap = recent["gap"]

fig, (top, bottom) = plt.subplots(2, 1, figsize=(10, 6.5), sharex=True,
                                  height_ratios=[3, 2], layout="constrained")

top.plot(dates, recent["jet"], color=JET, linewidth=1.8, label="Jet fuel")
top.plot(dates, recent["diesel"], color=DIESEL, linewidth=1.8, label="Diesel")
top.set_ylabel("Dollars per gallon", color=MUTED)
top.set_ylim(1.5, 5.8)
top.legend(loc="upper left", frameon=False)

peak = recent.loc[recent["diesel"].idxmax()]
top.plot(peak["date"], peak["diesel"], "o", color=DIESEL, markersize=6,
         markeredgecolor="white", markeredgewidth=1.5)
top.annotate(f"Diesel peaks at ${peak['diesel']:.2f}, {peak['date']:%b %d}",
             (peak["date"], peak["diesel"]), xytext=(-10, 6),
             textcoords="offset points", ha="right", color=INK, fontsize=9)

bottom.fill_between(dates, gap, 0, where=gap >= 0, color=JET, alpha=0.15, interpolate=True)
bottom.fill_between(dates, gap, 0, where=gap < 0, color=DIESEL, alpha=0.15, interpolate=True)
bottom.plot(dates, gap, color=INK, linewidth=1)
bottom.axhline(0, color=LIGHT, linewidth=1)
bottom.set_ylabel("Jet minus diesel (cents)", color=MUTED)
bottom.set_ylim(-80, 45)

high = recent.loc[gap.idxmax()]
low = recent.loc[gap.idxmin()]
for row, rise in [(high, 6), (low, -12)]:
    bottom.plot(row["date"], row["gap"], "o", color=INK, markersize=5,
                markeredgecolor="white", markeredgewidth=1.5)
    bottom.annotate(f"{row['gap']:+.1f}¢ on {row['date']:%b %d}",
                    (row["date"], row["gap"]), xytext=(8, rise),
                    textcoords="offset points", color=INK, fontsize=9)

bottom.text(pd.Timestamp("2026-04-12"), 32, "Jet over diesel", color=MUTED, fontsize=9)
bottom.text(pd.Timestamp("2026-06-22"), -18, "Diesel over jet", color=MUTED, fontsize=9)

stop = pd.Timestamp("2026-11-13")
bottom.axvline(stop, color=MUTED, linewidth=1)
bottom.text(stop, 32, "Ground stop ", ha="right", color=MUTED, fontsize=9)

for ax in (top, bottom):
    ax.grid(axis="y", color="#e7e7e7", linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(LIGHT)
    ax.spines["bottom"].set_color(LIGHT)
    ax.tick_params(colors=MUTED, labelsize=9)

bottom.xaxis.set_major_locator(mdates.MonthLocator())
bottom.xaxis.set_major_formatter(mdates.DateFormatter("%b"))

fig.suptitle("Diesel pulled 91 cents away from jet fuel between May and September",
             x=0.01, ha="left", fontsize=14, fontweight="bold", color=INK)
fig.supxlabel("U.S. Gulf Coast spot prices through November 24, 2026. "
              "Source: U.S. Energy Information Administration, via FRED.",
              x=0.01, ha="left", fontsize=8, color=MUTED)

fig.savefig("charts/brief_2026.png", dpi=200)
print("Saved brief chart")