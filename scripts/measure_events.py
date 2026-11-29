import pandas as pd

def measure(prices, name, day):
    day = pd.Timestamp(day)
    history = prices[prices["date"] < day].tail(250)
    after = prices[prices["date"] >= day]
    before = history["gap"].iloc[-1]
    print(name, "day 1 is", after["date"].iloc[0].date())

    rows = []
    for n in [1, 5, 20]:
        if len(after) < n:
            print("  not enough days yet for", n, "day window")
            continue
        move = after["gap"].iloc[n - 1] - before
        normal = history["gap"].diff(n).std()
        rows.append([name, n, round(move, 1), round(normal, 1), round(move / normal, 1)])
    return rows

vs_diesel = pd.read_csv("data/clean/jet_vs_diesel.csv", parse_dates=["date"])
vs_heating = pd.read_csv("data/clean/jet_vs_heating_oil.csv", parse_dates=["date"])

rows = []
rows += measure(vs_heating, "9/11", "2001-09-11")
rows += measure(vs_heating, "COVID (heating oil)", "2020-03-11")
rows += measure(vs_diesel, "COVID", "2020-03-11")
rows += measure(vs_diesel, "FAA outage", "2023-01-11")
rows += measure(vs_diesel, "CrowdStrike", "2024-07-19")
rows += measure(vs_diesel, "Ground stop", "2026-11-16")

table = pd.DataFrame(rows, columns=["event", "days_after", "move", "normal_move", "times_normal"])
print(table)
table.to_csv("data/clean/event_moves.csv", index=False)