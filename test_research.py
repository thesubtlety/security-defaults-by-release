"""Offline checks for the research and publication boundary. No API credentials required."""
import shutil
import tempfile
import unittest
from copy import deepcopy
from datetime import date
from pathlib import Path
from unittest.mock import Mock, patch

import build
import render
from research import changes, publish, review
from research.api import Research

DAY = "2099-02-10"
URL = "https://support.apple.com/example-review-fixture"
QUOTE = "The test feature is on for new installations only."
DOC = {"url": URL, "text": QUOTE, "title": "Test feature"}
SOURCE = {"title": DOC["title"], "url": URL}


def fixture():
    return {
        "platform": "mac", "control": "mac-example-current", "new": {"name": "Example", "subtitle": "Test only"},
        "summary": "Test default on new installations", "sources": [SOURCE.copy()],
        "current": {"kind": "Default on", "effect": "gain", "scope": "New installations only",
                    "note": "New installations", "what": QUOTE, "change": "Upgraded systems retain their choice.",
                    "revoke": "The system setting survives sign-out.", "verify": "Inspect the setting."},
        "period": {"release": "Test", "context": "Fixture"},
        "milestone": {"id": "mac-example-first", "when": "2099-02", "kind": "Default on",
                      "note": "Test feature", "what": QUOTE, "verify": "Check the setting.", "effect": "gain"},
    }


def simulated(decision="high", quote=QUOTE):
    api = Mock()
    api.search.return_value = [DOC]
    api.read.return_value = [DOC]
    draft = fixture()
    del draft["platform"]
    draft["sources"] = [{"doc": 0, "title": DOC["title"], "quote": quote}]
    api.ask.side_effect = [
        {"leads": [{"control": "new", "topic": "Example default", "url": URL}]},
        draft, {"decision": decision, "reason": "Fixture evidence review."}]
    return api


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.p, self.catalog, self.redirects, _ = build.load()
        self.platform = self.p["mac"]

    def test_registry_and_watch_pages(self):
        self.assertEqual(self.p.keys(), changes.REGISTRY.keys())
        self.assertEqual(changes.REGISTRY["mac"]["watch"],
                         ["https://eclecticlight.co/", "https://eclecticlight.co/system-updates/"])
        self.assertIn("https://www.thurrott.com/category/microsoft", changes.REGISTRY["win"]["watch"])

    def test_full_review_and_replay(self):
        api = simulated()
        clean = deepcopy(self.p)
        for c in clean["mac"]["controls"]:
            c["current"].pop("recheck", None)
        with patch.object(build, "load", return_value=(clean, self.catalog.copy(), self.redirects, {})):
            accepted = review.run(api, date.fromisoformat(DAY), False, ["mac"], [])
        self.assertEqual(accepted, [fixture()])
        self.assertTrue(api.ask.call_args.kwargs["deep"])
        self.assertFalse(api.ask.call_args_list[0].args[2])
        self.assertEqual(api.read.call_args_list[0].args[0][:2], changes.REGISTRY["mac"]["watch"])
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d) / "data"
            shutil.copytree(build.DATA, folder)
            changes.save(accepted, DAY, folder)
            platforms, catalog, redirects, _ = build.load(folder)
            self.assertEqual(redirects, self.redirects)
            self.assertEqual(platforms["win"], self.p["win"])
            mac = platforms["mac"]
            self.assertEqual(mac["reviewed"], self.platform["reviewed"])
            self.assertEqual(mac["controls"][-1]["current"]["checked"], DAY)
            self.assertEqual(sum(v["url"] == URL for v in catalog.values()), 1)
            page = render.page({"mac": mac}, catalog, {})
            self.assertIn("Current · February 2099", page)
            self.assertIn("Latest check 10 Feb 2099", page)
            self.assertIn("mac-example-first", page)
            # A later verified date on one row cannot authorize a different row.
            mac["controls"][-1]["current"].pop("checked")
            mac["controls"][0]["current"]["checked"] = DAY
            with self.assertRaisesRegex(ValueError, "later than review"):
                build.validate_platform("mac", mac, catalog, {})

    def test_hold_and_invented_quote(self):
        for api in (simulated("hold"), simulated(quote="This excerpt never appeared in the source.")):
            with self.subTest(api=api):
                p = deepcopy(self.p)
                for c in p["mac"]["controls"]:
                    c["current"].pop("recheck", None)
                before = deepcopy(p)
                notes = []
                with patch.object(build, "load", return_value=(p, self.catalog.copy(), self.redirects, {})):
                    self.assertFalse(review.run(api, date.fromisoformat(DAY), True, ["mac"], notes))
                self.assertEqual(p, before)
                self.assertIn("Held", notes[-1])

    def test_due_even_without_discovery(self):
        api = Mock()
        api.search.return_value = api.read.return_value = []
        first = self.platform["controls"][0]["current"]
        first["recheck"] = "2001-01"
        leads = review.leads(api, "mac", self.platform, self.catalog, date(2001, 2, 1), False, [])
        self.assertIn(first["id"], [x["control"] for x in leads])
        api.ask.assert_not_called()

    def test_correction_preserves_history_and_sources(self):
        row = self.platform["controls"][0]
        old = deepcopy(row)
        change = {"platform": "mac", "control": row["current"]["id"], "current": {"what": QUOTE},
                  "summary": "Correct test coverage", "sources": [SOURCE]}
        changes.apply(self.p, self.catalog, self.redirects, change, DAY)
        self.assertEqual(row["history"], old["history"])
        self.assertEqual(row["current"]["id"], old["current"]["id"])
        self.assertEqual(row["current"]["sources"][:-1], old["current"]["sources"])

    def test_unsafe_changes(self):
        for extra in ({"current": {"id": "mac-replaced"}}, {"platform": "../../outside"},
                      {"path": "ui/page.html"}, {"current": {"what": "<script>"}},
                      {"summary": "two\nlines"}, {"current": {"checked": "2100-01-01"}},
                      {"milestone": dict(fixture()["milestone"], when="2100")}, {"sources": []}):
            with self.subTest(extra=extra), self.assertRaises((ValueError, KeyError)):
                changes.apply(deepcopy(self.p), self.catalog.copy(), self.redirects, {**fixture(), **extra}, DAY)
        for url in ("http://support.apple.com/x", "https://developer.apple.com.evil.example/x",
                    "https://support.apple.com@evil.example/x", "https://eclecticlight.co/system-updates/"):
            self.assertFalse(changes.vendor("mac", url))
        self.assertFalse(changes.vendor("win", "https://learn.microsoft.com/en-us/answers/questions/test"))

    def test_live_evidence_rejects_cached_or_failed_page(self):
        api = Research.__new__(Research)
        data = {"results": [DOC], "statuses": [{"id": URL, "status": "success", "source": "cached"}]}
        api.exa = Mock(return_value=data)
        self.assertFalse(api.read([URL], live=True))
        self.assertTrue(api.read([URL]))
        data["statuses"][0]["source"] = "crawled"
        self.assertTrue(api.read([URL], live=True))
        data["statuses"][0]["status"] = "error"
        self.assertFalse(api.read([URL], live=True))

    @patch.dict("os.environ", {"EXA_API_KEY": "search", "OPENROUTER_API_KEY": "test", "OPENROUTER_MODEL": ""})
    def test_openrouter_for_all_review_depths(self):
        api = Research()
        api.post = Mock(return_value={"usage": {"total_tokens": 20, "cost": 0.012}, "choices": [
            {"finish_reason": "stop", "message": {"content": '{"leads":[]}'}}]})
        for deep, effort in [(False, "low"), (True, "high")]:
            self.assertEqual(api.ask("test", {}, deep), {"leads": []})
            url, headers, body = api.post.call_args.args
            self.assertEqual(url, "https://openrouter.ai/api/v1/chat/completions")
            self.assertEqual(headers, {"Authorization": "Bearer test"})
            self.assertEqual(body["model"], "moonshotai/kimi-k3.1-pro")
            self.assertEqual(body["reasoning"], {"effort": effort})
            self.assertEqual(body["response_format"], {"type": "json_object"})
            self.assertEqual([m["role"] for m in body["messages"]], ["system", "user"])
        self.assertEqual(api.tokens, 40)
        self.assertAlmostEqual(api.router_cost, 0.024)
        with patch.dict("os.environ", {"OPENROUTER_MODEL": " example/test-override "}):
            other = Research()
            other.post = api.post
            for deep in [True, False]:
                other.ask("test", {}, deep)
                self.assertEqual(other.post.call_args.args[2]["model"], "example/test-override")

    @patch.dict("os.environ", {"EXA_API_KEY": "search", "OPENROUTER_API_KEY": "test"})
    def test_openrouter_incomplete_or_invalid_decisions_fail_closed(self):
        api = Research()
        for reason, content in [("length", '{"decision":"high"}'), ("stop", None),
                                ("stop", '[]'), ("stop", '{"decision":"hold","decision":"high"}')]:
            api.post = Mock(return_value={"choices": [
                {"finish_reason": reason, "message": {"content": content}}]})
            with self.subTest(reason=reason, content=content), self.assertRaises(ValueError):
                api.ask("verify", {}, deep=True)
        api.post.return_value = {"error": {"message": "provider failed"}, "choices": []}
        with self.assertRaisesRegex(ValueError, "OpenRouter"):
            api.ask("verify", {}, deep=True)
        self.assertEqual(api.missing_costs, 5)

    def test_pr_summary_capped(self):
        body = publish.description([fixture()] * 7, "https://example.invalid/run")
        self.assertEqual(body.count("Test default"), 5)
        self.assertIn("2 more", body)
        self.assertNotIn(QUOTE, body)
