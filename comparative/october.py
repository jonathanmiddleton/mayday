"""Locate four decimal headings and the October 2017 group. Python 3.10+.

    python3 -B comparative/october.py .research/texts
    python3 -B comparative/october.py .research/texts --captures DIR --out /tmp/october.tsv
    python3 -B comparative/october.py .research/texts --captures DIR --fetch --out /tmp/october.tsv

Optional downloads are of the 15 listed public, unmodified HTML pages only.
"""
from argparse import ArgumentParser
import csv
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from hashlib import sha256
from pathlib import Path
import re
import subprocess


TIMES = {
    "90-mar21": "020238", "90-may1": "020242", "91-may1": "020310",
    "93-may1": "020340", "97-dec3": "020416", "99-may1": "020432",
    "00-may1": "020442", "02-may1": "020513", "04-may1": "020538",
    "08-may1": "020630", "15-may1": "020721", "16-mar23": "020728",
    "16-apr30": "020732", "16-dec7": "020736", "17-may1": "020741",
}
DECIMAL = re.compile(rb"<b>\s*([0-9]+[.][0-9]+)\s*</b>", re.I)
FOLLOW = re.compile(rb"\s*(\d{1,2}[./-]\d{1,2}[./-](?:\d{4}|\d\d))?\s*(?:<br>)?\s*<pre>", re.I)
# The second opening tag on 91-may1.html is malformed. Retain it.
OCT = re.compile(rb"^\s*<b(?:>|\()[^\n]{0,190}?</b>\s*10[./-](\d{1,2})[./-](?:20)?17\b", re.I)
INDEX = Path(__file__).resolve().parents[1] / "evidence" / "sources.tsv"


def fetch_capture(cache, name, grab):
    stamp = "20230217" + TIMES[name]
    url = f"https://arquivo.pt/wayback/{stamp}id_/http://maydaymystery.org/mayday/texts/{name}.html"
    base = cache / f"{name}-{stamp}id_"
    page, headers = base.with_suffix(".html"), base.with_suffix(".headers")
    if grab and not (page.exists() and headers.exists()):
        cache.mkdir(exist_ok=True, parents=True)
        subprocess.run(["curl", "--fail", "--location", "--silent", "--show-error",
                        "--max-time", "50", "--dump-header", str(headers),
                        "--output", str(page), url], check=True)
    seen = re.findall(r"^Memento-Datetime: (.*)", headers.read_text(), flags=re.I | re.M)
    dt = parsedate_to_datetime(seen[-1]).astimezone(timezone.utc)
    if dt.strftime("%Y%m%d%H%M%S") != stamp:
        raise ValueError(f"Different capture returned for {url}")
    return page.read_bytes(), url, stamp


def inspect(directory, provided, out, grab):
    pages = sorted(directory.glob("*.html"))
    with INDEX.open(encoding="utf-8") as f:
        records = {Path(r["discussion"]).stem: r for r in csv.DictReader(f, delimiter="\t")}
    assert len(records) == 133 and set(records) <= {p.stem for p in pages}
    found, comments, dated, keys = [], [], [], set()
    for p in pages:
        raw = p.read_bytes()
        name = p.stem
        for m in DECIMAL.finditer(raw):
            found.append(name)
            if FOLLOW.match(raw[m.end():]):
                comments.append(name)
            print("decimal", name, raw[:m.start()].count(b"\n") + 1, m[1].decode(),
                  "comment format", bool(FOLLOW.match(raw[m.end():])))
            keys.add(name)
        for line, s in enumerate(raw.splitlines(), 1):
            m = OCT.match(s)
            if m:
                dated.append((int(m[1]), name, line))
                keys.add(name)
    print("html", len(pages), "indexed", len(records))
    print("decimal labels", len(found), "in comment format", len(comments))
    print("October", len(dated), sorted(dated))
    print("outside indexed discussions", sorted(keys - set(records)))
    print("extra captures", sorted(set(TIMES) - keys))
    if provided is None:
        return
    rows = []
    for name in TIMES:
        current = (directory / f"{name}.html").read_bytes()
        former, url, stamp = fetch_capture(provided, name, grab)
        indexes = []
        for n, line in enumerate(former.splitlines(), 1):
            if OCT.match(line) or DECIMAL.search(line) or b"5/1/72 - the unavoidable ..." in line:
                indexes.append(n)
                if line not in current.splitlines():
                    raise ValueError(f"Heading changed, {name}:{n}")
                # Compare whole comment bodies where available, not only headings.
                tail = b"\n".join(former.splitlines()[n-1:])
                if re.search(rb"<pre>", b"\n".join(tail.splitlines()[:3]), flags=re.I):
                    block = re.split(rb"</pre>", tail, maxsplit=1, flags=re.I)[0]
                    if block not in b"\n".join(current.splitlines()):
                        raise ValueError(f"Body changed, {name}:{n}")
        if not indexes:
            raise ValueError(name)
        rows.append((records[name]["entry"], ",".join(map(str, indexes)), stamp,
                     len(former), sha256(former).hexdigest(), sha256(current).hexdigest(),
                     int(former == current), url, records[name]["discussion"]))
    print("exact pages", sum(r[6] for r in rows), "of", len(rows))
    if out:
        with out.open("w", encoding="utf8", newline="") as f:
            w = csv.writer(f, delimiter="\t", lineterminator="\n")
            w.writerow(("entry", "lines", "memento_utc", "bytes", "sha256_2023", "sha256_live",
                        "same_bytes", "archived", "live"))
            w.writerows(rows)


if __name__ == "__main__":
    ap = ArgumentParser(description=__doc__)
    ap.add_argument("texts", type=Path)
    ap.add_argument("--captures", type=Path)
    ap.add_argument("--fetch", action="store_true")
    ap.add_argument("--out", type=Path)
    args = ap.parse_args()
    if (args.fetch or args.out) and not args.captures:
        ap.error("Specify a capture directory with --captures")
    inspect(args.texts, args.captures, args.out, args.fetch)
