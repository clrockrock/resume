#!/usr/bin/env python3
"""Build the default entry and symmetric language routes without a runtime router."""
from argparse import ArgumentParser
from html import escape
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
LANGS = {"en": ("content.json", "en"), "zh": ("content-cn.json", "zh-CN")}
SITE_URL = (ROOT / "site-url.txt").read_text(encoding="utf-8").strip().rstrip("/") + "/"
parts = urlsplit(SITE_URL)
if parts.scheme != "https" or not parts.netloc or parts.query or parts.fragment:
    raise ValueError("site-url.txt must be the absolute HTTPS site base URL")

def build():
    output = {}
    for lang, (ir_name, hreflang) in LANGS.items():
        other = "zh" if lang == "en" else "en"
        src = ROOT / f"resume-{lang}.html"
        source = src.read_text(encoding="utf-8")
        # The editable legacy documents are complete standalone HTML. All public
        # aliases and symmetric route entries are generated from this single
        # document for each locale; overview wording is synchronized with the IR.
        summary = json.loads((ROOT / ir_name).read_text(encoding="utf-8"))["content"]["summary"]
        source, n = re.subn(r'(<div class="summary">).*?(\n  </div>)',
                            lambda m: m[1] + "\n    " + escape(summary) + m[2],
                            source, flags=re.S)
        if n != 1:
            raise ValueError(f"{src.name}: expected one summary")
        source = re.sub(r"\n?<!-- language routes:start -->.*?<!-- language routes:end -->\n?",
                        "\n", source, flags=re.S)
        metadata = "\n".join([
            "<!-- language routes:start -->",
            f'<link rel="canonical" href="{escape(SITE_URL + lang + "/")}">',
            f'<link rel="alternate" hreflang="en" href="{escape(SITE_URL + "en/")}">',
            f'<link rel="alternate" hreflang="zh-CN" href="{escape(SITE_URL + "zh/")}">',
            f'<link rel="alternate" hreflang="x-default" href="{escape(SITE_URL + "en/")}">',
            "<!-- language routes:end -->",
        ])
        source = source.replace("<head>\n", "<head>\n" + metadata + "\n", 1)
        source, n = re.subn(r'<a href="[^"]+"(?: hreflang="[^"]+")?(?: lang="[^"]+")? class="btn-action btn-secondary">',
                            lambda _: f'<a href="{other}/" hreflang="{LANGS[other][1]}" lang="{LANGS[other][1]}" class="btn-action btn-secondary">', source)
        if n != 1:
            raise ValueError(f"{src.name}: expected one language-switch action")
        if f'<html lang="{hreflang}">' not in source:
            raise ValueError(f"{src.name}: html language does not match locale")
        output[src.name] = source
        if lang == "en":
            output["index.html"] = source
        # All assets and actions remain relative to the document. This works
        # on project Pages (/resume/) and on a dedicated domain (/).
        route = source.replace('url("fonts/', 'url("../fonts/')
        route = route.replace(f'href="{other}/"', f'href="../{other}/"')
        route = route.replace(f'href="resume-{lang}.pdf"', f'href="../resume-{lang}.pdf"')
        output[f"{lang}/index.html"] = route
    return output

def main():
    ap = ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="fail if generated pages are out of date")
    args = ap.parse_args()
    for path, content in build().items():
        target = ROOT / path
        if args.check:
            if not target.is_file() or target.read_text(encoding="utf-8") != content:
                raise SystemExit(f"Generated page out of date: {path}; run python3 scripts/build_routes.py")
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
if __name__ == "__main__":
    main()
