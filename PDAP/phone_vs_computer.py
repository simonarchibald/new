"""Phone and computer share of music listening on Spotify, by year.

Usage: python3 phone_vs_computer.py PATH_TO_SPOTIFY_EXPORT_FOLDER

Reads the Streaming_History_Audio_*.json files from Spotify's extended
streaming history, writes phone-computer-hours.csv and phone-vs-computer.png
in the current folder. Needs the matplotlib library.
"""
import csv, glob, json, os, sys
from collections import defaultdict

folder = sys.argv[1] if len(sys.argv) > 1 else "."

# 1. Load the audio files only (the video files are left out).
#    The same play can appear in two files where the exports overlap,
#    so each play is kept once, using timestamp, track, episode and time played.
plays = {}
for path in sorted(glob.glob(os.path.join(folder, "*Audio*.json"))):
    with open(path, encoding="utf-8") as f:
        for r in json.load(f):
            key = (r["ts"], r["spotify_track_uri"], r["episode_name"], r["ms_played"])
            plays[key] = r

# 2. Keep music only: podcast episodes (and rows with no track name) have no
#    master_metadata_track_name.
# 3. Sort each play by its "platform" field. Huawei, iPhone, "ios" and Android
#    count as phone; everything else (Windows, OS X, "osx", web player) as computer.
# 4. Add up ms_played for each year, in hours.
hours = defaultdict(lambda: [0.0, 0.0])  # year -> [phone, computer]
for r in plays.values():
    if not r["master_metadata_track_name"]:
        continue
    p = r["platform"]
    phone = "HUAWEI" in p or "iPhone" in p or p == "ios" or "android" in p.lower()
    year = int(r["ts"][:4])
    hours[year][0 if phone else 1] += r["ms_played"] / 3_600_000

with open("phone-computer-hours.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["year", "phone_hours", "computer_hours"])
    for y in sorted(hours):
        w.writerow([y, round(hours[y][0], 1), round(hours[y][1], 1)])

# 5. Draw the chart from 2017 (2016 has only about 6 hours).
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

years = [y for y in sorted(hours) if y >= 2017]
last = years[-1]
labels = [f"{y}*" if y == last else str(y) for y in years]
phone = [hours[y][0] / sum(hours[y]) * 100 for y in years]
computer = [100 - p for p in phone]

fig, ax = plt.subplots(figsize=(8, 4), dpi=200)
bg = "#fcfcfb"
fig.patch.set_facecolor(bg); ax.set_facecolor(bg)
ax.bar(labels, phone, 0.62, color="#2a78d6", label="Phone", edgecolor=bg, linewidth=1)
ax.bar(labels, computer, 0.62, bottom=phone, color="#eb6834", label="Computer", edgecolor=bg, linewidth=1)
for i, y in enumerate(years):
    if y == 2018:
        ax.text(i, phone[i] / 2, f"{phone[i]:.0f}%", ha="center", va="center", color="white", fontsize=9, weight="bold")
    if y == 2025:
        ax.text(i, phone[i] + computer[i] / 2, f"{computer[i]:.0f}%", ha="center", va="center", color="white", fontsize=9, weight="bold")
ax.set_ylim(0, 100)
ax.set_yticks([0, 25, 50, 75, 100])
ax.set_yticklabels([f"{v}%" for v in [0, 25, 50, 75, 100]], color="#5c5b55", fontsize=9)
ax.tick_params(axis="x", colors="#5c5b55", labelsize=9, length=0)
ax.tick_params(axis="y", length=0)
ax.grid(axis="y", color="#e4e3df", lw=0.8); ax.set_axisbelow(True)
for s in ax.spines.values():
    s.set_visible(False)
ax.set_title(f"Music listening device (2017–{last})", loc="left", fontsize=12, weight="bold", color="#1f1f1e", pad=22)
ax.text(0, 1.03, "Share of music listening hours on Spotify each year (podcasts excluded)", transform=ax.transAxes, fontsize=9, color="#5c5b55")
ax.legend(loc="upper left", bbox_to_anchor=(0.62, 1.13), ncol=2, frameon=False, fontsize=9)
fig.text(0.01, 0.01, f'*{last} is a partial year. From Oct. 2022 Spotify records only "ios"/"osx", not the device model.', fontsize=7.5, color="#5c5b55")
plt.tight_layout(rect=(0, 0.03, 1, 1))
plt.savefig("phone-vs-computer.png", facecolor=bg)
print("Wrote phone-computer-hours.csv and phone-vs-computer.png")
