"""CLI: demo | journal <file.json> | grafico [path] | serve | --version [--lang en|pt|es]."""
import sys

from .core import analyze_json, demo, grafico
from .server import serve

NAMES = {"en": "Grief Journal", "pt": "Diário de Luto", "es": "Diario de Duelo"}


def print_summary(s, lang, demo_mode):
    title = NAMES.get(lang, NAMES["en"])
    if demo_mode:
        print("ARA 1182 — %s (demo, 2026-12-17)" % title)
    else:
        print("ARA 1182 — %s" % title)
    for it in s["items"]:
        print("- %-32s %s  %s" % (it["label"], it["value"], it["detail"]))
    tails = {
        "en": "%d entries · %d words · mean mood %.2f · streak %dd · top tags: %s",
        "pt": "%d entradas · %d palavras · humor médio %.2f · sequência %dd · etiquetas: %s",
        "es": "%d entradas · %d palabras · ánimo medio %.2f · racha %dd · etiquetas: %s",
    }
    tags = ", ".join("%s (%d)" % (t["tag"], t["count"]) for t in s["top_tags"]) or "-"
    print(tails.get(lang, tails["en"]) % (s["count"], s["total_words"], s["mean_mood"], s["streak"], tags))


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang, rest, i = "en", [], 0
    while i < len(args):
        if args[i] == "--lang" and i + 1 < len(args):
            lang = args[i + 1]
            i += 2
        else:
            rest.append(args[i])
            i += 1
    cmd = rest[0] if rest else "demo"
    try:
        if cmd in ("--version", "version"):
            print("ara1182 1.0.0")
        elif cmd == "demo":
            print_summary(demo(), lang, True)
        elif cmd == "journal":
            if len(rest) < 2:
                raise ValueError("usage: ara1182 journal <file.json>")
            with open(rest[1], encoding="utf-8") as fh:
                print_summary(analyze_json(fh.read()), lang, False)
        elif cmd == "grafico":
            svg = grafico(demo())
            if len(rest) > 1:
                with open(rest[1], "w", encoding="utf-8") as fh:
                    fh.write(svg)
            else:
                sys.stdout.write(svg)
        elif cmd == "serve":
            serve()
        else:
            raise ValueError("usage: ara1182 [demo|journal <file.json>|grafico [path]|serve|--version] [--lang en|pt|es]")
    except (ValueError, OSError) as exc:
        print("error:", exc, file=sys.stderr)
        return 1
    return 0
