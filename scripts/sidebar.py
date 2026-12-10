"""Write _Sidebar.md: every page of the wiki with all its sections (## and ###), folded.

Run it from the wiki after adding, renaming or removing a section or a page:

    python scripts/sidebar.py

The order of the pages is the one of SIDEBAR below; each page shows its sections in a <details> that opens with its
arrow, with links to their anchors as GitHub makes them.
"""
import re
import unicodedata
from pathlib import Path

WIKI = Path(__file__).resolve().parent.parent

# (heading of the group, [(page, title in the sidebar), ...]) for each language
SIDEBAR = {
    "es": [
        ("Empezar", [("Home", "Inicio"),
                     ("Primeros-pasos", "Primeros pasos")]),
        ("La aplicación", [("Puntos-de-campo", "Puntos de campo"),
                           ("Revisar-puntos", "Revisar puntos"),
                           ("Hacer-el-mapa", "Hacer el mapa")]),
        ("Ayuda", [("Problemas-frecuentes", "Problemas frecuentes"),
                   ("https://github.com/monitoreo-obsnev/borreguil-detector/blob/main/MANUAL.md", "Manual completo"),
                   ("https://github.com/monitoreo-obsnev/borreguil-detector/issues", "Issues")]),
    ],
    "en": [
        ("Start", [("English", "Home"),
                   ("Getting-started", "Getting started")]),
        ("The app", [("Field-points", "Field points"),
                     ("Reviewing-points", "Reviewing points"),
                     ("Create-the-map", "Create the map")]),
        ("Help", [("Troubleshooting", "Troubleshooting"),
                  ("https://github.com/monitoreo-obsnev/borreguil-detector/blob/main/MANUAL.md", "Full manual (in Spanish)"),
                  ("https://github.com/monitoreo-obsnev/borreguil-detector/issues", "Issues")]),
    ],
}

OPEN = ("Home", "English")  # pages whose sections show without opening them

HEAD = "**[Inicio](Home)** · **[English](English)**"
MIDDLE = "**[English](English)**"
FOOT = ("[Código / Code](https://github.com/monitoreo-obsnev/borreguil-detector) ·\n"
        "[Descargar / Download](https://github.com/monitoreo-obsnev/borreguil-detector/releases/latest)\n\n"
        "💬 Sugerencias y fallos / Suggestions and errors:\n"
        "[GitHub](https://github.com/monitoreo-obsnev/borreguil-detector/issues/new/choose) ·\n"
        "[formulario anónimo / anonymous form](https://docs.google.com/forms/d/e/1FAIpQLScq7UehnDlaNaYsq9DZNhXc-CxRo57KgdT9e98U0q1xGglRPg/viewform)")


def plain(text):
    """The text of a heading as GitHub shows it: without links, code and emphasis."""
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"(?<![^\W_])_+|_+(?![^\W_])", "", text)  # _emphasis_, not the _ inside a word (CANOPY_HEIGHT)
    return re.sub(r"[`*]", "", text).strip()


def slug(text):
    """The anchor GitHub gives a heading: lower case, letters, digits, '-' and '_', spaces as '-'."""
    out = []
    for ch in text.lower():
        if ch in " -":
            out.append("-")
        elif ch == "_" or unicodedata.category(ch)[0] in "LN":
            out.append(ch)
    return "".join(out)


def sections(page):
    """The (level, text, anchor) of the ## and ### headings of a page, outside code blocks."""
    out, seen, fence = [], {}, False
    for line in (WIKI / f"{page}.md").read_text(encoding="utf-8").splitlines():
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
            continue
        m = None if fence else re.match(r"(#{1,6})\s+(.*?)\s*#*\s*$", line)
        if not m:
            continue
        text = plain(m.group(2))
        base = slug(text)
        n = seen.get(base, 0)
        seen[base] = n + 1
        anchor = base if n == 0 else f"{base}-{n}"
        if len(m.group(1)) in (2, 3):
            out.append((len(m.group(1)), text, anchor))
    return out


def page_block(page, title):
    if page.startswith("http"):
        return f"- [{title}]({page})"
    secs = sections(page)
    if not secs:
        return f"- [{title}]({page})"
    opened = " open" if page in OPEN else ""
    lines = [f'<details{opened}><summary><a href="{page}">{title}</a></summary>', ""]
    for level, text, anchor in secs:
        indent = "  " if level == 3 else ""
        lines.append(f"{indent}- [{text}]({page}#{anchor})")
    lines += ["", "</details>"]
    return "\n".join(lines)


def language(groups):
    parts = []
    for heading, pages in groups:
        parts.append(f"**{heading}**")
        parts.extend(page_block(page, title) for page, title in pages)
    return "\n\n".join(parts)


def main():
    text = "\n\n".join([HEAD, language(SIDEBAR["es"]), "---", MIDDLE, language(SIDEBAR["en"]), "---", FOOT]) + "\n"
    (WIKI / "_Sidebar.md").write_text(text, encoding="utf-8")
    print(f"_Sidebar.md: {text.count('](')} links")


if __name__ == "__main__":
    main()
