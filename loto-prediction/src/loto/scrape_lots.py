"""Récupère, pour les tirages récents, le nombre de gagnants et le lot par catégorie
(LotteryGuru, source tierce ; 1 requête / seconde).

    python -m loto.scrape_lots --pages 21 --out data/lots.csv     (fusionne avec le fichier existant)
"""
import argparse
import os
import csv
import datetime as dt
import re
import time
import urllib.request

URL = "https://lotteryguru.com/canada-lottery-results/ca-lotto-6-49/ca-lotto-6-49-results-history?page={}"
DRAW = re.compile(
    r"(?:Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day (\d{2} \w{3} \d{4}) ((?:\d{1,2} ){6}\d{1,2}) Jackpot \S+ "
    r"Show Prizes Prizes - \d{2} \w{3} \d{4} Match Amount Winners "
    r"6 \$([\d,.]+) ([\d,]+) 5 \+ 1 \$([\d,.]+) ([\d,]+) 5 \$([\d,.]+) ([\d,]+) 4 \$([\d,.]+) ([\d,]+) "
    r"3 \$([\d,.]+) ([\d,]+) 2 \+ 1 \$([\d,.]+) ([\d,]+) 2 \$([\d,.]+) ([\d,]+)")
COLS = ["lot6", "g6", "lot5b", "g5b", "lot5", "g5", "lot4", "g4", "lot3", "g3", "lot2b", "g2b", "lot2", "g2"]


def text_of(html):
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", html, flags=re.S)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t))


def merge_write(path, header, rows):
    """Écrit rows (date -> ligne) dans path en gardant les tirages déjà présents : une mise à jour
    de quelques pages n'efface donc pas l'historique. Rend (nombre total, nombre de nouveaux)."""
    old = {}
    if os.path.exists(path):
        with open(path, newline="", encoding="utf-8") as f:
            r = csv.reader(f)
            if next(r, None) == header:
                old = {row[0]: row for row in r if row}
    nouveaux = sum(d not in old for d in rows)
    old.update({d: [str(x) for x in v] for d, v in rows.items()})
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        for d in sorted(old):
            w.writerow(old[d])
    return len(old), nouveaux


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pages", type=int, default=21)
    ap.add_argument("--out", default="data/lots.csv")
    a = ap.parse_args()
    rows = {}
    for p in range(1, a.pages + 1):
        req = urllib.request.Request(URL.format(p), headers={"User-Agent": "Mozilla/5.0 (recherche statistique)"})
        t = text_of(urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore"))
        for m in DRAW.finditer(t):
            date = dt.datetime.strptime(m.group(1), "%d %b %Y").date().isoformat()
            nums = [int(x) for x in m.group(2).split()]
            vals = [float(x.replace(",", "")) for x in m.groups()[2:]]
            rows[date] = [date, *sorted(nums[:6]), nums[6], *vals]
        print("page", p, len(rows), flush=True)
        time.sleep(1)
    total, nouveaux = merge_write(a.out, ["date", "n1", "n2", "n3", "n4", "n5", "n6", "bonus", *COLS], rows)
    print(f"{total} tirages dans {a.out} ({nouveaux} nouveaux)")


if __name__ == "__main__":
    main()
