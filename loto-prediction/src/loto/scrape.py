"""Récupère l'historique du Lotto 6/49 depuis les pages d'archive mensuelles de LotteryExtreme
(source tierce, non officielle ; robots.txt n'interdit pas /canada/). 1 requête / seconde.

    python -m loto.scrape --start 2009-01 --end 2026-12 --out data/tirages.csv --cache /chemin/cache
"""
import argparse
import csv
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

URL = "https://www.lotteryextreme.com/canada/lotto649-results"
ROW = re.compile(r"\((\d{4}-\d{2}-\d{2}) \w+\)\s*(?:Winners\s*)?((?:\d{1,2}\s+){6}\d{1,2})(?=\s|$)")


def months(start, end):
    y, m = map(int, start.split("-"))
    ey, em = map(int, end.split("-"))
    while (y, m) <= (ey, em):
        yield f"{y:04d}-{m:02d}"
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)


def fetch_month(ym, cache=None, retries=3):
    cf = Path(cache) / f"{ym}.html" if cache else None
    if cf and cf.exists():
        return cf.read_text(encoding="utf-8", errors="ignore")
    body = urllib.parse.urlencode({"mode": "month", "year_month": ym}).encode()
    for attempt in range(retries):
        try:
            req = urllib.request.Request(URL, data=body, headers={"User-Agent": "Mozilla/5.0 (recherche statistique)"})
            html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")
            if cf:
                cf.parent.mkdir(parents=True, exist_ok=True)
                cf.write_text(html, encoding="utf-8")
            time.sleep(1.0)
            return html
        except Exception:
            time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"Échec de téléchargement pour {ym}")


def parse(html):
    text = re.sub(r"<script.*?</script>|<style.*?</style>", "", html, flags=re.S)
    text = re.sub(r"<[^>]+>|&nbsp;", " ", text)
    text = re.sub(r"\s+", " ", text)
    out = {}
    for date, nums in ROW.findall(text):
        v = [int(x) for x in nums.split()]
        main, bonus = sorted(v[:6]), v[6]
        if len(set(main)) != 6 or not all(1 <= n <= 49 for n in main + [bonus]):
            raise ValueError(f"Tirage invalide {date}: {v}")
        out[date] = (main, bonus)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", default="2009-01")
    ap.add_argument("--end", required=True)
    ap.add_argument("--out", default="data/tirages.csv")
    ap.add_argument("--cache")
    a = ap.parse_args()
    draws = {}
    for ym in months(a.start, a.end):
        found = parse(fetch_month(ym, a.cache))
        bad = [d for d in found if not d.startswith(ym)]
        if bad:
            raise ValueError(f"{ym}: dates hors du mois {bad}")
        draws.update(found)
        print(ym, len(found), flush=True)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["date", "n1", "n2", "n3", "n4", "n5", "n6", "bonus"])
        for d in sorted(draws):
            main_, bonus = draws[d]
            w.writerow([d, *main_, bonus])
    print(f"{len(draws)} tirages écrits dans {a.out}")


if __name__ == "__main__":
    main()
