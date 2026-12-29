"""Offline regression tests. Run with python3 -m unittest."""
import re
import unittest
from copy import deepcopy

import build
import render


class TimelineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.platforms, cls.catalog, cls.redirects, cls.usage = build.load()
        cls.document = render.page(cls.platforms, cls.catalog, cls.redirects)

    def test_one_marker_and_one_source_block_per_card(self):
        ids = re.findall(r'<article id="([^"]+)"', self.document)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertCountEqual(ids, re.findall(r' data-ref="([^"]+)"', self.document))
        self.assertCountEqual(ids, re.findall(r' id="cite-([^"]+)"', self.document))
        self.assertEqual(len(self.platforms), self.document.count('<details class="reading">'))
        controls = [c for p in self.platforms.values() for c in p["controls"]]
        targets = [c["current"]["id"] for c in controls for e in c["history"]]
        self.assertCountEqual(targets, re.findall(r' data-now="([^"]+)"', self.document))
        self.assertEqual(self.document.count(' data-question="'), 4 * len(controls))
        self.assertNotIn("{{", self.document)

    def test_scroll_controls_target_their_own_chart(self):
        for key in self.platforms:
            with self.subTest(platform=key):
                self.assertEqual(self.document.count(f'id="full-{key}"'), 1)
                self.assertEqual(self.document.count(f'id="range-{key}"'), 1)
                for action in ("prev", "next", "more"):
                    self.assertRegex(self.document, rf'<button [^>]*id="{action}-{key}" '
                                                    rf'[^>]*aria-controls="full-{key}"')

    def test_rebuild_is_deterministic(self):
        self.assertEqual(self.document, render.page(self.platforms, self.catalog, self.redirects))

    def test_readme_links_to_current_answers(self):
        readme = (build.ROOT / "README.md").read_text(encoding="utf-8")
        platforms = re.findall(r"\]\(reference/([a-z]+)\.md\)", readme)
        self.assertCountEqual(platforms, self.platforms)
        questions = re.findall(r"\]\(reference/([a-z]+)\.md#([a-z0-9-]+)\)", readme)
        self.assertTrue(questions)
        for key, ref in questions:
            with self.subTest(card=ref):
                current = {row["current"]["id"] for row in self.platforms[key]["controls"]}
                self.assertIn(ref, current)
                self.assertIn(f'<article id="{ref}"', self.document)

    def test_references_preserve_card_ids_answers_and_sources(self):
        for key, p in self.platforms.items():
            with self.subTest(platform=key):
                doc = render.reference(key, p, self.catalog)
                anchors = re.findall(r'<a name="([^"]+)"></a>', doc)
                self.assertEqual(anchors, [c["current"]["id"] for c in p["controls"]])
                for row, section in zip(p["controls"], doc.split('<a name="')[1:]):
                    card = row["current"]
                    self.assertIn(max(p["reviewed"], card.get("checked", "")), section)
                    for field, question in render.QUESTIONS:
                        self.assertIn(f'**{question}** {render.markdown(card[field])}', section)
                    for entry in card["sources"]:
                        self.assertIn(self.catalog[build.citation_id(entry)]["url"], section)
                    for answer in card.get("plans", {}).values():
                        self.assertIn(render.markdown(answer), section)

    def test_new_period_preserves_existing_links(self):
        key = next(iter(self.platforms))
        p = deepcopy(self.platforms[key])
        row = p["controls"][0]
        current = row["current"]
        p["reviewed"] = "2099-12-31"
        p["periods"]["2099-11"] = {"release": "Test", "context": "New release"}
        row["history"].append({
            "id": key + "-new-release", "when": "2099-11",
            "kind": "Available", "effect": "info", "note": "Offline test",
            "what": "Text with <tags> & punctuation", "verify": "Check visibility.",
            "sources": current["sources"],
        })
        build.validate_platform(key, p, self.catalog, {})
        page = render.page({key: p}, self.catalog, {})
        self.assertIn('id="' + current["id"] + '"', page)
        self.assertIn("Current · December 2099", page)
        self.assertIn("Nov 2099", page)
        self.assertIn("&lt;tags&gt; &amp; punctuation", page)

    def test_moved_source_updates_all_citations(self):
        catalog = deepcopy(self.catalog)
        ref = next(ref for refs in self.usage.values() for ref, hits in refs.items() if len(hits) > 1)
        catalog[ref]["url"] = "https://example.invalid/updated-test-location"
        document = render.page(self.platforms, catalog, self.redirects)
        expected = sum(len(refs.get(ref, [])) for refs in self.usage.values())
        self.assertEqual(document.count(catalog[ref]["url"]), expected)

    def test_review_queue(self):
        key = next(iter(self.platforms))
        p = deepcopy(self.platforms[key])
        first, second = [c["current"] for c in p["controls"][:2]]
        first["recheck"], second["recheck"] = "2099-12", "2000-01"
        build.validate_platform(key, p, self.catalog, {})
        lines = list(build.review_queue({key: p}))
        self.assertIn(second["id"], lines[1])
        self.assertIn(first["id"], lines[2])
        self.assertIn(p["reviewed"], lines[-1])
        self.assertEqual(render.panel(key, p, self.catalog),
                         render.panel(key, self.platforms[key], self.catalog))

    def test_invalid_edits(self):
        key = next(key for key, p in self.platforms.items()
                   if len(p["controls"]) > 1 and p["controls"][0]["history"])
        for name, change in [
            ("unknown source", lambda p: p[0]["current"].update(sources=["missing-source-test"])),
            ("missing", lambda p: p[0]["current"].pop("revoke")),
            ("duplicate ID", lambda p: p[1]["current"].update(id=p[0]["current"]["id"])),
            ("recheck", lambda p: p[0]["current"].update(recheck="2027-13")),
            ("recheck", lambda p: p[0]["current"].update(recheck="2027")),
            ("invalid effect", lambda p: p[0]["current"].update(effect="urgent")),
            ("missing period", lambda p: p[0]["history"][0].update(when="wrong-date")),
        ]:
            with self.subTest(problem=name):
                p = deepcopy(self.platforms[key])
                change(p["controls"])
                with self.assertRaisesRegex(ValueError, name):
                    build.validate_platform(key, p, self.catalog, {})


if __name__ == "__main__":
    unittest.main()
