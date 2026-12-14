"""Index explicit italic quotations against local KJV; not a source audit."""
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
MASTER = HERE.parent / "review/sententiae-de-promovendo-evangelio.md"
KJV = ROOT / "shared/kjv.json"


def normalize(text):
    return " ".join(re.findall(r"[a-z0-9]+", text.lower()))


def main():
    text = MASTER.read_text()
    rows = json.loads(KJV.read_text())["resultset"]["row"]
    verses = [row["field"] for row in rows]
    windows = []
    for i, v in enumerate(verses):
        group = [v]
        for following in verses[i + 1:i + 4]:
            if following[1:3] != v[1:3]:
                break
            group.append(following)
        windows.append((group, normalize(" ".join(x[4] for x in group))))
    occurrences = []
    for match in re.finditer(r'\*“([^”]+)”[,;.]?\*', text):
        quote = match.group(1)
        fragments = [normalize(x) for x in re.split(r"…|\.{3}", quote)]
        fragments = [x for x in fragments if x]
        candidates = set()
        for group, window in windows:
            padded = " " + window + " "
            pos = 0
            for fragment in fragments:
                found = padded.find(" " + fragment + " ", pos)
                if found < 0:
                    break
                pos = found + len(fragment) + 1
            else:
                # Keep only minimal verse spans that contain the quotation.
                for length in range(1, len(group) + 1):
                    sub = " " + normalize(" ".join(v[4] for v in group[:length])) + " "
                    start = 0
                    for fragment in fragments:
                        found = sub.find(" " + fragment + " ", start)
                        if found < 0:
                            break
                        start = found + len(fragment) + 1
                    else:
                        candidates.add((group[0][1], group[0][2], group[0][3], group[length-1][3]))
                        break
        minimal = sorted(c for c in candidates if not any(
            d != c and d[:2] == c[:2] and d[2] >= c[2] and d[3] <= c[3]
            for d in candidates))
        columns = re.findall(r"<!-- col\.(\d+) -->", text[:match.start()])
        occurrences.append({
            "column": int(columns[-1]) if columns else None,
            "line": text.count("\n", 0, match.start()) + 1,
            "quotation": quote,
            "candidate_references": [dict(zip(("book_number", "chapter", "first_verse", "last_verse"), c)) for c in minimal],
            "status": "wording_match" if minimal else "needs_review",
        })
    report = {
        "scope": "Explicit italic curly-quoted passages only. Case/punctuation ignored; ellipses matched in order within up to four verses in one chapter. Candidate references are not adjudicated citations. Latin fidelity, printed references, paraphrases and unmarked quotations require manual review.",
        "master_sha256": hashlib.sha256(MASTER.read_bytes()).hexdigest(),
        "kjv_sha256": hashlib.sha256(KJV.read_bytes()).hexdigest(),
        "book_numbering": "Canonical Protestant order: Genesis=1 through Revelation=66",
        "occurrence_count": len(occurrences),
        "unmatched_count": sum(x["status"] == "needs_review" for x in occurrences),
        "occurrences": occurrences,
    }
    (HERE / "kjv-quotation-index.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: report[k] for k in ("occurrence_count", "unmatched_count")}))


if __name__ == "__main__":
    main()
