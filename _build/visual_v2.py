"""Visual novo (dez/2026): nav em pílula + botão de orçamento e rodapé enxuto.

Aplica em qualquer HTML do site sem mexer no conteúdo. É idempotente.
- Rodar em tudo:  python _build/visual_v2.py
- O gerar.py chama aplicar() antes de gravar cada página, então páginas novas já saem assim.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS_VER = "20261203k"

LINKS = [
    ("/site-institucional/", "Site institucional"),
    ("/landing-page/", "Landing page"),
    ("/loja-virtual/", "Loja virtual"),
    ("/identidade-visual/", "Identidade visual"),
    ("/email-profissional/", "E-mail profissional"),
    ("/manutencao-de-sites/", "Manutenção de sites"),
    ("/criacao-de-sites/", "Atendimento no Brasil"),
    ("/segmentos/", "Sites por segmento"),
    ("/site-barato/", "Site simples (uma página)"),
    ("/quanto-custa-um-site/", "Quanto custa um site"),
    ("/orcamento-de-site/", "Simulador de orçamento"),
    ("/blog/", "Blog"),
    ("/ferramentas/", "Ferramentas grátis"),
    ("/freelancer-de-sites/", "Freelancer de sites"),
    ("/portfolio.html", "Portfólio"),
    ("/servicos.html", "Serviços"),
    ("/planos.html", "Planos"),
]

FOOTER = """<footer role="contentinfo" class="kx-foot">
      <div class="container">
        <div class="kx-foot-top">
          <p class="kx-foot-tag">Sites que trazem cliente.<br>Feitos em Toledo (PR), pra todo o Brasil.</p>
          <div class="kx-foot-contact">
            <a href="https://wa.me/5545999997579" class="kx-foot-phone" target="_blank" rel="noopener noreferrer">(45) 99999-7579</a>
            <a href="mailto:contato@kimeraco.com.br">contato@kimeraco.com.br</a>
            <div class="kx-foot-social">
              <a href="https://www.instagram.com/kimeraco_/" target="_blank" rel="noopener noreferrer">Instagram</a>
              <a href="https://www.linkedin.com/company/kimeraco/" target="_blank" rel="noopener noreferrer">LinkedIn</a>
            </div>
          </div>
        </div>

        <div class="kp-wordmark" aria-hidden="true"><span>Kimera</span></div>

        <nav class="kx-foot-links" aria-label="Links do rodapé">
          <ul>
""" + "\n".join(f'            <li><a href="{h}">{t}</a></li>' for h, t in LINKS) + """
          </ul>
        </nav>

        <div class="kx-foot-bottom">
          <span>© 2026 Kimera Co. Todos os direitos reservados.</span>
          <span class="kx-foot-legal"><a href="/privacy.html">Privacidade</a><a href="/terms.html">Termos</a></span>
          <a href="#" class="kx-foot-top-link">Voltar ao início ↑</a>
        </div>
      </div>
    </footer>"""

RE_CTA = re.compile(
    r'\s*<a\s+href="([^"]*)"\s+class="btn btn-primary btn-sm nav-cta"([^>]*)>\s*Pedir orçamento\s*</a>', re.S)
RE_FOOTER = re.compile(r'<footer role="contentinfo"(?![^>]*kx-foot)[^>]*>.*?</footer>', re.S)
RE_HTML = re.compile(r'<html lang="pt-BR"( class="([^"]*)")?')
RE_CSS = re.compile(r'(href="[^"]*assets/css/styles\.css)(\?v=[^"]*)?"')


def aplicar(html):
    if 'id="nav"' not in html:
        return html

    # 1. botão de orçamento sai da lista e vira a pílula à direita
    m = RE_CTA.search(html)
    if m and "kx-nav-cta" not in html:
        href, attrs = m.group(1), m.group(2)
        extra = " ".join(a for a in re.findall(r'(?:target|rel)="[^"]*"', attrs))
        extra = " " + extra if extra else ""
        html = html[:m.start()] + html[m.end():]
        cta = (f'\n      <a href="{href}" class="kx-nav-cta"{extra}><i aria-hidden="true"></i>'
               f'Pedir orçamento <span aria-hidden="true">↗</span></a>')
        fim = html.find("</nav>", html.find('id="nav"'))
        html = html[:fim + 6] + cta + html[fim + 6:]

    # 2. classe que liga o visual novo
    def cls(mm):
        atuais = (mm.group(2) or "").split()
        if "kx-v2" not in atuais:
            atuais.append("kx-v2")
        return f'<html lang="pt-BR" class="{" ".join(atuais)}"'
    html = RE_HTML.sub(cls, html, count=1)

    # 3. rodapé enxuto
    html = RE_FOOTER.sub(lambda _: FOOTER, html, count=1)

    # 4. CSS com versão (evita o navegador usar o arquivo antigo guardado)
    html = RE_CSS.sub(lambda mm: f'{mm.group(1)}?v={CSS_VER}"', html)
    return html


def main():
    mudou = total = 0
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if not d.startswith((".", "_", "node_modules"))]
        for nome in files:
            if not nome.endswith(".html"):
                continue
            p = os.path.join(base, nome)
            with open(p, encoding="utf-8", newline="") as f:
                antes = f.read()
            total += 1
            depois = aplicar(antes)
            if depois != antes:
                with open(p, "w", encoding="utf-8", newline="") as f:
                    f.write(depois)
                mudou += 1
    print(f"{mudou} de {total} páginas atualizadas")


if __name__ == "__main__":
    sys.exit(main())
