"""Checagem antes de publicar. Uso (na raiz do repositório):
    python _build/checar.py
Regera o site e falha (código 1) se algo estiver errado. A rotina do blog não publica sem passar aqui.
"""
import glob
import html
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, "_build"))

erros = []


def erro(msg):
    erros.append(msg)


r = subprocess.run([sys.executable, "_build/gerar.py"], capture_output=True, text=True, encoding="utf-8")
if r.returncode != 0:
    print(r.stdout, r.stderr)
    sys.exit("gerar.py falhou")

from posts import POSTS  # noqa: E402

# Matérias: regras de conteúdo
slugs = set()
PROIBIDO = [
    (r"—", "travessão"),
    (r"\bgarant(imos|ia de|e que)\b", "promessa de garantia"),
    (r"primeir[oa] (lugar|posição|página) do google", "promessa de posição no Google"),
    (r"\b\d+\s?%", "porcentagem (número sem fonte?)"),
    (r"(ganh|fatur|lucr)\w* (até |mais de )?R\$", "promessa de ganho em R$"),
    (r"lorem ipsum", "texto de exemplo"),
]
for p in POSTS:
    s = p["slug"]
    if s in slugs:
        erro(f"{s}: slug repetido")
    slugs.add(s)
    for k in ("slug", "curto", "titulo", "h1", "desc", "lead", "categoria", "data", "corpo"):
        if not p.get(k):
            erro(f"{s}: campo '{k}' vazio")
    if not re.fullmatch(r"[a-z0-9-]+", s):
        erro(f"{s}: slug com caractere inválido")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", p.get("data", "")):
        erro(f"{s}: data fora do formato AAAA-MM-DD")
    if len(p["titulo"]) > 60:
        erro(f"{s}: título com {len(p['titulo'])} caracteres (máx. 60)")
    if not 110 <= len(p["desc"]) <= 160:
        erro(f"{s}: descrição com {len(p['desc'])} caracteres (120 a 155)")
    corpo = p["corpo"]
    if "/site-barato/" not in corpo:
        erro(f"{s}: corpo não liga para /site-barato/")
    if "<h1" in corpo:
        erro(f"{s}: corpo não pode ter <h1>")
    palavras = len(re.sub(r"<[^>]+>", " ", corpo).split())
    if palavras < 700 and p["data"] > "2026-12-02":
        erro(f"{s}: só {palavras} palavras (mín. 700)")
    texto = " ".join([p["titulo"], p["h1"], p["desc"], p["lead"], corpo] + [q + " " + a for q, a in p.get("faq", [])])
    for padrao, nome in PROIBIDO:
        if re.search(padrao, texto, re.I):
            erro(f"{s}: {nome} ({re.search(padrao, texto, re.I).group(0)!r})")
    for tag in ("p", "ul", "ol", "li", "h2", "h3", "strong", "em", "table", "div", "figure"):
        if corpo.count(f"<{tag}>") + corpo.count(f"<{tag} ") != corpo.count(f"</{tag}>"):
            erro(f"{s}: tag <{tag}> aberta e fechada em quantidade diferente")

# Páginas geradas: schema, links internos, sitemap
paginas = [p for p in glob.glob("**/*.html", recursive=True) if not p.startswith(("_build", "wpp", "design_system"))]
for pg in paginas:
    doc = open(pg, encoding="utf-8").read()
    for bloco in re.findall(r'<script type="application/ld\+json">(.*?)</script>', doc, re.S):
        try:
            json.loads(bloco)
        except ValueError as e:
            erro(f"{pg}: JSON-LD inválido ({e})")
    for h in re.findall(r'href="(/[^/"#?][^"#?]*|/)"', doc):
        f = h.lstrip("/")
        if h.endswith("/"):
            f += "index.html"
        if not os.path.exists(f):
            erro(f"{pg}: link interno quebrado {h}")

sitemap = "".join(open(f, encoding="utf-8").read() for f in glob.glob("sitemap*.xml"))
for p in POSTS:
    url = f"https://kimeraco.com.br/blog/{p['slug']}/"
    if url not in sitemap:
        erro(f"{p['slug']}: fora do sitemap")
    pg = f"blog/{p['slug']}/index.html"
    if not os.path.exists(pg):
        erro(f"{pg} não foi gerada")
    else:
        doc = open(pg, encoding="utf-8").read()
        if '"BlogPosting"' not in doc:
            erro(f"{pg}: sem schema BlogPosting")
        t = html.unescape(re.search(r"<title>(.*?)</title>", doc).group(1))
        if len(t) > 70:
            erro(f"{pg}: <title> longo ({len(t)})")

if erros:
    print("FALHOU:")
    for e in erros:
        print(" -", e)
    sys.exit(1)
print(f"OK: {len(POSTS)} matérias, {len(paginas)} páginas, schema e links internos válidos.")
