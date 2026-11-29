#!/usr/bin/env python3
"""Copia o rodapé compartilhado para todas as páginas.

Cada idioma tem o seu rodapé em partials/footer.<idioma>.html. O idioma é o
primeiro segmento do caminho (en/, es/, fr/, de/); páginas na raiz usam pt.
Rode depois de editar um rodapé:  python3 tools/build.py
O conteúdo entre <!-- footer:start --> e <!-- footer:end --> é substituído.
"""
import pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
pattern = re.compile(r"<!-- footer:start -->.*?<!-- footer:end -->", re.S)
langs = {p.stem.split(".", 1)[1]: p.read_text(encoding="utf-8").rstrip("\n")
         for p in (root / "partials").glob("footer.*.html")}

for page in sorted(root.rglob("*.html")):
    rel = page.relative_to(root)
    if rel.parts[0] in ("partials", ".git"):
        continue
    lang = rel.parts[0] if len(rel.parts) > 1 and rel.parts[0] in langs else "pt"
    text = page.read_text(encoding="utf-8")
    new = pattern.sub(lambda _: f"<!-- footer:start -->\n{langs[lang]}\n<!-- footer:end -->", text)
    if new != text:
        page.write_text(new, encoding="utf-8")
        print(f"atualizado ({lang}):", rel)
