import tempfile
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from scripts import lucian


class CatalogTests(unittest.TestCase):
    def test_real_rows_only(self):
        rows = lucian.load_catalog()
        self.assertTrue(rows)
        self.assertTrue(all(row["id"].isdigit() for row in rows))
        self.assertIsNone(lucian._find(rows, "id"))

    def test_search_terms(self):
        self.assertEqual(lucian._terms("AI"), lucian._terms("ai"))
        self.assertEqual(lucian._terms("按钮 按键 button") & {"button"}, {"button"})
        self.assertNotIn("agent", lucian._terms("chair"))

    def test_fetch_aliases_once(self):
        with tempfile.TemporaryDirectory() as out, patch.object(
            lucian, "fetch_url", return_value="sample"
        ) as fetch, patch.object(lucian, "_out"):
            lucian.cmd_fetch(SimpleNamespace(ids=["1", "#001", "001"], out=out))
            self.assertEqual(fetch.call_count, 2)  # component + tokens.css
