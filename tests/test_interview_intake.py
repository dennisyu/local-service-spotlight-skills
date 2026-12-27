import io
import json
from pathlib import Path
import runpy
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/content-factory"
inspect = runpy.run_path(str(SKILL / "scripts/interview_gaps.py"))["inspect"]


class InterviewTests(unittest.TestCase):
    def test_mapping_is_never_a_publish_decision(self):
        data = ("\ufeff#,Verified URL,article_url,Name\n"
                "1,https://site.test/a,https://site.test/b,private guest\n"
                "2,https://site.test/a,,another\n3,https://site.test/c\n"
                "4,,\n5,https://site.test/d,https://site.test/e\n"
                "6,https://user@site.test/u,,\n\n")
        result = inspect(io.StringIO(data))
        self.assertEqual(result, inspect(io.StringIO(data)))
        self.assertEqual(result["rows"], 6)
        self.assertEqual(result["distinct_source_strings"], 3)
        self.assertEqual(result["repeated_source_ids"], [[1, 2]])
        self.assertEqual([r["next_check"] for r in result["leads"]],
                         ["resolve_duplicate", "resolve_duplicate", "search_existing_work",
                          "resolve_source", "verify_match_and_derivatives", "resolve_source"])
        self.assertNotIn("site.test", json.dumps(result))
        self.assertNotIn("private guest", json.dumps(result))

    def test_ambiguous_schema_or_id_stops(self):
        for csv_text in ["#,Verified URL\n", "#,article_url,Verified URL,article_url",
                         "#,Verified URL,article_url\n1,,\n01,,", "#,Verified URL,article_url\n,unknown,"]:
            with self.assertRaises(ValueError):
                inspect(io.StringIO(csv_text))

    def test_entry_points(self):
        for name in ("content-factory", "content-agent", "video-repurposing-agent"):
            body = (ROOT / "skills" / name / "SKILL.md").read_text().split("<!-- shared-rule:")[0]
            self.assertIn("repurpose-videos-into-blog-posts-via-content-factory", body)
        self.assertIn("#interview-checklist", (ROOT / "standards/content-factory-four-stages.md").read_text())
