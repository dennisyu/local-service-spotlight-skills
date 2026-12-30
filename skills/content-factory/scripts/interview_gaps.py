"""Read a private episode CSV on stdin. Print triage evidence only, never send it."""
import csv
import json
import sys
from collections import Counter, defaultdict
from urllib.parse import urlsplit, urlunsplit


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


def stable_url(value):
    """Return a privacy-safe dedup key; callers never emit this value."""
    try:
        parsed = urlsplit(value)
        if parsed.scheme not in ("https", "http") or not parsed.hostname:
            return None
        path = parsed.path.rstrip("/") or "/"
        return urlunsplit((parsed.scheme.lower(), parsed.netloc.lower(), path,
                           parsed.query, ""))
    except ValueError:
        return None


def inspect(stream):
    rows = csv.reader(stream, strict=True)
    header = [x.strip().lstrip("\ufeff") for x in next(rows, [])]
    fields = ("#", "Verified URL", "article_url")
    if any(header.count(f) != 1 for f in fields):
        raise ValueError("Need exactly one #, Verified URL and article_url column")
    indices = [header.index(f) for f in fields]
    optional_names = ("Source ID", "Release URL", "Mention Type", "Status", "Final Owner",
                      "Producer Owner", "Editor Owner", "Clip Owner", "Proof")
    for name in optional_names:
        if header.count(name) > 1:
            raise ValueError("Optional columns must be unique")
    optional = {name: header.index(name) for name in optional_names if name in header}
    prior = set()
    leads = []
    counts = Counter()
    matches = defaultdict(list)
    source_ids = defaultdict(list)
    releases = defaultdict(list)
    scoreboard = Counter()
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
            matches[stable_url(source)].append(number)
        def cell(name):
            i = optional.get(name)
            return row[i].strip() if i is not None and i < len(row) else ""
        source_id = cell("Source ID")
        release = cell("Release URL")
        mention_type = cell("Mention Type").lower()
        status = cell("Status").lower()
        if source_id:
            source_ids[source_id].append(number)
        if release:
            if classify_link(release) == "recorded":
                releases[stable_url(release)].append(number)
                scoreboard["release_url_recorded"] += 1
            else:
                scoreboard["release_url_needs_format_check"] += 1
        else:
            scoreboard["release_url_missing"] += 1
        scoreboard["primary_mentions" if mention_type == "primary" else
                   "contextual_mentions" if mention_type == "contextual" else
                   "mention_type_unknown"] += 1
        scoreboard[f"status_{status}" if status in
                   ("new", "claimed", "in_progress", "held", "live", "verified", "closed",
                    "not_started", "prepared", "live_unverified", "live_verified",
                    "already_live_verified", "inapplicable")
                   else "status_unknown"] += 1
        for lane in ("Producer Owner", "Editor Owner", "Clip Owner"):
            scoreboard[f"{lane.lower().replace(' ', '_')}_assigned"] += bool(cell(lane))
        scoreboard["final_owner_assigned"] += bool(cell("Final Owner"))
        scoreboard["proof_recorded"] += bool(cell("Proof"))
        leads.append(dict(row_id=number, source=src, article=art))
    duplicate_groups = []
    for kind, groups_by_key in (("source_url", matches), ("source_id", source_ids),
                                ("release_url", releases)):
        duplicate_groups.extend(dict(kind=kind, row_ids=ids)
                                for ids in groups_by_key.values() if len(ids) > 1)
    duplicates = {n for group in duplicate_groups for n in group["row_ids"]}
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
    return dict(scope="Inventory triage only. Counts are CSV inputs, not verified claims or live state. Verify identity, source class, owner, rights, holds and actual destinations.",
                rows=len(leads), counts=dict(counts), distinct_source_strings=len(matches),
                repeated_source_ids=[group["row_ids"] for group in duplicate_groups
                                     if group["kind"] == "source_url"],
                duplicate_groups=duplicate_groups, scoreboard=dict(scoreboard), leads=leads)


if __name__ == "__main__":
    try:
        print(json.dumps(inspect(sys.stdin), indent=2))
    except (csv.Error, ValueError) as error:
        sys.exit(str(error))
