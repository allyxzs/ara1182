import json
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from diario_luto.core import DEMO_JSON, analyze, analyze_json, demo, grafico  # noqa: E402
from diario_luto.server import handle  # noqa: E402
from diario_luto.web import PAGE  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestCore(unittest.TestCase):
    def test_demo_kpis(self):
        s = demo()
        self.assertEqual(s["kpis"], ["6", "1550", "2.33", "6"])
        self.assertEqual(s["note_key"], "note_p3")
        self.assertEqual(s["top_tags"][0], {"tag": "home", "count": 3})

    def test_streak_gap_and_prompt(self):
        s = analyze({"entries": [
            {"date": "2026-12-10", "title": "A", "mood": 3, "tags": [], "words": 10},
            {"date": "2026-12-17", "title": "B", "mood": 4, "tags": ["x"], "words": 20}]})
        self.assertEqual(s["streak"], 1)
        self.assertEqual(s["total_words"], 30)

    def test_validation(self):
        for bad in [{}, {"entries": []},
                    {"entries": [{"date": "17/12/2026", "title": "A", "mood": 3}]},
                    {"entries": [{"date": "2026-12-17", "title": "", "mood": 3}]},
                    {"entries": [{"date": "2026-12-17", "title": "A", "mood": 9}]},
                    {"entries": [{"date": "2026-12-17", "title": "A", "mood": 3, "words": -1}]}]:
            with self.assertRaises(ValueError):
                analyze(bad)

    def test_grafico_deterministic(self):
        self.assertEqual(grafico(demo()), grafico(demo()))
        self.assertIn("ARA 1182", grafico(demo()))


class TestEndpoints(unittest.TestCase):
    def test_health_demo_analyze(self):
        status, _, body = handle("GET", "/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body)["porta"], 11820)
        status, _, body = handle("GET", "/api/demo")
        self.assertEqual(json.loads(body)["kpis"], ["6", "1550", "2.33", "6"])
        status, _, _ = handle("POST", "/api/journal", DEMO_JSON.encode())
        self.assertEqual(status, 200)
        status, _, _ = handle("POST", "/api/journal", b"{bad")
        self.assertEqual(status, 400)
        status, _, _ = handle("GET", "/nope")
        self.assertEqual(status, 404)


def i18n_keys(lang):
    start = PAGE.index(lang + ":{") + len(lang) + 2
    seg = PAGE[start:]
    end = seg.find("},")
    if end >= 0:
        seg = seg[:end]
    return sorted(set(re.findall(r'(?:^|,)([a-zA-Z0-9_]+):"', seg)))


class TestTrilingual(unittest.TestCase):
    def test_page_keys_parity_selector_default(self):
        en = i18n_keys("en")
        self.assertGreaterEqual(len(en), 15)
        self.assertEqual(en, i18n_keys("pt"))
        self.assertEqual(en, i18n_keys("es"))
        for needle in ['data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       'localStorage.getItem("ara1182-lang")||"en"',
                       'localStorage.setItem("ara1182-lang"']:
            self.assertIn(needle, PAGE)

    def test_readmes(self):
        with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as fh:
            en = fh.read()
        for needle in ["README.pt-BR.md", "README.es.md", "does not replace", "assets/demo.gif"]:
            self.assertIn(needle, en)
        with open(os.path.join(ROOT, "README.pt-BR.md"), encoding="utf-8") as fh:
            self.assertIn("Não substitui", fh.read())
        with open(os.path.join(ROOT, "README.es.md"), encoding="utf-8") as fh:
            self.assertIn("No sustituye", fh.read())


if __name__ == "__main__":
    unittest.main()
