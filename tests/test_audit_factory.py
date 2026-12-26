"""Audit Factory 20: ledger, scoring, gates (positive + one negative per gate), render,
cost, router escalation, Basecamp export and the end-to-end pipeline (fake models).

Render tests skip when Playwright/Chromium is unavailable; everything else is stdlib +
pypdf and runs in CI.
"""
import copy
import importlib.util
import json
import pathlib
import shutil
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1] / "audit-factory"
sys.path.insert(0, str(ROOT))

from factory20 import basecamp, cost, gates, model as M, pipeline, render, router, score  # noqa: E402
from factory20.ledger import Ledger, blind_copy  # noqa: E402
from factory20.testing import fake_from_fixture  # noqa: E402

DEMO = ROOT / "fixtures" / "demo"
AUDIT = json.loads((DEMO / "audit.json").read_text())
LEDGER = Ledger.load(DEMO / "ledger.json")


def gate(a, tier="standard", expand=True):
    a = render.expand(a, LEDGER) if expand else a
    return {c["id"]: c for c in gates.gate_audit(a, LEDGER, tier).checks}


def status(checks, gid):
    hits = [c for k, c in checks.items() if k == gid]
    return hits[0]["status"] if hits else None


def have_browser():
    if importlib.util.find_spec("playwright") is None:
        return False
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            render.launch_chromium(p).close()
        return True
    except Exception:
        return False


class LedgerTests(unittest.TestCase):
    def test_loads_claude_format(self):
        st = LEDGER.stats()
        self.assertEqual(st["evidence"], 60)
        self.assertEqual(st["ambiguous"], 2)
        self.assertEqual(st["conflicts"], 3)
        self.assertEqual(st["unknowns"], 3)
        self.assertTrue(LEDGER.has("V-C02") and LEDGER.has("V-U01") and LEDGER.has("V-A01"))

    def test_pack_lists_every_row_once(self):
        pack = LEDGER.pack()
        for r in LEDGER.rows:
            self.assertEqual(pack.count(f"\n{r['id']} |"), 1, r["id"])

    def test_blind_copy_strips_prior_synthesis(self):
        data = json.loads((DEMO / "ledger.json").read_text())
        data["insights"] = ["the answer"]
        self.assertNotIn("insights", blind_copy(data))
        self.assertIn("items", blind_copy(data))

    def test_blind_copy_strips_guidance_inside_rows(self):
        # the first blind test leaked both of these and the drafting model copied them verbatim
        data = json.loads((DEMO / "ledger.json").read_text())
        data["conflicts"] = [{"id": "V-C01", "metric": "roofs", "value_a": {"value": "3,500"},
                              "how_audit_must_present": "Lead with 3,500 as 'Vega says'."}]
        data["items"][0]["notes"] = "[lane #4] Counted 386 reviews. [editor] Frame this as the hero claim."
        b = blind_copy(data)
        self.assertNotIn("how_audit_must_present", b["conflicts"][0])
        self.assertEqual(b["conflicts"][0]["value_a"]["value"], "3,500")
        self.assertEqual(b["items"][0]["notes"], "[lane #4] Counted 386 reviews.")
        self.assertNotIn("[editor]", json.dumps(b))

    def test_csv_ledger(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "l.csv"
            p.write_text("id,claim,value,source_url,state,evidence_class\nX-E001,claim,v,https://a.example,OBSERVED,SELF-CLAIM\n")
            L = Ledger.load(p)
            self.assertTrue(L.has("X-E001"))
            self.assertEqual(L.get("X-E001")["cls"], "SELF-CLAIM")


class ScoreTests(unittest.TestCase):
    def test_complete_total_is_the_sum(self):
        r = score.compute(AUDIT["exams"]["brand_authority"], "CONFIRMED")
        self.assertEqual(r["status"], "COMPLETE")
        self.assertEqual(r["total"], 38)
        self.assertEqual(r["verdict"], "BELOW PASS LINE")

    def test_unknown_row_is_incomplete_not_zero(self):
        ex = copy.deepcopy(AUDIT["exams"]["brand_authority"])
        ex["rows"][2]["score"] = "UNKNOWN"
        r = score.compute(ex, "CONFIRMED")
        self.assertEqual(r["status"], "INCOMPLETE")
        self.assertIsNone(r["total"])
        self.assertEqual(r["known_subtotal"], 33)

    def test_the_pass_line_is_the_rubrics_not_the_models(self):
        """A model that writes pass_line 30 must not turn a failing score into a PASS."""
        ex = copy.deepcopy(AUDIT["exams"]["brand_authority"])
        honest = score.compute(ex)
        ex["pass_line"] = 30
        bent = score.compute(ex)
        self.assertEqual((bent["verdict"], bent["pass_line"]), (honest["verdict"], score.PASS_LINE))
        self.assertLess(honest["total"], score.PASS_LINE)
        self.assertEqual(honest["verdict"], "BELOW PASS LINE")

    def test_identity_hold_has_no_number(self):
        r = score.compute(AUDIT["exams"]["brand_authority"], "HOLD")
        self.assertEqual(r["status"], "HOLD")
        self.assertIsNone(r["total"])

    def test_demo_rows_are_calibrated(self):
        flags = [f for f in score.calibration_flags(AUDIT["exams"]["brand_authority"], LEDGER) if f["level"] == "FAIL"]
        self.assertEqual(flags, [])

    def _flags(self, row):
        return {f["code"] for f in score.calibration_flags({"rows": [row]}, LEDGER)}

    def test_generous_seven_needs_two_independent_rows(self):
        self.assertIn("GENEROUS_7", self._flags({"n": 5, "score": 7, "why": "x", "evidence": ["V-E052", "V-E001"]}))

    def test_self_claims_cap_at_four(self):
        self.assertIn("SELF_CLAIM_CAP", self._flags({"n": 1, "score": 5, "why": "x", "evidence": ["V-E001", "V-E004"]}))

    def test_zero_needs_named_harm(self):
        self.assertIn("ZERO_NEEDS_HARM", self._flags({"n": 5, "score": 0, "why": "x", "evidence": ["V-E032"]}))
        self.assertNotIn("ZERO_NEEDS_HARM", self._flags({"n": 5, "score": 0, "why": "x", "harm": "form emails a dead domain", "evidence": ["V-E032"]}))

    def test_negative_evidence_cannot_carry_a_high_score(self):
        # broken financing page + dead contact form are independent, but they prove failure
        self.assertIn("CONTRADICTED", self._flags({"n": 5, "score": 8, "why": "x", "evidence": ["V-E052", "V-E031", "V-E032"]}))

    def test_polarity_heuristic_and_override(self):
        self.assertEqual(LEDGER.get("V-E031")["polarity"], "negative")
        self.assertEqual(LEDGER.get("V-E011")["polarity"], "positive")
        from factory20.ledger import polarity
        self.assertEqual(polarity({"claim": "no complaints in 3 years", "polarity": "positive"}), "positive")

    def test_unknown_support_fails(self):
        self.assertIn("UNKNOWN_SUPPORT", self._flags({"n": 9, "score": 3, "why": "x", "evidence": ["V-U03"]}))


class GatePositiveTests(unittest.TestCase):
    def test_demo_passes_standard(self):
        rep = gates.gate_audit(render.expand(AUDIT, LEDGER), LEDGER, "standard")
        # the synthetic demo has no real preparer photo, so G81 warns; nothing else may
        self.assertEqual(rep.verdict, "FIX", rep.failures())
        self.assertEqual([c["id"] for c in rep.checks if c["status"] != "PASS"], ["G81"])

    def test_a_real_audit_without_the_preparers_face_holds(self):
        real = copy.deepcopy(AUDIT)
        real["meta"]["confidentiality"] = "Client edition"
        rep = gates.gate_audit(render.expand(real, LEDGER), LEDGER, "standard")
        self.assertEqual(rep.verdict, "HOLD")
        self.assertEqual([c["id"] for c in rep.failures()], ["G81"])
        real["meta"]["prepared_by"]["photo"] = "assets/preparer.jpg"
        rep = gates.gate_audit(render.expand(real, LEDGER), LEDGER, "standard")
        self.assertNotIn("G81", {c["id"] for c in rep.checks if c["status"] != "PASS"})

    def test_a_missing_qr_tool_warns_and_is_not_sent_to_the_writer(self):
        rr = {"pdf_pages": 20, "overflow_pages": [], "fill": {}, "links": 500,
              "qr_decoded": "UNCHECKED: pdftoppm (poppler-utils) is not installed"}
        rep = gates.gate_render(rr, "https://localservicespotlight.com/install/").summary()
        r05 = next(c for c in rep["checks"] if c["id"] == "R05")
        self.assertEqual(r05["status"], "WARN")
        self.assertIn("pdftoppm", r05["msg"])
        self.assertNotEqual(rep["verdict"], "HOLD")
        self.assertFalse([i for i in pipeline.fix_list({"checks": []}, {"gates": rep}) if i["id"] == "R05"])

    def test_enterprise_is_stricter(self):
        rep = gates.gate_audit(render.expand(AUDIT, LEDGER), LEDGER, "enterprise")
        self.assertEqual(rep.verdict, "HOLD")
        self.assertIn("G13", {c["id"] for c in rep.failures()})


class GateNegativeTests(unittest.TestCase):
    """Each mutation must trip exactly the gate that guards it."""

    def mutate(self, fn, gid, expect="FAIL", expand=True):
        a = copy.deepcopy(AUDIT)
        fn(a)
        self.assertEqual(status(gate(a, expand=expand), gid), expect, gid)

    def page(self, a, n):
        return next(p for p in a["pages"] if p["n"] == n)

    def test_G01_page_count(self):
        self.mutate(lambda a: a["pages"].pop(), "G01")

    def test_G03_coverage(self):
        self.mutate(lambda a: self.page(a, 11).update(type="audience"), "G03")

    def test_G10_dangling_ref(self):
        self.mutate(lambda a: self.page(a, 3)["blocks"][0]["steps"][0]["evidence"].append("V-E999"), "G10")

    def test_G11_namesake_used_as_proof(self):
        self.mutate(lambda a: self.page(a, 2)["blocks"][0]["items"][0]["evidence"].append("V-A01"), "G11")

    def test_G20_too_few_cards(self):
        self.mutate(lambda a: self.page(a, 2)["blocks"][0].update(items=self.page(a, 2)["blocks"][0]["items"][:3]), "G20")

    def test_G21_card_without_so(self):
        self.mutate(lambda a: self.page(a, 2)["blocks"][0]["items"][1].pop("so"), "G21")

    def test_G22_summary_of_unknowns(self):
        def f(a):
            for c in self.page(a, 2)["blocks"][0]["items"][:3]:
                c["badge"] = "UNKNOWN"
        self.mutate(f, "G22")

    def test_G23_action_not_in_register(self):
        self.mutate(lambda a: self.page(a, 2)["blocks"][0]["items"][0]["actions"].append("A99"), "G23")

    def test_G30_label_headline(self):
        self.mutate(lambda a: self.page(a, 6).update(headline="Overview"), "G30")

    def test_G31_buzzword(self):
        def f(a):
            next(b for b in self.page(a, 3)["blocks"] if b["type"] == "prose")["text"].append("We will leverage synergy.")
        self.mutate(f, "G31")

    def test_G40_page_without_visual(self):
        self.mutate(lambda a: self.page(a, 12).update(blocks=[b for b in self.page(a, 12)["blocks"] if b["type"] not in M.VISUAL_BLOCKS]), "G40")

    def test_G50_identity_one_attribute(self):
        self.mutate(lambda a: a["meta"]["identity"].update(attributes=a["meta"]["identity"]["attributes"][:1]), "G50")

    def test_G52_generous_score(self):
        self.mutate(lambda a: a["exams"]["brand_authority"]["rows"][4].update(score=8), "G52")

    def test_G54_hand_typed_score(self):
        self.mutate(lambda a: self.page(a, 6).update(dek="Brand Authority is 61/100 by our count."), "G54")

    def test_G54_a_score_in_words_is_still_a_score(self):
        self.mutate(lambda a: self.page(a, 6).update(dek="Brand Authority is 61 out of 100 by our count."), "G54")

    def test_G54_no_score_out_of_100_without_a_complete_exam(self):
        hold = copy.deepcopy(AUDIT)
        hold["meta"]["identity"]["status"] = "HOLD"
        self.assertEqual(status(gate(hold), "G54"), "FAIL")         # the demo's headline says "38 of 100"
        unknown = copy.deepcopy(AUDIT)
        unknown["exams"]["brand_authority"]["rows"][6]["score"] = "UNKNOWN"
        self.assertEqual(status(gate(unknown), "G54"), "FAIL")
        self.assertEqual(status(gate(copy.deepcopy(AUDIT)), "G54"), "PASS")

    def test_G61_action_without_test(self):
        self.mutate(lambda a: a["actions"][0].update(acceptance_test="done"), "G61")

    def test_G62_duplicate_action_id(self):
        self.mutate(lambda a: a["actions"][1].update(id="A1"), "G62")

    def test_G70_personal_email(self):
        self.mutate(lambda a: self.page(a, 4)["blocks"][-1]["text"].append("Write to marisol@gmail.com."), "G70")

    def test_G71_phone(self):
        self.mutate(lambda a: self.page(a, 4)["blocks"][-1]["text"].append("Call 918-555-0142 today."), "G71")

    def test_G72_agent_receipt_on_client_page(self):
        self.mutate(lambda a: self.page(a, 20)["blocks"][0]["text"].append("Agent receipt: Claude · action: drafted"), "G72")

    def test_G24_page_two_over_budget(self):
        def f(a):
            c = self.page(a, 2)["blocks"][0]["items"][0]
            c["body"] += " " + " ".join(["In 2025 the crew logged 41 storm jobs."] * 10)
        self.mutate(f, "G24", expect="WARN")

    def test_G24_names_the_long_card(self):
        a = copy.deepcopy(AUDIT)
        self.page(a, 2)["blocks"][0]["items"][2]["body"] += " " + " ".join(["Nine of 12 crews."] * 6)
        msg = gate(a)["G24"]["msg"]
        self.assertIn("card 3", msg)
        self.assertIn("cut at least", msg)

    def test_G74_do_not_print_fails_without_repeating_the_secret(self):
        a = copy.deepcopy(AUDIT)
        self.page(a, 7)["blocks"][-1].setdefault("text", []).append("Investors valued it at $14M in March.")
        full = render.expand(a, LEDGER)
        checks = {c["id"]: c for c in gates.gate_audit(full, LEDGER, "standard", do_not_print=["$14M"]).checks}
        self.assertEqual(checks["G74"]["status"], "FAIL")
        self.assertNotIn("14m", checks["G74"]["msg"].lower())
        self.assertIn("page 7", checks["G74"]["msg"])
        clean = {c["id"]: c for c in gates.gate_audit(full, LEDGER, "standard", do_not_print=["never-printed-xyz"]).checks}
        self.assertEqual(clean["G74"]["status"], "PASS")

    def test_R02_message_says_how_much_to_cut(self):
        rr = {"pdf_pages": 20, "overflow_pages": [2], "fill": {}, "links": 100, "qr_decoded": "u",
              "overflow_detail": {"2": {"over_pct": 0.08, "cut_words": 52, "tallest": ["card 4 (78 words)"]}}}
        ch = {c["id"]: c for c in gates.gate_render(rr, "u").checks}
        self.assertEqual(ch["R02"]["status"], "FAIL")
        self.assertIn("cut about 52 words", ch["R02"]["msg"])
        self.assertIn("card 4", ch["R02"]["msg"])

    def test_G65_client_change_without_approval(self):
        self.mutate(lambda a: a["actions"][0].update(executor="AGENT"), "G65")   # A1 changes the client's site

    def test_G65_internal_report_needs_no_gate(self):
        self.assertEqual(status(gate(copy.deepcopy(AUDIT)), "G65"), "PASS")      # A16 posts to our own thread

    def test_G71_business_phone_allowed_when_listed(self):
        a = copy.deepcopy(AUDIT)
        self.page(a, 4)["blocks"][-1]["text"].append("The profile lists 918-555-0142 as the main line.")
        full = render.expand(a, LEDGER)
        listed = {c["id"]: c for c in gates.gate_audit(full, LEDGER, "standard", allowed_phones=["(918) 555-0142"]).checks}
        self.assertEqual(listed["G71"]["status"], "PASS")
        unlisted = {c["id"]: c for c in gates.gate_audit(full, LEDGER, "standard").checks}
        self.assertEqual(unlisted["G71"]["status"], "FAIL")

    def test_G80_missing_qr_without_expansion(self):
        self.mutate(lambda a: None, "G80", expand=False)

    def test_G80_expansion_adds_qr(self):
        self.assertEqual(status(gate(copy.deepcopy(AUDIT)), "G80"), "PASS")



def gate_statuses(a, gid, tier="standard", ledger=None, **kw):
    """Every status a gate reported. Some gates (G02, G51) report more than once, and a dict
    keyed by gate id would keep only the last one."""
    led = ledger or LEDGER
    rep = gates.gate_audit(render.expand(a, led), led, tier, **kw)
    return [c["status"] for c in rep.checks if c["id"] == gid]


def _reader_strings(obj, fn, key=None):
    """Apply fn to every reader-visible string (the text the gates count), in place."""
    if isinstance(obj, dict):
        for k, v in list(obj.items()):
            if isinstance(v, str) and k not in M._SKIP_TEXT_KEYS:
                obj[k] = fn(v)
            else:
                _reader_strings(v, fn, k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            if isinstance(v, str) and key not in M._SKIP_TEXT_KEYS:
                obj[i] = fn(v)
            else:
                _reader_strings(v, fn, key)


class GateMutationCoverageTests(unittest.TestCase):
    """The rest of the gates, so that every gate has a mutation that trips it (the claim in the
    kit README). Hard gates must FAIL; advisory gates must WARN."""

    def page(self, a, n):
        return next(p for p in a["pages"] if p["n"] == n)

    def trips(self, fn, gid, expect="FAIL", ledger=None, **kw):
        a = copy.deepcopy(AUDIT)
        fn(a)
        self.assertIn(expect, gate_statuses(a, gid, ledger=ledger, **kw), gid)
        self.assertNotIn(expect, gate_statuses(copy.deepcopy(AUDIT), gid, ledger=ledger, **kw), f"{gid} on the clean demo")

    def test_G02_fixed_page_has_the_wrong_type(self):
        self.trips(lambda a: self.page(a, 1).update(type="audience"), "G02")

    def test_G04_unknown_block_type(self):
        self.trips(lambda a: self.page(a, 5)["blocks"].append({"type": "sparkle"}), "G04")

    def test_G05_a_ledger_id_a_table_cannot_cite(self):
        data = json.loads((DEMO / "ledger.json").read_text())
        data["unknowns"][0]["id"] = "VU01"      # no hyphen: a table cell would print it as a word
        self.assertEqual(gate_statuses(copy.deepcopy(AUDIT), "G05", ledger=Ledger.from_json(data)), ["FAIL"])
        self.assertEqual(gate_statuses(copy.deepcopy(AUDIT), "G05"), ["PASS"])

    def test_G12_most_cited_rows_have_no_link(self):
        data = json.loads((DEMO / "ledger.json").read_text())
        for row in data["items"][:45]:
            row["source_url"] = ""
        self.assertIn("WARN", gate_statuses(copy.deepcopy(AUDIT), "G12", ledger=Ledger.from_json(data)))
        self.assertNotIn("WARN", gate_statuses(copy.deepcopy(AUDIT), "G12"))

    def test_G14_page_without_evidence(self):
        def f(a):
            for d in M.walk(self.page(a, 12)):
                for k in M.EVID_KEYS:
                    if k in d:
                        d[k] = []
        self.trips(f, "G14")

    def test_G32_thin_pages_on_average(self):
        self.trips(lambda a: _reader_strings(a["pages"], lambda s: " ".join(s.split()[:6])), "G32", "WARN")

    def test_G33_one_nearly_empty_page(self):
        self.trips(lambda a: self.page(a, 5).update(headline="One short claim on this page.", dek="",
                                                     blocks=[{"type": "photo", "src": "x.jpg"}]), "G33", "WARN")

    def test_G34_pages_without_numbers(self):
        import re
        self.trips(lambda a: _reader_strings(a["pages"], lambda s: re.sub(r"\d", "", s)), "G34", "WARN")

    def test_G41_one_kind_of_visual(self):
        def f(a):
            for p in a["pages"]:
                p["blocks"] = [b for b in p["blocks"] if b["type"] not in M.VISUAL_BLOCKS or b["type"] == "photo"]
        self.trips(f, "G41", "WARN")

    def test_G42_three_pages_with_the_same_layout(self):
        def f(a):
            for n in (10, 11):
                self.page(a, n)["blocks"] = copy.deepcopy(self.page(a, 9)["blocks"])
        self.trips(f, "G42", "WARN")

    def test_G51_nine_rows(self):
        self.trips(lambda a: a["exams"]["brand_authority"]["rows"].pop(), "G51")

    def test_G51_no_exam(self):
        self.trips(lambda a: a["exams"].pop("brand_authority"), "G51", "WARN")

    def test_G53_row_without_its_reason(self):
        self.trips(lambda a: a["exams"]["brand_authority"]["rows"][2].pop("why"), "G53", "WARN")

    def test_G60_too_few_actions(self):
        self.trips(lambda a: a.update(actions=a["actions"][:5]), "G60")

    def test_G63_action_without_executor(self):
        self.trips(lambda a: a["actions"][3].pop("executor"), "G63", "WARN")

    def test_G64_no_first_week(self):
        def f(a):
            for x in a["actions"]:
                if str(x.get("window")) == "7":
                    x["window"] = "30"
        self.trips(f, "G64", "WARN")

    def test_G73_bold_claim_on_a_self_claim(self):
        def f(a):
            card = self.page(a, 2)["blocks"][0]["items"][0]
            card.update(body="Vega is the largest roofer in Tulsa.", evidence=["V-E001"])
        self.trips(f, "G73", "WARN")

    def test_R01_R03_R04_render_gates(self):
        good = {"pdf_pages": 20, "overflow_pages": [], "fill": {str(n): 0.8 for n in range(1, 21)}, "links": 120}
        self.assertEqual({c["id"]: c["status"] for c in gates.gate_render(good).checks},
                         {"R01": "PASS", "R02": "PASS", "R03": "PASS", "R04": "PASS"})
        bad = dict(good, pdf_pages=19, fill=dict(good["fill"], **{"3": 0.40, "4": 0.50}), links=10)
        got = {c["id"]: c["status"] for c in gates.gate_render(bad).checks}
        self.assertEqual((got["R01"], got["R03"], got["R04"]), ("FAIL", "WARN", "WARN"))

    def test_R06_an_image_that_prints_as_an_empty_box(self):
        good = {"pdf_pages": 20, "overflow_pages": [], "fill": {str(n): 0.8 for n in range(1, 21)}, "links": 120,
                "missing_images": [], "assets_available": ["assets/mock-gbp.png"]}
        self.assertEqual({c["id"]: c["status"] for c in gates.gate_render(good).checks}["R06"], "PASS")
        bad = dict(good, missing_images=[{"page": 1, "src": "assets/cover-shot.png"}])
        c = next(c for c in gates.gate_render(bad).checks if c["id"] == "R06")
        self.assertEqual(c["status"], "FAIL")
        self.assertIn("page 1 prints an empty IMAGE NEEDED box for assets/cover-shot.png", c["msg"])
        self.assertIn("(assets/mock-gbp.png)", c["msg"])

    def test_every_gate_has_a_mutation(self):
        """Keeps the README's claim true: a new gate needs a test here or in GateNegativeTests."""
        import inspect
        import re
        src = inspect.getsource(sys.modules[__name__])
        tested = set(re.findall(r"test_((?:G|R)\d\d)", src)) | set(re.findall(r"\"((?:G|R)\d\d)\"", src))
        defined = set(re.findall(r'R\.add\("((?:G|R)\d\d)"', inspect.getsource(gates)))
        self.assertEqual(sorted(defined - tested), [])


class PrivacyCoversWhatShipsTests(unittest.TestCase):
    """The action register ships as a CSV and as to-dos, and a QR code prints its address."""

    def statuses(self, fn, gid, **kw):
        a = copy.deepcopy(AUDIT)
        fn(a)
        return gate_statuses(a, gid, **kw)

    def test_phone_email_and_key_in_the_action_register(self):
        def add(text):
            return lambda a: a["actions"][0].update(action=a["actions"][0]["action"] + " " + text)
        self.assertIn("FAIL", self.statuses(add("Call 918-555-0142 first."), "G71"))
        self.assertIn("FAIL", self.statuses(add("Write to marisol@gmail.com."), "G70"))
        self.assertIn("FAIL", self.statuses(add("Use key sk-abcdef1234567890."), "G72"))

    def test_qr_address_is_scanned(self):
        def qr(url):
            return lambda a: next(p for p in a["pages"] if p["n"] == 19)["blocks"].append({"type": "qr", "url": url})
        self.assertIn("FAIL", self.statuses(qr("https://x.example/?to=marisol@gmail.com"), "G70"))
        self.assertIn("FAIL", self.statuses(qr("https://x.example/raise-14m"), "G74", do_not_print=["raise-14m"]))

@unittest.skipUnless(have_browser(), "Playwright/Chromium not available")
class RenderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = pathlib.Path(tempfile.mkdtemp())
        cls.pdf = cls.tmp / "demo.pdf"
        cls.rr = render.render(DEMO / "audit.json", DEMO / "ledger.json", cls.pdf)

    def test_exactly_twenty_pages(self):
        self.assertEqual(self.rr["pdf_pages"], 20)

    def test_no_overflow_and_assets_present(self):
        self.assertEqual(self.rr["overflow_pages"], [])
        self.assertEqual(self.rr["missing_assets"], [])

    def test_qr_decodes_to_install_url(self):
        self.assertEqual(self.rr["qr_decoded"], "https://localservicespotlight.com/install/")

    def test_evidence_chips_are_links(self):
        self.assertGreater(self.rr["links"], 100)

    def test_render_gates_pass(self):
        self.assertNotEqual(gates.gate_render(self.rr, "https://localservicespotlight.com/install/").verdict, "HOLD")

    def test_overflow_detail_names_the_tallest_card(self):
        a = copy.deepcopy(AUDIT)
        card = next(p for p in a["pages"] if p["n"] == 2)["blocks"][0]["items"][3]
        card["body"] += " " + " ".join(["In 2025 the crew logged 41 storm jobs in 9 counties."] * 30)
        path = self.tmp / "long.json"
        path.write_text(json.dumps(a))
        rr = render.render(path, DEMO / "ledger.json", self.tmp / "long.pdf")
        self.assertIn(2, rr["overflow_pages"])
        d = rr["overflow_detail"]["2"]
        self.assertGreater(d["cut_words"], 10)
        self.assertTrue(d["tallest"][0].startswith("card 4"), d["tallest"])
        msg = {c["id"]: c for c in gates.gate_render(rr, "u").checks}["R02"]["msg"]
        self.assertIn("page 2 runs", msg)

    def test_pdfcheck_grades_demo(self):
        from factory20 import pdfcheck
        m = pdfcheck.measure(str(self.pdf))
        self.assertEqual(m["pages"], 20)
        self.assertEqual(m["pages_with_3plus_ids"], 20)
        self.assertIn(m["grade"], ("solid", "frontier"))


class CostTests(unittest.TestCase):
    def test_tiers_order_and_bounds(self):
        cfg = cost.load_routing()
        t = {k: cost.audit_cost(k, cfg)["total_usd"] for k in ("lean", "standard", "enterprise")}
        self.assertLess(t["lean"], t["standard"])
        self.assertLess(t["standard"], t["enterprise"])
        self.assertLess(t["standard"], 10)

    def test_reference_run_is_priced_from_measured_tokens(self):
        ref = cost.reference_cost(cost.load_routing())
        self.assertAlmostEqual(ref["cache_read_share"], 0.983)
        self.assertTrue(275 < ref["audit_usd"] < 290, ref)           # audit only
        self.assertTrue(295 < ref["total_usd"] < 310, ref)           # with the website package
        self.assertGreater(ref["audit_usd"] / cost.audit_cost("standard")["total_usd"], 40)

    def test_muse_tier_keeps_the_frontier_slice(self):
        cfg = cost.load_routing()
        self.assertEqual(cost.audit_cost("muse", cfg)["frontier_usd"], cost.audit_cost("standard", cfg)["frontier_usd"])

    def test_haiku_long_context_tier(self):
        cfg = cost.load_routing()
        self.assertEqual(cost.price(cfg, "claude-haiku-5-5", 50_000)["in"], 0.10)
        self.assertEqual(cost.price(cfg, "claude-haiku-5-5", 150_000)["in"], 0.50)


class RouterTests(unittest.TestCase):
    def test_safe_model_climbs_past_flagged_models(self):
        cfg = cost.load_routing()
        self.assertEqual(router.safe_model(cfg, "or:deepseek/deepseek-v4.1-flash", False), "or:deepseek/deepseek-v4.1-flash")
        self.assertEqual(router.safe_model(cfg, "or:deepseek/deepseek-v4.1-flash", True), "claude-haiku-5-5")
        # a one-key OpenRouter tier climbs its own ladder, so the safe model is on the same key
        self.assertEqual(router.safe_model(cfg, "or:deepseek/deepseek-v4.1-flash", True, "openrouter-lean"),
                         "or:anthropic/claude-haiku-5.5")

    def test_extract_json(self):
        self.assertEqual(router.extract_json('x ```json\n{"a": 1}\n``` y'), {"a": 1})
        self.assertEqual(router.extract_json('{"b": 2}'), {"b": 2})

    def _run(self, replies, check):
        calls = []

        def fake(stage, model, system, user):
            calls.append(model)
            return replies[min(len(calls) - 1, len(replies) - 1)]
        with tempfile.TemporaryDirectory() as d:
            res = router.run_stage("pages", "user", "lean", pathlib.Path(d), check=check, fake=fake)
            log = json.loads((pathlib.Path(d) / "run.json").read_text())
        return res, calls, log

    def test_accepts_first_valid_reply(self):
        res, calls, log = self._run(['{"ok": true}'], lambda o: [])
        self.assertTrue(res["ok"])
        self.assertEqual(len(calls), 1)

    def test_retries_with_feedback_then_escalates_one_rung(self):
        res, calls, log = self._run(['{"ok": false}'], lambda o: [] if o.get("ok") else ["not ok"])
        self.assertFalse(res["ok"])
        self.assertEqual(calls[:2], ["or:deepseek/deepseek-v4.1-flash", "or:deepseek/deepseek-v4.1-flash"])
        self.assertEqual(calls[2], "claude-haiku-5-5")
        self.assertEqual(len(set(calls)), 2)  # exactly one escalation
        self.assertTrue(all(a["problems"] for a in log["attempts"]))

    def test_manual_provider_writes_prompt_and_waits(self):
        with tempfile.TemporaryDirectory() as d:
            d = pathlib.Path(d)
            with self.assertRaises(router.Pending):
                router.run_stage("pages", "user", "muse", d, check=lambda o: [])
            [asked] = (d / "prompts").glob("pages-*.md")
            (d / "outputs" / f"{asked.stem}.json").write_text('{"pages": []}')
            self.assertTrue(router.run_stage("pages", "user", "muse", d, check=lambda o: [])["ok"])


class BasecampTests(unittest.TestCase):
    def test_every_action_becomes_a_todo_with_a_brief(self):
        payload = basecamp.todos(AUDIT, LEDGER)
        self.assertEqual(len(payload["todos"]), len(AUDIT["actions"]))
        a8 = next(t for t in payload["todos"] if t["id"] == "A8")
        self.assertEqual(a8["executor"], "HUMAN")
        a1 = next(t for t in payload["todos"] if t["id"] == "A1")
        self.assertIn("Done when", a1["description"])
        self.assertIn("Agent brief", a1["description"])
        self.assertIn("A test lead arrives", a1["description"])
        self.assertGreaterEqual(payload["counts"]["AGENT"] + payload["counts"]["AGENT_AFTER_APPROVAL"], 12)

    def test_heuristic_executor(self):
        self.assertEqual(basecamp.executor({"action": "Record four short videos", "human_gate": "x"}), "HUMAN")
        self.assertEqual(basecamp.executor({"action": "Add schema markup", "human_gate": "none"}), "AGENT")
        # "None for schema; X approves" names a gate, so it is not an ungated agent task
        self.assertEqual(basecamp.executor({"action": "Add schema markup",
                                            "human_gate": "None for schema; Marisol updates LinkedIn"}), "AGENT_AFTER_APPROVAL")

    def test_every_agent_todo_names_a_running_agent(self):
        payload = basecamp.todos(AUDIT, LEDGER)
        self.assertEqual(payload["unassigned"], [])
        a1 = next(t for t in payload["todos"] if t["id"] == "A1")
        self.assertEqual(a1["agent"], "Claude Fleet")
        self.assertIn("Runs it:", a1["description"])
        bare = basecamp.todos(AUDIT, LEDGER, agents={"functions": {}, "default_agent": "", "chaser": ""})
        self.assertIn("A1", bare["unassigned"])


class ExamBoxTests(unittest.TestCase):
    """The printed exam box says what score.compute says, with no number it withholds."""

    def box(self, mutate):
        a = copy.deepcopy(AUDIT)
        mutate(a)
        html, _ = render.build_html(render.expand(a, LEDGER), LEDGER, DEMO)
        start = html.index('class="examtot"')
        return html[start:html.index("</div></div>", start)]

    def test_identity_hold_prints_no_score(self):
        box = self.box(lambda a: a["meta"]["identity"].update(status="HOLD"))
        self.assertIn("no score", box)
        self.assertNotIn("/100", box)
        self.assertIn("NO NUMBER", box)

    def test_an_unknown_row_prints_what_was_checked(self):
        box = self.box(lambda a: a["exams"]["brand_authority"]["rows"][6].update(score="UNKNOWN"))
        self.assertIn("of 90 checked", box)
        self.assertNotIn("/100", box)
        self.assertIn("INCOMPLETE", box)

    def test_a_complete_exam_prints_its_score_out_of_100(self):
        box = self.box(lambda a: None)
        self.assertIn("/100", box)


class LongContextPriceTests(unittest.TestCase):
    """Haiku 5.5 costs five times more per token past 100k prompt tokens; every figure must know."""

    def setUp(self):
        self.cfg = cost.load_routing()

    def test_the_tier_starts_at_its_threshold(self):
        self.assertEqual(cost.price(self.cfg, "claude-haiku-5-5", 99_999)["in"], 0.10)
        self.assertEqual(cost.price(self.cfg, "claude-haiku-5-5", 100_000)["in"], 0.50)
        self.assertEqual(cost.price(self.cfg, "or:anthropic/claude-haiku-5.5", 100_000)["cache_write"], 0.625)

    def test_logged_cost_uses_the_tier_the_call_reached(self):
        self.assertAlmostEqual(router.usd(self.cfg, "claude-haiku-5-5", {"in": 120_000, "out": 0}), 0.06)
        self.assertAlmostEqual(router.usd(self.cfg, "claude-haiku-5-5", {"in": 50_000, "out": 0}), 0.005)

    def test_worst_case_covers_a_long_prompt_at_the_long_rate(self):
        user = "x" * 360_000                                   # 360k bytes: up to 360k tokens
        worst = router.worst_case_usd(self.cfg, "claude-haiku-5-5", "card", user, 16_000)
        at_long_rate = (360_004 * 0.625 + 16_000 * 2.50) / 1e6    # the cache-write ceiling of the long tier
        self.assertGreaterEqual(worst, at_long_rate)

    def test_the_token_bound_counts_bytes_not_characters(self):
        self.assertGreaterEqual(router.prompt_token_bound("", "\u2014" * 1000), 3000)


class PipelineTests(unittest.TestCase):
    def test_end_to_end_with_fake_models(self):
        with tempfile.TemporaryDirectory() as d:
            d = pathlib.Path(d)
            shutil.copy(DEMO / "ledger.json", d / "ledger.json")
            shutil.copytree(DEMO / "assets", d / "assets")
            m = AUDIT["meta"]
            brief = {k: m[k] for k in ("subject", "subject_type", "title", "date", "plan_start", "prepared_for",
                                       "prepared_by", "confidentiality", "palette", "install_url")}
            (d / "brief.json").write_text(json.dumps(brief))
            res = pipeline.run(d, "standard", fake=fake_from_fixture(str(DEMO / "audit.json")), render_pdf=False)
            self.assertEqual(res["verdict"], "READY", res)
            self.assertEqual(res["gate"], "FIX")                 # only G81: the synthetic demo has no real face
            self.assertEqual(res["fix_rounds"], 0)               # a photo is not the writer's to fix
            self.assertEqual(res["review"], "READY")
            log = json.loads((d / "run.json").read_text())
            models = {a["stage"]: a["model"] for a in log["attempts"]}
            self.assertEqual(models["synthesis"], "claude-opus-5-5")
            self.assertEqual(models["pages"], "claude-sonnet-5-5")
            self.assertEqual(models["review"], "claude-opus-5-5")

    def _run_dir(self, d, brief_extra=None):
        shutil.copy(DEMO / "ledger.json", d / "ledger.json")
        shutil.copytree(DEMO / "assets", d / "assets")
        m = AUDIT["meta"]
        brief = {k: m[k] for k in ("subject", "subject_type", "title", "date", "plan_start", "prepared_for",
                                   "prepared_by", "confidentiality", "palette", "install_url")}
        brief.update(brief_extra or {})
        (d / "brief.json").write_text(json.dumps(brief))

    def test_gate_failure_gets_a_fix_round(self):
        from factory20.testing import split_fixture
        with tempfile.TemporaryDirectory() as d:
            d = pathlib.Path(d)
            self._run_dir(d)
            outs = split_fixture(AUDIT)
            broken = copy.deepcopy(outs["pages"])
            p12 = next(p for p in broken["pages"] if p["n"] == 12)
            p12["blocks"] = [b for b in p12["blocks"] if b["type"] not in M.VISUAL_BLOCKS]   # G40 fails
            for name in ("identity", "score", "synthesis", "actions"):
                (d / f"{name}.json").write_text(json.dumps(outs[name]))
            (d / "pages.json").write_text(json.dumps(broken))
            good12 = next(p for p in outs["pages"]["pages"] if p["n"] == 12)
            base = fake_from_fixture(str(DEMO / "audit.json"))

            def fake(stage, model, system, user):
                if stage == "fix":
                    self.assertIn("G40", user)                       # the writer is told exactly what failed
                    return json.dumps({"pages": [good12]})
                return base(stage, model, system, user)
            res = pipeline.run(d, "standard", fake=fake, render_pdf=False)
            self.assertEqual(res["fix_rounds"], 1, res)
            self.assertEqual(res["verdict"], "READY", res)

    def test_a_warning_the_writer_cannot_clear_costs_one_round_not_three(self):
        """Most cited rows without a URL is a ledger problem; rewriting pages cannot fix it, so the
        loop must stop once a round changes nothing rather than buy two more rounds."""
        with tempfile.TemporaryDirectory() as d:
            d = pathlib.Path(d)
            self._run_dir(d)
            data = json.loads((DEMO / "ledger.json").read_text())
            for row in data["items"][:45]:
                row["source_url"] = ""
            (d / "ledger.json").write_text(json.dumps(data))
            res = pipeline.run(d, "standard", fake=fake_from_fixture(str(DEMO / "audit.json")), render_pdf=False)
            self.assertEqual(res["fix_rounds"], 1, res)
            self.assertEqual(res["verdict"], "READY", res)
            fixes = [a for a in json.loads((d / "run.json").read_text())["attempts"] if a["stage"] == "fix"]
            self.assertEqual(len(fixes), 1)

    def test_an_item_naming_a_front_page_and_a_later_page_reaches_both_writers(self):
        both = {"from": "gate", "id": "G14", "status": "FAIL", "msg": "pages [2, 7] cite fewer than 3 rows"}
        self.assertEqual((pipeline._front(both), pipeline._back(both)), (True, True))
        front = {"from": "gate", "id": "G24", "status": "WARN", "msg": "page 2 runs long"}
        self.assertEqual((pipeline._front(front), pipeline._back(front)), (True, False))
        back = {"from": "review", "id": "F3", "status": "FAIL", "page": 9, "msg": "p9: a number disagrees"}
        self.assertEqual((pipeline._front(back), pipeline._back(back)), (False, True))
        self.assertEqual(pipeline._pages_named(both), {2, 7})

    def test_apply_fixes_sends_a_mixed_item_to_both_writers(self):
        from factory20.testing import split_fixture
        with tempfile.TemporaryDirectory() as d:
            d = pathlib.Path(d)
            self._run_dir(d)
            for name, obj in split_fixture(AUDIT).items():
                (d / f"{name}.json").write_text(json.dumps(obj))
            seen = {}
            base = fake_from_fixture(str(DEMO / "audit.json"))

            def fake(stage, model, system, user):
                seen[stage] = user
                return json.dumps({"pages": []}) if stage == "fix" else base(stage, model, system, user)
            item = {"from": "gate", "id": "G14", "status": "FAIL", "msg": "pages [2, 7] cite fewer than 3 rows"}
            pipeline._apply_fixes(d, LEDGER, "standard", cost.load_routing(), fake, [item])
            self.assertIn("pages [2, 7]", seen.get("synthesis", ""))
            self.assertIn("pages [2, 7]", seen.get("fix", ""))

    def test_review_finding_triggers_a_fix_and_second_pass(self):
        s1 = {"verdict": "NOT_READY", "findings": [{"id": "R1-01", "severity": "S1", "page": 5, "where": "callout",
              "problem": "Score row 4 is generous.", "fix": "Lower it to 6.", "evidence": ["V-E011"]}],
              "score_adjustments": [], "strongest": ["page 2"]}
        from factory20.testing import READY_REVIEW
        with tempfile.TemporaryDirectory() as d:
            d = pathlib.Path(d)
            self._run_dir(d)
            res = pipeline.run(d, "standard", fake=fake_from_fixture(str(DEMO / "audit.json"), review=[s1, READY_REVIEW]),
                               render_pdf=False)
            self.assertEqual(res["review_passes"], 2, res)
            self.assertEqual(res["verdict"], "READY", res)
            stages = [a["stage"] for a in json.loads((d / "run.json").read_text())["attempts"]]
            self.assertIn("fix", stages)

    def test_serious_finding_on_the_last_pass_holds(self):
        s1 = {"verdict": "NOT_READY", "findings": [{"id": "R1-01", "severity": "S0", "page": 4, "where": "graph",
              "problem": "A namesake is used as proof.", "fix": "Remove it.", "evidence": ["V-A01"]}],
              "score_adjustments": [], "strongest": []}
        with tempfile.TemporaryDirectory() as d:
            d = pathlib.Path(d)
            self._run_dir(d)
            res = pipeline.run(d, "lean", fake=fake_from_fixture(str(DEMO / "audit.json"), review=s1), render_pdf=False)
            self.assertEqual(res["verdict"], "HOLD", res)

    def test_confidential_brief_never_reaches_a_flagged_model(self):
        with tempfile.TemporaryDirectory() as d:
            d = pathlib.Path(d)
            self._run_dir(d, {"do_not_print": ["$14M valuation"]})
            pipeline.run(d, "lean", fake=fake_from_fixture(str(DEMO / "audit.json")), render_pdf=False, review=False)
            models = {a["model"] for a in json.loads((d / "run.json").read_text())["attempts"]}
            self.assertFalse(any("deepseek" in m for m in models), models)


class PlanAndChipTests(unittest.TestCase):
    """2026-12-23 (Kyle Roof v3): finished actions drew bars, a 7-day test drew a month-long bar,
    evidence chips broke at the hyphen, and quadrant labels could not be moved off the divider."""

    def _ctx(self, actions, start="2027-01-04"):
        a = copy.deepcopy(AUDIT)
        a["meta"]["plan_start"] = start
        a["actions"] = actions
        return render.Ctx(a, LEDGER, DEMO)

    def _act(self, i, due, **kw):
        return dict({"id": i, "action": "x", "function": "Web", "due": due, "window": "60", "executor": "AGENT_AFTER_APPROVAL",
                     "state": "PROPOSED"}, **kw)

    def test_finished_actions_are_not_bars(self):
        ids = [p["id"] for p in self._ctx([self._act("A1", "2026-11-14", state="COMPLETE"),
                                           self._act("A2", "2026-11-12", state="VERIFIED"),
                                           self._act("A3", "2027-02-01")]).plan_items()]
        self.assertEqual(ids, ["A3"])

    def test_explicit_start_beats_the_window_bucket(self):
        it = self._ctx([self._act("A20", "2027-03-06", start="2027-02-27")]).plan_items()[0]
        self.assertEqual((it["start"], it["end"]), (54, 61))
        it = self._ctx([self._act("A20", "2027-03-06")]).plan_items()[0]
        self.assertEqual(it["start"], 30)

    def test_start_after_due_is_clamped(self):
        it = self._ctx([self._act("A9", "2027-01-20", start="2027-03-01")]).plan_items()[0]
        self.assertLessEqual(it["start"], it["due"])

    def test_chips_never_wrap(self):
        self.assertRegex(render.CSS, r"\.ev, \.act \{[^}]*white-space: nowrap")

    def test_matrix_label_side_override(self):
        from factory20 import components as C
        b = {"type": "matrix", "span": 6, "quadrants": ["A", "B", "C", "D"],
             "points": [{"label": "Left label", "x": 0.3, "y": 0.5, "side": "left"},
                        {"label": "Auto label", "x": 0.3, "y": 0.4}]}
        svg = C.matrix(b, self._ctx([]))
        self.assertIn('text-anchor="end">Left label', svg)
        self.assertIn('text-anchor="start">Auto label', svg)


class SchemaTests(unittest.TestCase):
    @unittest.skipUnless(importlib.util.find_spec("jsonschema"), "jsonschema not installed")
    def test_demo_matches_schema(self):
        import jsonschema
        schema = json.loads((ROOT / "schema" / "audit.schema.json").read_text())
        jsonschema.validate(AUDIT, schema)


if __name__ == "__main__":
    unittest.main()
