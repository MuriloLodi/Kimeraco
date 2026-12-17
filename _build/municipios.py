"""Páginas de todos os municípios do Brasil, geradas a partir de dados do IBGE.

Dados em _build/dados/ (baixados uma vez, ver README no fim deste arquivo):
- ibge-municipios.json: API de localidades (UF, meso/microrregião, região imediata e intermediária)
- ibge-populacao-2022.json: Censo 2022, população residente (SIDRA tabela 4709)
- ibge-cempre-2021.json: Cadastro Central de Empresas 2021, unidades locais por seção da CNAE (SIDRA 6450)

Regras: nada inventado. Todo número da página vem desses arquivos; cliente, depoimento ou
estatística de resultado não entram. Municípios que já têm página escrita à mão (regioes.py)
ficam com ela; este módulo só acrescenta os vizinhos a essas páginas.
"""
import json
import os
import re
import unicodedata

from regioes import ESTADOS, CIDADES

DADOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dados")
BASE = "/criacao-de-sites/"
FONTE_POP = "IBGE, Censo 2022"
FONTE_EMP = "IBGE, Cadastro Central de Empresas 2021"
REGIAO_PRESENCIAL = 4103  # região geográfica intermediária de Cascavel (Oeste do PR, onde fica Toledo)


def slugify(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def _ler(nome):
    with open(os.path.join(DADOS, nome), encoding="utf-8") as f:
        return json.load(f)


# Seção da CNAE -> (título do card, texto, página para ligar). As seções O, T, U, D e E
# (administração pública, serviço doméstico, organismos internacionais, energia, saneamento)
# não viram card porque não são público de site de pequeno negócio.
SECOES = {
    "G": ("Comércio e oficinas", "Lojas de roupa, materiais, autopeças, mercados, oficinas mecânicas e tudo que atende no balcão. O site mostra o que a loja tem, endereço, horário e um botão de WhatsApp, para quem pesquisa o produto no Google achar você antes do concorrente.", "/site-barato/"),
    "I": ("Restaurantes, lanchonetes e docerias", "Cardápio em texto (não em foto), horário, área de entrega e pedido pronto no WhatsApp. É o que o cliente procura às oito da noite com fome.", "/site-para-restaurantes/"),
    "Q": ("Saúde", "Clínicas, consultórios, dentistas e fisioterapeutas. O site explica cada atendimento, mostra quem atende e leva direto para o agendamento.", "/site-para-clinicas/"),
    "S": ("Salões, assistências e outros serviços", "Salão de beleza, barbearia, estética, assistência técnica, lavanderia. Lista de serviços, fotos de trabalhos e horário marcado pelo WhatsApp.", "/site-para-salao-de-beleza/"),
    "F": ("Construção e reformas", "Construtoras, empreiteiros, eletricistas e marmorarias. Portfólio de obras com fotos reais e pedido de orçamento organizado.", "/site-institucional/"),
    "C": ("Indústria", "Fábricas e confecções que vendem para outras empresas ou para fora da cidade. Site institucional com produtos, estrutura e contato comercial.", "/site-institucional/"),
    "A": ("Agro e fornecedores do campo", "Produtores, revendas e prestadores de serviço rural. O site apresenta a empresa para compradores e cooperativas de outras regiões.", "/site-institucional/"),
    "M": ("Escritórios e profissionais", "Contabilidade, advocacia, arquitetura, engenharia. Página por serviço, quem é o profissional e contato direto.", "/site-para-contabilidade/"),
    "H": ("Transporte e logística", "Transportadoras, fretes, mudanças e motoboys. Rotas atendidas, frota e cotação pelo WhatsApp.", "/site-institucional/"),
    "N": ("Serviços para empresas", "Limpeza, segurança, locação de equipamentos, agências de emprego. Site que passa confiança para o comprador de outra empresa.", "/site-institucional/"),
    "P": ("Escolas e cursos", "Escolas, cursos livres, autoescolas e aulas particulares. Turmas, horários e matrícula sem fila.", "/landing-page/"),
    "L": ("Imobiliárias e corretores", "Vitrine de imóveis com fotos, filtros e contato por imóvel.", "/site-para-imobiliarias/"),
    "K": ("Seguros e serviços financeiros", "Corretoras de seguro, correspondentes bancários e consórcios. Explica cada produto e capta pedido de cotação.", "/landing-page/"),
    "R": ("Academias, esporte e eventos", "Academias, estúdios, quadras e casas de festa. Planos, horários, fotos do espaço e reserva.", "/site-barato/"),
    "J": ("Tecnologia e comunicação", "Provedores de internet, gráficas, agências e estúdios. Site com planos, área de cobertura e portfólio.", "/site-institucional/"),
    "B": ("Mineração e extração", "Pedreiras, areais e extração mineral. Site institucional com produtos, licenças e contato comercial.", "/site-institucional/"),
}
IGNORAR = {"O", "T", "U", "D", "E"}
NOME_SECAO = {
    "A": "agropecuária", "B": "indústria extrativa", "C": "indústria", "F": "construção",
    "G": "comércio e oficinas de veículos", "H": "transporte e armazenagem", "I": "alojamento e alimentação",
    "J": "informação e comunicação", "K": "serviços financeiros e seguros", "L": "atividades imobiliárias",
    "M": "serviços profissionais e técnicos", "N": "serviços administrativos", "P": "educação", "Q": "saúde",
    "R": "artes, esporte e lazer", "S": "outros serviços (salões, assistências técnicas, lavanderias)",
}


def carregar():
    """Lista de municípios com tudo que a página usa, ordenada por UF e nome."""
    muni = _ler("ibge-municipios.json")
    pop = {r["D1C"]: int(r["V"]) for r in _ler("ibge-populacao-2022.json")[1:] if r["V"].isdigit()}
    cem = _ler("ibge-cempre-2021.json")
    letra = {k: v.split(" ")[0] for k, v in cem["secoes"].items()}
    emp = {}
    for cod, sec, v in cem["valores"]:
        if v.isdigit():
            emp.setdefault(cod, {})[letra[sec]] = int(v)
    estados = {e["uf"]: e for e in ESTADOS}
    escritas = {c["slug"]: c for c in CIDADES}
    out = []
    for m in muni:
        ri = m["regiao-imediata"]
        uf = ri["regiao-intermediaria"]["UF"]["sigla"]
        micro = m.get("microrregiao") or {}
        meso = micro.get("mesorregiao") or {}
        slug = f"{slugify(m['nome'])}-{uf.lower()}"
        cod = str(m["id"])
        out.append(dict(
            id=cod, nome=m["nome"], uf=uf, estado=estados[uf], slug=slug, path=f"{BASE}{slug}/",
            pop=pop.get(cod), empresas=emp.get(cod, {}),
            imediata=ri["nome"], imediata_id=ri["id"],
            intermediaria=ri["regiao-intermediaria"]["nome"], intermediaria_id=ri["regiao-intermediaria"]["id"],
            micro=micro.get("nome"), meso=meso.get("nome"),
            escrita=escritas.get(slug),
        ))
    out.sort(key=lambda x: (x["uf"], slugify(x["nome"])))
    return out


def fmt(n):
    return f"{n:,}".replace(",", ".")


def vizinhos(m, todos_por_imediata, n=14):
    """Outros municípios da mesma região geográfica imediata do IBGE, maiores primeiro."""
    viz = [x for x in todos_por_imediata[m["imediata_id"]] if x["id"] != m["id"]]
    viz.sort(key=lambda x: -(x["pop"] or 0))
    return viz[:n]


def ranking(m):
    e = m["empresas"]
    return sorted([(k, v) for k, v in e.items() if k not in IGNORAR and v > 0], key=lambda kv: -kv[1])


def porte(pop):
    if pop is None:
        return "pequena"
    if pop < 20000:
        return "pequena"
    if pop < 100000:
        return "media"
    if pop < 500000:
        return "grande"
    return "metropole"


def _texto_porte(m):
    n, pop = m["nome"], m["pop"]
    p = porte(pop)
    hab = f"{fmt(pop)} moradores" if pop else "uma população pequena"
    if p == "pequena":
        return [
            f"Com {hab}, {n} é uma cidade em que quase todo mundo se conhece, e muita gente acha que por isso não precisa de site. Só que quem chega de fora, quem mudou há pouco tempo e quem mora nas cidades vizinhas pesquisa no Google antes de sair de casa. Se o seu negócio não aparece, o cliente vai para quem aparece, muitas vezes na cidade maior da região.",
            f"Em cidade pequena, a concorrência no Google é baixa. Uma página bem feita, com o nome do negócio, o que você vende, {n} escrito do jeito certo e o WhatsApp funcionando, já costuma ser suficiente para aparecer em pesquisas como \"conserto de celular em {n}\". O perfil no Google Maps completa o serviço.",
        ]
    if p == "media":
        return [
            f"{n} tem {hab}: grande o bastante para ter vários negócios do mesmo ramo disputando cliente, e pequena o bastante para que o boca a boca ainda conte. Nesse tamanho de cidade, quem pesquisa no Google costuma comparar duas ou três opções antes de chamar no WhatsApp.",
            f"O que pesa na escolha é clareza: o que você faz, onde atende em {n}, quanto tempo leva e como pedir. Site lento, com informação velha ou só com link do Instagram perde cliente para o concorrente que respondeu essas perguntas na primeira tela.",
        ]
    if p == "grande":
        return [
            f"Com {hab}, {n} tem concorrência de verdade em quase todo ramo, e as pessoas pesquisam por bairro e por serviço específico, não só pelo nome da cidade. Um site com uma página só para tudo costuma ficar para trás de quem separa cada serviço.",
            f"Para quem está começando, uma página única resolve o básico. Quem já tem clientela e quer crescer em {n} ganha mais com páginas por serviço, bairros atendidos escritos no texto e o Search Console acompanhando quais buscas trazem visita.",
        ]
    return [
        f"{n} tem {hab} e é um dos maiores mercados do país. Aqui ninguém disputa \"site em {n}\" de forma genérica: a disputa é por bairro, por nicho e por pergunta específica do cliente.",
        f"Para pequeno negócio em cidade desse tamanho, o caminho é ser muito claro sobre onde e para quem você atende. Uma página que diz \"atendemos Zona Sul\" ou o nome do bairro aparece mais do que uma página que tenta falar com a cidade inteira.",
    ]


def _faq(m, g, preco):
    n, est = m["nome"], m["estado"]
    if m["intermediaria_id"] == REGIAO_PRESENCIAL:
        atende = f"Sim. A Kimera é de Toledo, no Oeste do Paraná, e {n} fica na mesma região. Dá para marcar reunião presencial ou fazer tudo online, como você preferir."
    elif est["fuso"] == 0:
        atende = f"Sim, online. A conversa é por vídeo ou WhatsApp, o layout é aprovado pelo celular e o site vai ao ar no seu domínio. {n} está no mesmo fuso de Brasília, então os horários batem."
    else:
        h = "1 hora" if est["fuso"] == -1 else f"{-est['fuso']} horas"
        atende = f"Sim, online. A conversa é por vídeo ou WhatsApp e o layout é aprovado pelo celular. {n} fica {h} atrás de Brasília, e as reuniões são marcadas no seu horário."
    custo = (f"O Site Simples, de uma página, custa R$ {preco} com preço fixo. O domínio .com.br sai por cerca de R$ 40 por ano no Registro.br e fica no seu nome. "
             "Sites com mais páginas, loja ou blog têm orçamento pelo WhatsApp.") if preco else (
             "O Site Simples, de uma página, tem preço fixo informado no WhatsApp. O domínio .com.br sai por cerca de R$ 40 por ano no Registro.br e fica no seu nome.")
    faq = [(f"Vocês fazem site para empresa de {n}?", atende),
           (f"Quanto custa um site para pequeno negócio em {n}?", custo)]
    if porte(m["pop"]) in ("pequena", "media"):
        faq.append((f"Preciso ter loja aberta em {n} para aparecer no Google?",
                    f"Não. Quem trabalha de casa pode criar o Perfil da Empresa no Google como área de atendimento, escondendo o endereço e informando {n} e as cidades vizinhas que atende. O site reforça o perfil com o mesmo nome, telefone e cidades."))
    else:
        faq.append((f"Como fazer o site aparecer no Google em {n}?",
                    f"Escrever no site os bairros e serviços que você atende em {n}, ter um Perfil da Empresa no Google com o mesmo nome e telefone do site, e configurar o Search Console para acompanhar as buscas. Não existe garantia de posição; existe fazer o básico bem feito."))
    return faq


def gerar_municipio(g, m, viz, preco):
    E = g.E
    est = m["estado"]
    n, uf = m["nome"], m["uf"]
    path = m["path"]
    estado_path = f"{BASE}{est['slug']}/"
    trail = [("Início", "/"), ("Criação de sites no Brasil", BASE), (est["nome"], estado_path), (n, path)]
    title = f"Criação de Sites em {n}-{uf} | Kimera Co."
    if len(title) > 60:
        title = f"Criação de Sites em {n}-{uf}"
    msg = f"Olá! Vim pelo site da Kimera Co. Minha empresa é de {n} ({uf}) e quero um orçamento de site."
    rk = ranking(m)
    total = sum(v for k, v in m["empresas"].items())
    presencial = m["intermediaria_id"] == REGIAO_PRESENCIAL

    desc = f"Criação de sites em {n} ({uf}) para comércio, serviços e pequenos negócios. Site de uma página com preço fixo ou projeto completo, direto com quem faz."
    if len(desc) > 158:
        desc = f"Criação de sites em {n} ({uf}) para pequenos negócios. Site de uma página com preço fixo ou projeto completo, direto com quem faz."
    if len(desc) > 158:
        desc = f"Criação de sites em {n} ({uf}) para pequenos negócios, com preço fixo e atendimento direto."

    fatos = []
    if m["pop"]:
        fatos.append(("População", f"{fmt(m['pop'])} hab.", FONTE_POP))
    fatos.append(("Estado", est["nome"], None))
    fatos.append(("Região imediata", m["imediata"], None))
    if m["meso"]:
        fatos.append(("Mesorregião", m["meso"], None))
    if total:
        fatos.append(("Empresas e órgãos", fmt(total), "unidades locais em 2021"))
    fatos.append(("Atendimento", "Presencial ou online" if presencial else "100% online", None))
    fatos_html = "\n".join(
        f'          <div class="kp-fact"><dt>{E(t)}</dt><dd>{E(v)}</dd></div>' for t, v, _ in fatos)

    # Economia local a partir do CEMPRE
    if rk:
        top = rk[:3]
        lista = ", ".join(f"{NOME_SECAO[k]} ({fmt(v)})" for k, v in top[:-1]) + f" e {NOME_SECAO[top[-1][0]]} ({fmt(top[-1][1])})" if len(top) > 1 else f"{NOME_SECAO[top[0][0]]} ({fmt(top[0][1])})"
        eco = [f"Em 2021, o IBGE contou {fmt(total)} unidades locais de empresas e órgãos em {E(n)}. Deixando de fora a administração pública, os ramos com mais estabelecimentos eram {E(lista)}."]
        tabela = "\n".join(
            f"              <tr><td>{E(NOME_SECAO[k][0].upper() + NOME_SECAO[k][1:])}</td><td>{fmt(v)}</td></tr>" for k, v in rk[:6])
        eco_html = f"""          <p>{eco[0]}</p>
          <div class="kp-table-wrap"><table class="kp-table">
            <thead><tr><th>Ramo</th><th>Estabelecimentos</th></tr></thead>
            <tbody>
{tabela}
            </tbody>
          </table></div>
          <p class="kp-fonte">Fonte: {FONTE_EMP} (unidades locais por seção da CNAE).</p>"""
    else:
        eco_html = f"          <p>O IBGE ainda não publicou dados de empresas separados para {E(n)}, que é um município recente. Quando os números saírem, esta seção é atualizada.</p>"

    cards = [k for k, _ in rk if k in SECOES][:3] or ["G", "S", "I"]
    cards_html = "\n".join(
        f'          <div class="kp-card"><h3>{E(SECOES[k][0])}</h3><p>{E(SECOES[k][1])}</p><p><a class="kp-link" href="{SECOES[k][2]}">Ver como fica</a></p></div>'
        for k in cards)

    viz_html = "\n".join(f'          <li><a href="{x["path"]}">{E(x["nome"])}</a></li>' for x in viz)
    viz_bloco = f"""
    <section class="kp-section" aria-labelledby="viz-t">
      <div class="container">
        <div class="kp-head">
          <h2 class="kp-h2" id="viz-t">Cidades perto de {E(n)}</h2>
          <p class="kp-sub">Municípios da mesma região geográfica imediata do IBGE ({E(m['imediata'])}). Atendemos todos do mesmo jeito.</p>
        </div>
        <ul class="kp-links">
{viz_html}
          <li><a href="{estado_path}">Todas as cidades {E(g_do(est))} {E(est['nome'])}</a></li>
        </ul>
      </div>
    </section>
""" if viz else ""

    faq = _faq(m, g, preco)
    preco_txt = f"R$ {preco}" if preco else "preço fixo"
    body = f"""    <section class="kp-hero" aria-labelledby="h1">
      <div class="container">
        {g.breadcrumb_html(trail)}
        <p class="kp-eyebrow">{E(n)} · {E(uf)}</p>
        <h1 class="kp-h1" id="h1">Criação de sites em <em>{E(n)}-{E(uf)}</em></h1>
        <p class="kp-lead">Site para quem tem negócio em {E(n)}: do Site Simples de uma página, por {E(preco_txt)}, ao site completo com várias páginas. Conversa direta com quem faz, pelo WhatsApp.</p>
{g.acoes(msg, ('/site-barato/', 'Ver o Site Simples'))}
        <dl class="kp-facts">
{fatos_html}
        </dl>
        <p class="kp-fonte">População: {FONTE_POP}. Regiões: divisão regional do IBGE.</p>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="mercado-t">
      <div class="container kp-split">
        <div><h2 class="kp-h2" id="mercado-t">Site para negócio de {E(n)}</h2></div>
        <div class="kp-prose">
{chr(10).join(f"          <p>{E(p)}</p>" for p in _texto_porte(m))}
        </div>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="eco-t">
      <div class="container kp-split">
        <div><h2 class="kp-h2" id="eco-t">Os negócios de {E(n)} em números</h2></div>
        <div class="kp-prose">
{eco_html}
        </div>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="seg-t">
      <div class="container">
        <div class="kp-head"><h2 class="kp-h2" id="seg-t">Que site faz sentido para os maiores ramos de {E(n)}</h2></div>
        <div class="kp-grid">
{cards_html}
        </div>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="como-t">
      <div class="container">
        <div class="kp-head">
          <h2 class="kp-h2" id="como-t">Do primeiro contato ao site no ar</h2>
        </div>
        <div class="kp-grid kp-grid--4">
{chr(10).join(f'          <div class="kp-card"><span class="kp-num">{i + 1:02d}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for i, (t, d) in enumerate(g.ETAPAS_REMOTO))}
        </div>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="faq-t">
      <div class="container">
        <div class="kp-head"><h2 class="kp-h2" id="faq-t">Perguntas de quem tem negócio em {E(n)}</h2></div>
{g.faq_html(faq)}
      </div>
    </section>
{viz_bloco}
{g.cta(f'Vamos fazer o site do seu negócio <em style="font-style:normal;color:var(--c-accent)">em {E(n)}</em>?', 'Manda uma mensagem contando o que você faz. A resposta vem pelo WhatsApp.', msg)}"""

    area = {"@type": "City", "name": n, "containedInPlace": {"@type": "State", "name": est["nome"]}}
    graph = [
        {"@type": "WebPage", "@id": g.SITE + path, "url": g.SITE + path, "name": title, "description": desc,
         "inLanguage": "pt-BR", "isPartOf": {"@id": g.SITE + "/#website"}},
        g.breadcrumb_schema(trail),
        {"@type": "Service", "name": f"Criação de sites em {n}", "serviceType": "Criação de sites",
         "provider": g.org_ref(), "areaServed": area, "url": g.SITE + path},
        g.faq_schema(faq),
    ]
    return g.page(path, title, desc, body, graph, wpp_msg=msg)


def g_do(e):
    return {"no": "do", "na": "da", "em": "de"}[e["prep"]]


_CACHE = {}


def dados():
    if "m" not in _CACHE:
        todos = carregar()
        por_imediata = {}
        for m in todos:
            por_imediata.setdefault(m["imediata_id"], []).append(m)
        _CACHE["m"] = todos
        _CACHE["imediata"] = por_imediata
    return _CACHE["m"], _CACHE["imediata"]


def municipios_da_uf(uf):
    todos, _ = dados()
    return [m for m in todos if m["uf"] == uf]


def vizinhos_html(g, slug):
    """Bloco de vizinhos para as páginas de cidade escritas à mão."""
    todos, imed = dados()
    m = next((x for x in todos if x["slug"] == slug), None)
    if not m:
        return ""
    viz = vizinhos(m, imed)
    if not viz:
        return ""
    E = g.E
    lis = "\n".join(f'            <li><a href="{x["path"]}">{E(x["nome"])}</a></li>' for x in viz)
    return f"""        <div class="kp-region">
          <h3>Cidades perto de {E(m['nome'])} (região imediata de {E(m['imediata'])}, IBGE)</h3>
          <ul class="kp-links">
{lis}
          </ul>
        </div>"""


# Quais páginas automáticas ficam no Google (17/12/2026).
# As 5.571 páginas entraram no índice em dezembro, o Google testou e tirou quase todas da busca
# (impressões de 504 páginas para 25 em dois dias): o texto é parecido demais de uma cidade para outra.
# Ficam indexadas só as que fazem sentido para a Kimera: a região de Toledo (atendimento presencial)
# e as cidades grandes. As outras continuam no ar para quem chega por link, com noindex e fora do sitemap.
POP_MIN_INDEX = 200000
ROBOTS_INDEX = '<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">'
ROBOTS_NOINDEX = '<meta name="robots" content="noindex, follow">'


def indexar(m):
    return m["intermediaria_id"] == REGIAO_PRESENCIAL or (m["pop"] or 0) >= POP_MIN_INDEX


def gerar_municipios(g):
    from blog import OFERTA
    todos, imed = dados()
    out = []
    for m in todos:
        if m["escrita"]:
            continue
        path = gerar_municipio(g, m, vizinhos(m, imed), OFERTA.get("preco"))
        if indexar(m):
            out.append(("municipio", path))
            continue
        arq = os.path.join(os.path.dirname(DADOS), "..", path.strip("/"), "index.html")
        with open(arq, encoding="utf-8") as f:
            doc = f.read()
        with open(arq, "w", encoding="utf-8", newline="\n") as f:
            f.write(doc.replace(ROBOTS_INDEX, ROBOTS_NOINDEX))
        out.append(("noindex", path))
    return out

# Para atualizar os dados do IBGE:
#   curl https://servicodados.ibge.gov.br/api/v1/localidades/municipios > _build/dados/ibge-municipios.json
#   curl https://apisidra.ibge.gov.br/values/t/4709/n6/all/v/93/p/2022 > _build/dados/ibge-populacao-2022.json
#   CEMPRE: SIDRA tabela 6450, variável 706, seções A a U da classificação 12762 (ver git log deste arquivo).
