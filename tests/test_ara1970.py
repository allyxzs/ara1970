import json, os, sys, threading, unittest, urllib.request

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "src"))
from andean_notebook.core import plan, DEMO
from andean_notebook.grafico import grafico_svg
from andean_notebook.web import PAGE
from andean_notebook.server import make_server


class CoreTest(unittest.TestCase):
    def test_demo(self):
        r = plan(DEMO)
        self.assertEqual(r["water_ml"], 360.0)
        self.assertEqual(r["cook_min"], 18.8)      # 15 * 1.25 at 2500 m
        self.assertEqual(r["boiling_c"], 91.2)
        self.assertEqual(r["cooked_g"], 560.0)
        self.assertEqual(r["portions"], 3)
        self.assertEqual(r["protein_g"], 28.2)
        self.assertEqual(r["warnings"], ["rinse_saponin", "altitude"])

    def test_tubers_and_soak(self):
        r = plan({"ingredient": "native_potato", "amount_g": 1000,
                  "altitude_m": 0, "soak_hours": 0})
        self.assertEqual(r["water_ml"], 3000.0)
        self.assertEqual(r["cook_min"], 25.0)
        self.assertIn("green_potato", r["warnings"])
        a = plan({"ingredient": "amaranth", "amount_g": 100,
                  "altitude_m": 0, "soak_hours": 0})
        self.assertIn("short_soak", a["warnings"])
        self.assertEqual(a["recommended_soak_hours"], 2)

    def test_warnings(self):
        base = {"amount_g": 200, "altitude_m": 0, "soak_hours": 0}
        self.assertIn("oca_sun", plan({**base, "ingredient": "oca"})["warnings"])
        self.assertIn("mashua_pungent",
                      plan({**base, "ingredient": "mashua"})["warnings"])

    def test_validation(self):
        for bad in ({**DEMO, "ingredient": "rice"}, {**DEMO, "amount_g": 0},
                    {**DEMO, "altitude_m": 6000}, {**DEMO, "soak_hours": 99}):
            with self.assertRaises(ValueError):
                plan(bad)


class PageTest(unittest.TestCase):
    def test_i18n_parity_and_selector(self):
        raw = PAGE.split("var I18N=", 1)[1].split(";\nvar FIELDS", 1)[0]
        i18n = json.loads(raw)
        self.assertEqual(set(i18n), {"en", "pt", "es"})
        keys = set(i18n["en"])
        self.assertEqual(keys, set(i18n["pt"]))
        self.assertEqual(keys, set(i18n["es"]))
        self.assertIn("localStorage", PAGE)
        for lab in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"'):
            self.assertIn(lab, PAGE)

    def test_readmes_link_each_other(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                text = f.read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(other, text)

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("<svg", grafico_svg())


class ServerTest(unittest.TestCase):
    def test_health_demo_and_post(self):
        httpd = make_server(0)
        port = httpd.server_address[1]
        t = threading.Thread(target=httpd.serve_forever, daemon=True)
        t.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                health = json.load(r)
            self.assertEqual(health, {"ok": True, "agente": "ara1970", "porta": port})
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as r:
                self.assertEqual(json.load(r), plan(DEMO))
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/andean",
                data=json.dumps(DEMO).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r:
                self.assertEqual(json.load(r), plan(DEMO))
        finally:
            httpd.shutdown()


if __name__ == "__main__":
    unittest.main()
