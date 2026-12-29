"""Récupère l'historique d'un jeu depuis les pages d'archive mensuelles de LotteryExtreme
(source tierce, non officielle ; robots.txt n'interdit pas /canada/). 1 requête / seconde.

    python -m loto.scrape --start 2009-01 --end 2026-12 --out data/tirages.csv
    python -m loto.scrape --jeu max --start 2026-12 --end 2026-12 --out data/lottomax_2019_2026.csv

Si le fichier de sortie existe déjà, les tirages récupérés y sont fusionnés (mise à jour).
"""
import argparse
import csv
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

JEUX = {  # nom : (page, numéros par tirage, plus grand numéro possible)
    "649": ("https://www.lotteryextreme.com/canada/lotto649-results", 6, 49),
    "max": ("https://www.lotteryextreme.com/canada/lottomax-results", 7, 52),
}
URL = JEUX["649"][0]


def row_re(pick):
    return re.compile(r"\((\d{4}-\d{2}-\d{2}) \w+\)\s*(?:Winners\s*)?((?:\d{1,2}\s+){%d}\d{1,2})(?=\s|$)" % pick)


def months(start, end):
    y, m = map(int, start.split("-"))
    ey, em = map(int, end.split("-"))
    while (y, m) <= (ey, em):
        yield f"{y:04d}-{m:02d}"
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)


def fetch_month(ym, cache=None, retries=3, url=URL):
    cf = Path(cache) / f"{ym}.html" if cache else None
    if cf and cf.exists():
        return cf.read_text(encoding="utf-8", errors="ignore")
    body = urllib.parse.urlencode({"mode": "month", "year_month": ym}).encode()
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, data=body, headers={"User-Agent": "Mozilla/5.0 (recherche statistique)"})
            html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")
            if cf:
                cf.parent.mkdir(parents=True, exist_ok=True)
                cf.write_text(html, encoding="utf-8")
            time.sleep(1.0)
            return html
        except Exception:
            time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"Échec de téléchargement pour {ym}")


def parse(html, pick=6, pool=49):
    text = re.sub(r"<script.*?</script>|<style.*?</style>", "", html, flags=re.S)
    text = re.sub(r"<[^>]+>|&nbsp;", " ", text)
    text = re.sub(r"\s+", " ", text)
    out = {}
    for date, nums in row_re(pick).findall(text):
        v = [int(x) for x in nums.split()]
        main, bonus = sorted(v[:pick]), v[pick]
        if len(set(main)) != pick or bonus in main or not all(1 <= n <= pool for n in main + [bonus]):
            raise ValueError(f"Tirage invalide {date}: {v}")
        out[date] = (main, bonus)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jeu", choices=sorted(JEUX), default="649")
    ap.add_argument("--start", default="2009-01")
    ap.add_argument("--end", required=True)
    ap.add_argument("--out", default="data/tirages.csv")
    ap.add_argument("--cache")
    a = ap.parse_args()
    url, pick, pool = JEUX[a.jeu]
    header = ["date", *[f"n{i}" for i in range(1, pick + 1)], "bonus"]
    draws = {}
    out = Path(a.out)
    if out.exists():
        with open(out, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                draws[r["date"]] = ([int(r[f"n{i}"]) for i in range(1, pick + 1)], int(r["bonus"]))
    before = len(draws)
    for ym in months(a.start, a.end):
        found = parse(fetch_month(ym, a.cache, url=url), pick, pool)
        bad = [d for d in found if not d.startswith(ym)]
        if bad:
            raise ValueError(f"{ym}: dates hors du mois {bad}")
        changed = [d for d in found if d in draws and draws[d] != found[d]]
        if changed:
            raise ValueError(f"{ym}: tirages différents de ceux déjà enregistrés {changed}")
        draws.update(found)
        print(ym, len(found), flush=True)
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        for d in sorted(draws):
            main_, bonus = draws[d]
            w.writerow([d, *main_, bonus])
    print(f"{len(draws)} tirages dans {a.out} ({len(draws) - before} nouveaux)")


if __name__ == "__main__":
    main()
