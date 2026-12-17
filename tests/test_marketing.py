import json, os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from marketing_local.core import analyze, chart_svg, demo_campaigns, efficiency_score, status
from marketing_local.web import PAGE

class TestMarketing(unittest.TestCase):
    def test_demo(self):
        s = analyze(demo_campaigns())
        self.assertEqual(s["count"], 6)
        self.assertEqual(s["total_spent"], 15300)
        self.assertEqual(s["total_leads"], 2450)
        self.assertEqual(s["best"], s["ranking"][0]["campaign"])
        self.assertGreater(s["ranking"][0]["score"], s["ranking"][-1]["score"])
        self.assertEqual(len(s["channels"]), 6)

    def test_indicators(self):
        c = analyze(demo_campaigns())["ranking"]
        centro = [x for x in c if x["campaign"] == "Centro Lunch Promo"][0]
        self.assertEqual(centro["cpl"], 5.0)
        self.assertEqual(centro["conversion_pct"], 20.0)
        self.assertEqual(centro["roi_pct"], 200.0)
        self.assertEqual(centro["status"], "star")

    def test_status_and_score(self):
        self.assertEqual(status(150, 15), "star")
        self.assertEqual(status(-10, 5), "pause")
        self.assertEqual(status(10, 5), "watch")
        self.assertEqual(status(60, 5), "steady")
        self.assertEqual(efficiency_score(0, 0, 50), 40.0)
        self.assertLessEqual(efficiency_score(1000, 100, 50), 100.0)

    def test_errors(self):
        with self.assertRaises(ValueError):
            analyze([])
        bad = demo_campaigns(); bad[0] = dict(bad[0], sales=99999)
        with self.assertRaises(ValueError):
            analyze(bad)
        bad = demo_campaigns(); bad[0] = dict(bad[0], budget=0)
        with self.assertRaises(ValueError):
            analyze(bad)

    def test_example_and_chart(self):
        path = os.path.join(os.path.dirname(__file__), "..", "exemplo", "campanhas.json")
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        self.assertEqual(analyze(data["campaigns"])["count"], 6)
        self.assertEqual(chart_svg(demo_campaigns()), chart_svg(demo_campaigns()))
        self.assertIn("Centro Lunch Promo", chart_svg(demo_campaigns()))

    def test_trilingual_page(self):
        for needle in ['"en":{', '"pt":{', '"es":{', "localStorage", "ara1290-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"', '||"en"']:
            self.assertIn(needle, PAGE)
        for key in ["title", "subtitle", "map", "analyze", "limits", "roi", "star"]:
            self.assertEqual(PAGE.count(f'"{key}":"'), 3, key)

    def test_readmes_trilingual(self):
        root = os.path.join(os.path.dirname(__file__), "..")
        for fname in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(root, fname), encoding="utf-8") as f:
                txt = f.read()
            for link in ["README.pt-BR.md", "README.es.md", "assets/demo.gif", "127.0.0.1:12900"]:
                self.assertIn(link, txt, f"{fname} missing {link}")

if __name__ == "__main__":
    unittest.main()
