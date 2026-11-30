import unittest

from exp_mcp.ledger import Entry, load_entries, parse_ledger, search
from exp_mcp.server import ledger_stats, recent_experience, search_experience


class TestParse(unittest.TestCase):
    def test_parse_line(self):
        text = "- 2026-11-29 | EasyExcel deep-read | people leave, line breaks"
        entries = parse_ledger(text)
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0].date, "2026-11-29")
        self.assertEqual(entries[0].source, "EasyExcel deep-read")
        self.assertIn("line breaks", entries[0].experience)

    def test_parse_ignores_non_entries(self):
        text = "# heading\nplain line\n- 2026-11-30 | src | exp"
        entries = parse_ledger(text)
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0].date, "2026-11-30")


class TestBundled(unittest.TestCase):
    def setUp(self):
        self.entries = load_entries()

    def test_four_bundled_entries(self):
        self.assertEqual(len(self.entries), 4)
        # newest first
        self.assertEqual(self.entries[0].date, "2026-11-30")

    def test_all_external(self):
        self.assertTrue(all(e.lineage == "external" for e in self.entries))


class TestSearch(unittest.TestCase):
    def setUp(self):
        self.entries = load_entries()

    def test_keyword_hit(self):
        hits = search(self.entries, "snowflake")
        self.assertEqual(hits, [])  # no snowflake in this ledger
        hits = search(self.entries, "wepy")
        self.assertEqual(len(hits), 2)

    def test_case_insensitive(self):
        self.assertEqual(len(search(self.entries, "WEPY")), 2)

    def test_empty_keyword(self):
        self.assertEqual(search(self.entries, ""), [])

    def test_internal_hidden(self):
        internal = Entry("2026-01-01", "in-house", "secret sauce", "internal", ())
        hits = search(self.entries + [internal], "secret")
        self.assertEqual(hits, [])
        hits = search(self.entries + [internal], "secret", include_internal=True)
        self.assertEqual(len(hits), 1)


class TestTools(unittest.TestCase):
    def test_search_tool(self):
        out = search_experience("EasyExcel")
        self.assertEqual(out["count"], 2)
        self.assertEqual(out["entries"][0]["lineage"], "external")

    def test_recent_tool(self):
        out = recent_experience(limit=3)
        self.assertEqual(out["count"], 3)
        dates = [e["date"] for e in out["entries"]]
        self.assertEqual(dates, sorted(dates, reverse=True))

    def test_stats_tool(self):
        out = ledger_stats()
        self.assertEqual(out["total"], 4)
        self.assertEqual(out["external"], 4)
        self.assertEqual(out["internal"], 0)
        self.assertEqual(out["date_range"], ["2026-11-29", "2026-11-30"])


if __name__ == "__main__":
    unittest.main()
