"""Check pre-save and later copies of the newspaper discussions.

Replays sometimes change line endings or inject code. Files are identified
by digest, not merely by a timestamp in the URL. No network access here.
"""
import argparse
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlsplit

from worksheet import HERE, INDEX, contents, digest, local, read_tsv, sources, workbook


def pages():
    return list(read_tsv(HERE / "worksheet-archive.tsv"))


def matches(item):
    return [] if item["rows"] == "-" else [int(s) for s in item["rows"].split(",")]


def map_issues(pages, phase):
    out = defaultdict(list)
    for a in pages:
        if a["phase"] == phase:
            for n in matches(a):
                out[n].append(int(a["entry"]))
    return out


def check(root, replays, partial):
    rows = workbook(root)
    manifest = pages()
    refs = sources()
    recent = {int(r["row"]) for r in read_tsv(HERE / "worksheet.tsv") if r["discussion_entries"] != "-"}
    checked = 0
    available = set()
    for item in manifest:
        i = int(item["entry"])
        name = urlsplit(item["replay"]).path.split("/")[-1]
        assert name == refs[i].split("/")[-1]
        phase = item["phase"]
        d = item["capture"]
        assert phase == ("before" if d[:8] < "20010316" else "after")
        assert f"/{d}id_/" in item["replay"]
        assert (phase, i) not in available
        available.add((phase, i))
        p = local(root, refs[i])
        if digest(p.read_bytes()) != item["sha256"]:
            if not replays:
                continue
            p = replays / item["file"]
            if not p.is_file() and partial:
                continue
        raw = p.read_bytes()
        if digest(raw) != item["sha256"]:
            raise ValueError("Different copy: " + str(p))
        page = contents(raw)
        assert [r.number for r in rows if r.sentence in page] == matches(item), item
        checked += 1
    print("Verified copies", checked, "/", len(available))
    for phase in ("before", "after"):
        issues = map_issues(manifest, phase)
        n = sum(p == phase for p, _ in available)
        dates = [r["capture"] for r in manifest if r["phase"] == phase]
        print(phase, n, min(dates), max(dates), len(issues), "rows on", sum(map(len, issues.values())), "row-page pairs")
        if phase == "before":
            print("Today only", sorted(recent - set(issues)))
            print("Then only", sorted(set(issues) - recent))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=INDEX.resolve().parents[1] / ".research")
    parser.add_argument("--replays", type=Path, help="copies named by the file column")
    parser.add_argument("--partial", action="store_true", help="allow missing replays")
    args = parser.parse_args()
    check(args.cache, args.replays, args.partial)
