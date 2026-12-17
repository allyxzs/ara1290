import argparse, json, sys
from .core import analyze, chart_svg, demo_campaigns
from .server import serve

TITLES = {"en": "ARA 1290 — Local Marketing Manager (demo, 2026-12-17)",
          "pt": "ARA 1290 — Gestor de Marketing Local (demo, 2026-12-17)",
          "es": "ARA 1290 — Gestor de Marketing Local (demo, 2026-12-17)"}

def show(s, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    for c in s["ranking"]:
        print(f"- {c['campaign']:<28} score {c['score']:>5.1f} {c['status']:<7} "
              f"{c['channel']:<13} {c['neighborhood']:<13} CPL {c['cpl']:.2f} "
              f"conv {c['conversion_pct']:.1f}% ROI {c['roi_pct']:.0f}%")
    print(f"{s['count']} campaigns · spent {s['total_spent']:.0f} · revenue {s['total_revenue']:.0f} · "
          f"leads {s['total_leads']} · sales {s['total_sales']} · ROI {s['roi_pct']:.0f}% · best {s['best']}")

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1290 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1290")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "campaigns", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(analyze(demo_campaigns()), a.lang); return 0
    if a.cmd == "campaigns":
        if not a.arg:
            print("usage: ara1290 campaigns exemplo/campanhas.json", file=sys.stderr); return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(analyze(data["campaigns"]), a.lang); return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_campaigns()))
        print("wrote", out); return 0
    if a.cmd == "serve":
        serve(); return 0
    return 2
