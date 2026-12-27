"""Read a private episode CSV on stdin. Print triage evidence only, never send it."""
import csv
import json
import sys
from collections import Counter, defaultdict
from urllib.parse import urlsplit


def classify_link(value):
    if not value:
        return "missing"
    try:
        url = urlsplit(value)
        if (url.scheme in ("https", "http") and url.hostname and
                url.username is None and not any(c.isspace() for c in value)):
            return "recorded"
    except ValueError:
        pass
    return "check_format"


def inspect(stream):
    rows = csv.reader(stream, strict=True)
    header = [x.strip().lstrip("\ufeff") for x in next(rows, [])]
    fields = ("#", "Verified URL", "article_url")
    if any(header.count(f) != 1 for f in fields):
        raise ValueError("Need exactly one #, Verified URL and article_url column")
    indices = [header.index(f) for f in fields]
    prior = set()
    leads = []
    counts = Counter()
    matches = defaultdict(list)
    for row in rows:
        if not any(cell.strip() for cell in row):
            continue
        if len(row) > len(header):
            raise ValueError("Unexpected columns. Check CSV quoting.")
        number, source, article = [row[i].strip() if i < len(row) else "" for i in indices]
        if not number.isascii() or not number.isdecimal() or int(number) in prior:
            raise ValueError("Missing, invalid or repeated numeric record ID")
        number = int(number)
        prior.add(number)
        src, art = map(classify_link, (source, article))
        counts[f"source_{src}"] += 1
        counts[f"article_{art}"] += 1
        if src == "recorded":
            matches[source].append(number)
        leads.append(dict(row_id=number, source=src, article=art))
    groups = [ids for ids in matches.values() if len(ids) > 1]
    duplicates = {n for ids in groups for n in ids}
    for item in leads:
        if item["row_id"] in duplicates:
            action = "resolve_duplicate"
        elif item["source"] != "recorded":
            action = "resolve_source"
        elif item["article"] != "recorded":
            action = "search_existing_work"
        else:
            action = "verify_match_and_derivatives"
        item["next_check"] = action
    return dict(scope="Mappings only. Verify identity, owner, rights, holds and actual destinations.",
                rows=len(leads), counts=dict(counts), distinct_source_strings=len(matches),
                repeated_source_ids=groups, leads=leads)


if __name__ == "__main__":
    try:
        print(json.dumps(inspect(sys.stdin), indent=2))
    except (csv.Error, ValueError) as error:
        sys.exit(str(error))
