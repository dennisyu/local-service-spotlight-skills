---
{
  "title": "Never put a list that grows with the data in a URL; page by last id, not offset",
  "severity": "error",
  "captured": "2026-12-23",
  "captured_from": "Fleet operations log, 2026-12-23 and 2026-12-24: a search API put one filter clause per published region in the request URL and died at a gateway limit of about 25,000 characters with an empty error that never reached the logs; a sitemap that paged by offset took ~58 seconds per scan and timed out at 60 seconds. Keyset pagination fixed both.",
  "applies_to": [
    "agent-behaviour",
    "engineering"
  ]
}
---

## Never put a list that grows with the data in a URL; page by last id, not offset

- **A list that grows with the data does not belong in a URL.** Gateways refuse
  over-long paths and queries — one observed limit is about 24,900 characters — and
  the rejection can arrive with an empty error message and never appear in the edge
  logs. The failure mode is silence, not a clean 4xx. Filter server-side or in the
  application instead.
- **Page large tables by keyset, not by offset.** `WHERE id > :last_seen` costs the
  same on page one and page nine hundred; `OFFSET 90000` re-reads and discards
  ninety thousand rows first. On one live table the offset page cost 1,034 ms where
  the first page cost 18 ms — and a full offset scan ran past the 60-second function
  limit, taking the sitemap down.
- **Re-test the slow thing after every deploy.** A deploy clears caches, so the
  expensive endpoint is rebuilt from zero on the next request. After shipping, fetch
  the slow endpoint (sitemap, coverage report, full export) as well as the page you
  changed.
