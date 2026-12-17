"""ARA 1182 core: grief journal statistics (pure, testable, stdlib only)."""
import json
from collections import Counter
from datetime import date, timedelta

DEMO_JSON = "{\"entries\": [{\"date\": \"2026-12-12\", \"title\": \"First quiet morning\", \"mood\": 2, \"tags\": [\"home\", \"morning\"], \"words\": 180}, {\"date\": \"2026-12-13\", \"title\": \"A song on the radio\", \"mood\": 2, \"tags\": [\"music\"], \"words\": 320}, {\"date\": \"2026-12-14\", \"title\": \"Soup like hers\", \"mood\": 3, \"tags\": [\"food\", \"home\"], \"words\": 260}, {\"date\": \"2026-12-15\", \"title\": \"Hard afternoon\", \"mood\": 1, \"tags\": [\"work\"], \"words\": 140}, {\"date\": \"2026-12-16\", \"title\": \"Walk by the river\", \"mood\": 3, \"tags\": [\"walk\", \"nature\"], \"words\": 410}, {\"date\": \"2026-12-17\", \"title\": \"The kitchen light\", \"mood\": 3, \"tags\": [\"home\", \"morning\"], \"words\": 240}]}"


def _parse_date(text):
    return date.fromisoformat(text)


def analyze(data):
    entries = data.get("entries") if isinstance(data, dict) else None
    if not isinstance(entries, list) or not entries:
        raise ValueError("entries must be a non-empty list")
    parsed = []
    for i, e in enumerate(entries):
        if not isinstance(e, dict):
            raise ValueError(f"entries[{i}] must be an object")
        try:
            day = _parse_date(e["date"])
        except Exception:
            raise ValueError(f"entries[{i}].date must be YYYY-MM-DD")
        title = e.get("title")
        if not isinstance(title, str) or not title.strip():
            raise ValueError(f"entries[{i}].title required")
        mood = e.get("mood")
        if not isinstance(mood, (int, float)) or not 1 <= mood <= 5:
            raise ValueError(f"entries[{i}].mood must be 1..5")
        tags = e.get("tags", [])
        if not isinstance(tags, list) or not all(isinstance(t, str) for t in tags):
            raise ValueError(f"entries[{i}].tags must be a list of strings")
        words = e.get("words", 0)
        if not isinstance(words, (int, float)) or words < 0:
            raise ValueError(f"entries[{i}].words must be >= 0")
        parsed.append({"date": day, "title": title, "mood": float(mood),
                       "tags": tags, "words": int(words)})
    parsed.sort(key=lambda e: e["date"])
    days = {e["date"] for e in parsed}
    streak, cursor = 0, parsed[-1]["date"]
    while cursor in days:
        streak += 1
        cursor -= timedelta(days=1)
    total_words = sum(e["words"] for e in parsed)
    mean_mood = sum(e["mood"] for e in parsed) / len(parsed)
    tag_counts = Counter(t for e in parsed for t in e["tags"])
    top_tags = sorted(tag_counts.items(), key=lambda kv: (-kv[1], kv[0]))[:5]
    prompt_index = parsed[-1]["date"].timetuple().tm_yday % 4
    items = [{"label": e["title"],
              "detail": "%s · %s · %d words" % (e["date"].isoformat(),
                                                ", ".join(e["tags"]) or "no tags", e["words"]),
              "value": "%.0f/5" % e["mood"]}
             for e in reversed(parsed)]
    return {
        "kpis": [str(len(parsed)), str(total_words), "%.2f" % mean_mood, str(streak)],
        "items": items,
        "note_key": "note_p%d" % prompt_index,
        "count": len(parsed), "total_words": total_words,
        "mean_mood": round(mean_mood, 2), "streak": streak,
        "top_tags": [{"tag": t, "count": c} for t, c in top_tags],
        "prompt_index": prompt_index,
        "bars": [{"label": e["date"].isoformat(), "value": e["mood"]} for e in parsed],
    }


def analyze_json(text):
    return analyze(json.loads(text))


def demo():
    return analyze_json(DEMO_JSON)


def grafico(summary):
    bars = summary["bars"]
    peak = max([1.0] + [b["value"] for b in bars])
    height = 90 + len(bars) * 44
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 %d">' % height,
           '<rect width="760" height="%d" rx="24" fill="#1c060d"/>' % height,
           '<text x="32" y="48" font-family="sans-serif" font-size="24" font-weight="bold" '
           'fill="#fff1f3">ARA 1182 — Grief Journal</text>']
    for i, bar in enumerate(bars):
        y = 76 + i * 44
        width = round(420 * bar["value"] / peak)
        label = bar["label"][:30].replace("&", "&amp;").replace("<", "&lt;")
        out.append('<text x="32" y="%d" font-family="sans-serif" font-size="15" fill="#fff1f3">%s</text>'
                   % (y + 17, label))
        out.append('<rect x="300" y="%d" width="%d" height="22" rx="11" fill="#fb7185"/>' % (y, width))
        out.append('<text x="%d" y="%d" font-family="sans-serif" font-size="15" fill="#fff1f3">%.0f</text>'
                   % (312 + width, y + 17, bar["value"]))
    out.append("</svg>")
    return "\n".join(out) + "\n"
