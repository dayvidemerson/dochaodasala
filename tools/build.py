#!/usr/bin/env python3
"""Copia o rodapé compartilhado (partials/footer.html) para todas as páginas.

Rode depois de editar o rodapé:  python3 tools/build.py
O conteúdo entre <!-- footer:start --> e <!-- footer:end --> é substituído.
"""
import pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
footer = (root / "partials" / "footer.html").read_text(encoding="utf-8").rstrip("\n")
pattern = re.compile(r"<!-- footer:start -->.*?<!-- footer:end -->", re.S)
block = f"<!-- footer:start -->\n{footer}\n<!-- footer:end -->"

for page in sorted(root.rglob("*.html")):
    if "partials" in page.parts or ".git" in page.parts:
        continue
    text = page.read_text(encoding="utf-8")
    new = pattern.sub(lambda _: block, text)
    if new != text:
        page.write_text(new, encoding="utf-8")
        print("atualizado:", page.relative_to(root))
