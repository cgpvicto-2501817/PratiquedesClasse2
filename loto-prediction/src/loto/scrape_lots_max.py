"""Récupère, pour les tirages récents du Lotto Max, le nombre de gagnants et le lot par
catégorie (LotteryGuru, source tierce ; 1 requête / seconde).

    python -m loto.scrape_lots_max --pages 21 --out data/lottomax_lots.csv
"""
import argparse
import csv
import datetime as dt
import re
import time
import urllib.request

from .scrape_lots import text_of

URL = "https://lotteryguru.com/canada-lottery-results/ca-lotto-max/ca-lotto-max-results-history?page={}"
TIERS = ["7", r"6 \+ 1", "6", r"5 \+ 1", "5", r"4 \+ 1", "4", r"3 \+ 1", "3"]
DRAW = re.compile(
    r"(?:Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day (\d{2} \w{3} \d{4}) ((?:\d{1,2} ){7}\d{1,2}) Jackpot \$([\d,.]+) "
    r"Show Prizes Prizes - \d{2} \w{3} \d{4} Match Amount Winners "
    + " ".join(t + r" \$([\d,.]+) ([\d,]+)" for t in TIERS))
COLS = ["lot7", "g7", "lot6b", "g6b", "lot6", "g6", "lot5b", "g5b", "lot5", "g5",
        "lot4b", "g4b", "lot4", "g4", "lot3b", "g3b", "lot3", "g3"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pages", type=int, default=21)
    ap.add_argument("--out", default="data/lottomax_lots.csv")
    a = ap.parse_args()
    rows = {}
    for p in range(1, a.pages + 1):
        req = urllib.request.Request(URL.format(p), headers={"User-Agent": "Mozilla/5.0 (recherche statistique)"})
        t = text_of(urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore"))
        for m in DRAW.finditer(t):
            date = dt.datetime.strptime(m.group(1), "%d %b %Y").date().isoformat()
            nums = [int(x) for x in m.group(2).split()]
            vals = [float(x.replace(",", "")) for x in m.groups()[2:]]
            rows[date] = [date, *sorted(nums[:7]), nums[7], *vals]
        print("page", p, len(rows), flush=True)
        time.sleep(1)
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["date", *[f"n{i}" for i in range(1, 8)], "bonus", "gros_lot", *COLS])
        for d in sorted(rows):
            w.writerow(rows[d])
    print(len(rows), "tirages écrits dans", a.out)


if __name__ == "__main__":
    main()
