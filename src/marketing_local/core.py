"""Core of ARA 1290 Local Marketing Manager: campaign indicators by
neighborhood and channel (CPL, CAC, conversion, ROI, efficiency score)."""

def _round(v, nd=2):
    return round(float(v), nd)

def status(roi_pct, conversion_pct):
    if roi_pct >= 100 and conversion_pct >= 10:
        return "star"
    if roi_pct < 0:
        return "pause"
    if roi_pct < 30:
        return "watch"
    return "steady"

def efficiency_score(roi_pct, conversion_pct, budget_use_pct):
    raw = 40 + roi_pct / 6 + conversion_pct * 0.9 - max(0.0, budget_use_pct - 90)
    return _round(max(0.0, min(100.0, raw)), 1)

def analyze(campaigns):
    if not campaigns:
        raise ValueError("no campaigns")
    ranking = []
    for c in campaigns:
        name = str(c.get("campaign", "")).strip()
        if not name:
            raise ValueError("campaign without name")
        budget = float(c["budget"]); spent = float(c["spent"])
        reach = int(c.get("reach", 0)); leads = int(c["leads"])
        sales = int(c["sales"]); revenue = float(c["revenue"])
        if budget <= 0:
            raise ValueError(f"budget must be > 0 in {name}")
        if min(spent, revenue) < 0 or min(reach, leads, sales) < 0:
            raise ValueError(f"negative value in {name}")
        if sales > leads:
            raise ValueError(f"sales cannot exceed leads in {name}")
        conversion = _round(sales / leads * 100, 1) if leads else 0.0
        roi = _round((revenue - spent) / spent * 100, 1) if spent else 0.0
        budget_use = _round(spent / budget * 100, 1)
        ranking.append({
            "campaign": name,
            "channel": str(c.get("channel", "other")),
            "neighborhood": str(c.get("neighborhood", "-")),
            "budget": budget, "spent": spent, "reach": reach,
            "leads": leads, "sales": sales, "revenue": revenue,
            "cpl": _round(spent / leads) if leads else 0.0,
            "cac": _round(spent / sales) if sales else 0.0,
            "conversion_pct": conversion,
            "roi_pct": roi,
            "budget_use_pct": budget_use,
            "score": efficiency_score(roi, conversion, budget_use),
            "status": status(roi, conversion),
        })
    ranking.sort(key=lambda x: -x["score"])
    channels = {}
    for c in ranking:
        ch = channels.setdefault(c["channel"], {"channel": c["channel"], "campaigns": 0,
            "spent": 0.0, "leads": 0, "sales": 0, "revenue": 0.0})
        ch["campaigns"] += 1; ch["spent"] += c["spent"]; ch["leads"] += c["leads"]
        ch["sales"] += c["sales"]; ch["revenue"] += c["revenue"]
    channel_list = []
    for ch in channels.values():
        ch["spent"] = _round(ch["spent"]); ch["revenue"] = _round(ch["revenue"])
        ch["roi_pct"] = _round((ch["revenue"] - ch["spent"]) / ch["spent"] * 100, 1) if ch["spent"] else 0.0
        channel_list.append(ch)
    channel_list.sort(key=lambda x: -x["spent"])
    total_spent = _round(sum(c["spent"] for c in ranking))
    total_revenue = _round(sum(c["revenue"] for c in ranking))
    return {
        "agent": "ara1290", "date": "2026-12-17", "count": len(ranking),
        "total_spent": total_spent, "total_revenue": total_revenue,
        "total_leads": sum(c["leads"] for c in ranking),
        "total_sales": sum(c["sales"] for c in ranking),
        "total_reach": sum(c["reach"] for c in ranking),
        "roi_pct": _round((total_revenue - total_spent) / total_spent * 100, 1) if total_spent else 0.0,
        "best": ranking[0]["campaign"], "worst": ranking[-1]["campaign"],
        "ranking": ranking, "channels": channel_list,
    }

def demo_campaigns():
    return [
        {"campaign": "Centro Lunch Promo", "channel": "social", "neighborhood": "Centro",
         "budget": 4000, "spent": 3200, "reach": 48000, "leads": 640, "sales": 128, "revenue": 9600},
        {"campaign": "Vila Nova Flyers", "channel": "flyers", "neighborhood": "Vila Nova",
         "budget": 1500, "spent": 1400, "reach": 22000, "leads": 310, "sales": 41, "revenue": 2870},
        {"campaign": "Jardim Alto Search", "channel": "search", "neighborhood": "Jardim Alto",
         "budget": 5000, "spent": 4600, "reach": 31000, "leads": 720, "sales": 151, "revenue": 12080},
        {"campaign": "Porto Velho Radio Spot", "channel": "radio", "neighborhood": "Porto Velho",
         "budget": 3000, "spent": 2950, "reach": 65000, "leads": 240, "sales": 22, "revenue": 1540},
        {"campaign": "Santa Clara Partnerships", "channel": "partnerships", "neighborhood": "Santa Clara",
         "budget": 1200, "spent": 800, "reach": 9000, "leads": 190, "sales": 57, "revenue": 5130},
        {"campaign": "Mercado Weekend Event", "channel": "events", "neighborhood": "Mercado",
         "budget": 2800, "spent": 2350, "reach": 18000, "leads": 350, "sales": 84, "revenue": 6720},
    ]

def chart_svg(campaigns):
    s = analyze(campaigns)
    colors = {"star": "#fbbf24", "steady": "#34d399", "watch": "#fb923c", "pause": "#f87171"}
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 520" role="img" aria-label="Campaign efficiency score">']
    out.append('<rect width="880" height="520" fill="#240f10"/><text x="40" y="46" font-family="monospace" font-size="24" font-weight="700" fill="#fff1f1">ARA 1290 — Campaign efficiency score (0-100)</text>')
    for i, c in enumerate(s["ranking"]):
        y = 86 + i * 64
        w = c["score"] / 100 * 420
        out.append(f'<text x="40" y="{y + 22}" font-family="monospace" font-size="15" fill="#fecaca">{c["campaign"]}</text>')
        out.append(f'<rect x="300" y="{y}" width="{w:.1f}" height="34" rx="9" fill="{colors[c["status"]]}"/>')
        out.append(f'<text x="{312 + w:.1f}" y="{y + 22}" font-family="monospace" font-size="16" font-weight="700" fill="#ffffff">{c["score"]:.1f} {c["status"]}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
