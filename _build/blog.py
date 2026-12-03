"""Oferta Site Simples (/site-barato/), hub do blog (/blog/) e matérias. Chamado por gerar.py.

Para publicar uma matéria nova: acrescente um item em POSTS (posts.py) e rode
    python _build/gerar.py
O sitemap, o hub do blog e o schema saem juntos.
"""
from posts import POSTS

# ─── Oferta ───────────────────────────────────────────────────────
# Preço do Site Simples. None = não mostra valor (diz que é fixo e informado no WhatsApp).
# Quando o Murilo confirmar, troque por um número inteiro, ex.: 150.
OFERTA = {
    "preco": 150,
    "prazo": "até 7 dias úteis",
    "ajustes": "1 rodada de ajustes",
}

OFERTA_PATH = "/site-barato/"
BLOG = "/blog/"


def preco_txt():
    p = OFERTA["preco"]
    return f"R$ {p}" if p else None


def frase_preco():
    """Trecho usado no meio de frases das matérias: ' por R$ 150' ou ''."""
    p = preco_txt()
    return f" por {p}" if p else ""


OFERTA_FAQ_BASE = [
    ("Por que o Site Simples é mais barato que os outros planos?", "Porque o trabalho é menor e mais organizado: é uma página só, parte de um modelo da Kimera que a gente adapta à sua marca e o texto sai de um questionário, sem reuniões longas. O cuidado técnico é o mesmo dos outros sites."),
    ("O domínio fica no meu nome?", "Fica. O domínio .com.br é registrado no seu CPF ou CNPJ, direto no Registro.br, por cerca de R$ 40 por ano. Se um dia você quiser trocar de fornecedor, o endereço continua seu."),
    ("Tem mensalidade?", "Não tem mensalidade de plataforma. O site é estático e fica numa hospedagem sem custo mensal. O custo fixo é o domínio, pago por ano. Se quiser que a gente cuide das mudanças, existe a manutenção mensal, que é opcional."),
    ("Consigo mudar o site depois?", "Pequenas mudanças, como trocar um preço ou um telefone, a gente faz por um valor baixo ou pela manutenção mensal. O Site Simples não tem painel para você editar sozinho; quem precisa disso vai para um plano maior."),
    ("O site aparece no Google?", "Ele sai pronto para isso: título e descrição para o Google, texto com o que você faz e a cidade que atende, e o Google Search Console configurado na entrega. Aparecer no topo depende também da concorrência, do Perfil da Empresa no Google e das avaliações, então ninguém pode garantir posição."),
    ("E se eu precisar de mais páginas, blog ou loja?", "Aí o Site Simples fica pequeno. Dá para começar com ele e crescer depois, aproveitando o que já foi feito, ou ir direto para os planos Essencial, Profissional ou Premium."),
    ("Como é o pagamento?", "Pix, transferência ou cartão. O valor é fechado antes de começar e não muda no meio do caminho."),
]


def oferta_faq():
    p = preco_txt()
    q = ("Quanto custa o Site Simples?",
         f"{p}, pagamento único. Fora isso, só o domínio, de cerca de R$ 40 por ano no Registro.br, pago direto por você." if p
         else "O preço é fixo, igual para todo mundo, e você recebe o valor na hora pelo WhatsApp. Fora a criação, só o domínio, de cerca de R$ 40 por ano no Registro.br, pago direto por você.")
    return [q] + OFERTA_FAQ_BASE


def gerar_oferta(g):
    E = g.E
    path = OFERTA_PATH
    trail = [("Início", "/"), ("Serviços", "/servicos.html"), ("Site Simples", path)]
    p = preco_txt()
    title = "Site Barato para Pequeno Negócio, Preço Fixo | Kimera Co."
    desc = ("Site barato para pequeno negócio e MEI: uma página com WhatsApp, fotos e mapa, domínio no seu nome"
            + (f" e preço fixo de {p}." if p else " e preço fixo.") + " Pronto em até 7 dias úteis.")
    msg = "Olá! Vim pelo site da Kimera Co. e quero saber do Site Simples."
    faq = oferta_faq()

    inclusos = [
        "<strong>Uma página</strong> com as seções que um pequeno negócio usa: quem você é, o que vende, fotos, como pedir ou agendar e onde atende.",
        "Modelo da Kimera adaptado com <strong>as suas cores, logo e fotos</strong>.",
        "Texto escrito por nós a partir de um questionário curto.",
        "Botão de WhatsApp com a mensagem já escrita.",
        "Funciona bem no celular, que é onde a maioria das pessoas vai abrir.",
        "Título, descrição e dados estruturados para o Google, e <strong>Search Console configurado</strong> na entrega.",
        "Domínio .com.br registrado <strong>no seu nome</strong> (você paga direto no Registro.br).",
        f"{OFERTA['ajustes'].capitalize()} antes da entrega.",
    ]
    fora = [
        "Mais de uma página, blog ou loja com carrinho.",
        "Painel para você editar o site sozinho.",
        "Design exclusivo desenhado do zero.",
        "E-mail profissional (dá para contratar à parte).",
    ]
    pra_quem = [
        ("Confeitarias e docerias", "/site-para-confeitaria/", "Cardápio, fotos dos doces e pedido montado no WhatsApp."),
        ("Salões e barbearias", "/site-para-salao-de-beleza/", "Serviços, trabalhos feitos e agendamento em poucos toques."),
        ("Oficinas", "/site-para-oficinas/", "Serviços, marcas atendidas e orçamento pelo WhatsApp."),
        ("MEI e autônomos", "/site-para-mei/", "Uma página profissional para mandar quando pedem mais informação."),
    ]
    etapas = [
        ("Você chama no WhatsApp", "Conta o que faz e recebe o questionário e a lista do que mandar: logo, fotos e contatos."),
        ("Pagamento e domínio", "Você paga, registra o domínio no Registro.br (a gente explica como) e manda o material."),
        ("A gente monta", f"Em {OFERTA['prazo']} você recebe o link do site pronto para revisar."),
        ("Site no ar", "Depois do ajuste, o site vai para o seu domínio e entra no Google Search Console."),
    ]
    cards_quem = "\n".join(
        f'          <a class="kp-card" href="{u}" style="display:block"><h3>{E(t)}</h3><p>{E(d)}</p></a>' for t, u, d in pra_quem
    )
    cards_etapas = "\n".join(
        f'          <div class="kp-card"><span class="kp-num">{i + 1:02d}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>'
        for i, (t, d) in enumerate(etapas)
    )
    lis_in = "\n".join(f"            <li>{i}</li>" for i in inclusos)
    lis_fora = "\n".join(f"            <li>{E(i)}</li>" for i in fora)
    preco_box = (f'<strong>{E(p)}</strong>\n          <span>pagamento único · domínio à parte, cerca de R$ 40 por ano</span>' if p
                 else '<strong>Preço fixo</strong>\n          <span>o mesmo valor para todo mundo, informado na hora pelo WhatsApp · domínio à parte, cerca de R$ 40 por ano</span>')

    body = f"""    <section class="kp-hero" aria-labelledby="h1">
      <div class="container">
        {g.breadcrumb_html(trail)}
        <p class="kp-eyebrow">Site Simples</p>
        <h1 class="kp-h1" id="h1">Site barato para pequeno negócio, <em>com preço fixo</em></h1>
        <p class="kp-lead">Uma página bem feita, com o que o seu cliente precisa ver antes de chamar: o que você faz, fotos, onde atende e um botão de WhatsApp. Pensado para MEI, confeitaria, salão, oficina e quem está começando e não quer gastar como empresa grande.</p>
{g.acoes(msg, ('#incluso', 'Ver o que vem'))}
        <ul class="kp-badges">
          <li>Uma página</li>
          <li>Domínio no seu nome</li>
          <li>Pronto em {E(OFERTA['prazo'])}</li>
        </ul>
      </div>
    </section>

    <section class="kp-section" id="incluso" aria-labelledby="inc-t">
      <div class="container kp-split">
        <div>
          <h2 class="kp-h2" id="inc-t">O que vem no Site Simples</h2>
          <ul class="kp-list" style="margin-top:var(--sp-24)">
{lis_in}
          </ul>
        </div>
        <div>
          <div class="kp-price">
          {preco_box}
          </div>
          <div class="kp-card" style="margin-top:var(--sp-20)">
            <h3>O que não vem</h3>
            <ul class="kp-list kp-list--x" style="margin-top:var(--sp-20)">
{lis_fora}
            </ul>
            <p>Precisa de alguma dessas coisas? <a class="kp-link" href="/planos.html">Veja os planos</a>.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="pq-t">
      <div class="container kp-split">
        <div><h2 class="kp-h2" id="pq-t">Por que dá para ser barato sem ser malfeito</h2></div>
        <div class="kp-prose">
          <p>Site caro e site barato podem parecer iguais na tela do celular. A diferença está nas horas de trabalho. O Site Simples economiza horas onde dá para economizar: parte de um modelo que já está pronto e testado, tem uma página só e troca reuniões longas por um questionário que você responde em 15 minutos.</p>
          <p>Onde não dá para economizar, a gente não economiza. O domínio fica no seu nome, o site abre rápido, tem título e descrição para o Google e entra no Search Console. São as coisas que costumam faltar num site barato e que só aparecem como problema depois. Escrevemos sobre isso em <a href="/blog/site-por-100-reais/">site por 100 reais existe?</a></p>
        </div>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="quem-t">
      <div class="container">
        <div class="kp-head">
          <h2 class="kp-h2" id="quem-t">Para quem é</h2>
          <p class="kp-sub">Para quem precisa de um endereço próprio na internet e ainda não precisa de um site grande.</p>
        </div>
        <div class="kp-grid kp-grid--4">
{cards_quem}
        </div>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="ex-t">
      <div class="container kp-split">
        <div>
          <h2 class="kp-h2" id="ex-t">Um site de uma página que a gente fez</h2>
          <div class="kp-prose" style="margin-top:var(--sp-24)">
            <p>A Docelê Encanto faz docinhos de festa por encomenda em Toledo (PR). O site dela mostra os sabores, as caixas e os preços, e a pessoa monta a caixa ali mesmo: o pedido chega pronto no WhatsApp.</p>
            <p><a href="/blog/site-para-doceria-case-docele-encanto/">Veja como o site da Docelê foi feito</a> ou abra o <a href="https://doceleencanto.com.br/" target="_blank" rel="noopener">doceleencanto.com.br</a>.</p>
          </div>
        </div>
        <figure class="kp-shot">
          <img src="/assets/img/docele-capa.webp" alt="Página inicial do site da Docelê Encanto, com docinhos de festa e botão para montar a caixa" width="1200" height="750" loading="lazy" decoding="async">
          <figcaption>doceleencanto.com.br, feito pela Kimera Co.</figcaption>
        </figure>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="et-t">
      <div class="container">
        <div class="kp-head">
          <h2 class="kp-h2" id="et-t">Como funciona</h2>
          <p class="kp-sub">Tudo pelo WhatsApp, sem reunião obrigatória.</p>
        </div>
        <div class="kp-grid kp-grid--4">
{cards_etapas}
        </div>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="faq-t">
      <div class="container">
        <div class="kp-head"><h2 class="kp-h2" id="faq-t">Perguntas frequentes</h2></div>
{g.faq_html(faq)}
      </div>
    </section>

{g.cta('Seu negócio com <em style="font-style:normal;color:var(--c-accent)">endereço próprio</em>', 'Manda uma mensagem contando o que você faz. A resposta vem pelo WhatsApp, com o valor e os próximos passos.', msg)}"""

    servico = {
        "@type": "Service",
        "@id": g.SITE + path + "#servico",
        "name": "Site Simples: site de uma página para pequeno negócio",
        "serviceType": "Criação de sites",
        "description": desc,
        "url": g.SITE + path,
        "provider": g.org_ref(),
        "areaServed": {"@type": "Country", "name": "Brasil"},
        "audience": {"@type": "BusinessAudience", "name": "Pequenos negócios e MEI"},
    }
    if OFERTA["preco"]:
        servico["offers"] = {"@type": "Offer", "price": str(OFERTA["preco"]), "priceCurrency": "BRL",
                             "availability": "https://schema.org/InStock", "url": g.SITE + path}
    graph = [
        {"@type": "WebPage", "@id": g.SITE + path, "url": g.SITE + path, "name": title, "description": desc,
         "inLanguage": "pt-BR", "isPartOf": {"@id": g.SITE + "/#website"}},
        g.breadcrumb_schema(trail),
        servico,
        g.faq_schema(faq),
    ]
    return g.page(path, title, desc, body, graph, wpp_msg=msg)


# ─── Blog ─────────────────────────────────────────────────────────
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro",
         "outubro", "novembro", "dezembro"]


def data_br(iso):
    a, m, d = iso.split("-")
    return f"{int(d)} de {MESES[int(m) - 1]} de {a}"


def minutos(html_txt):
    import re
    palavras = len(re.sub(r"<[^>]+>", " ", html_txt).split())
    return max(1, round(palavras / 200)), palavras


def corpo(post):
    return post["corpo"].replace("{PRECO}", frase_preco())


def gerar_post(g, post):
    E = g.E
    path = f"{BLOG}{post['slug']}/"
    trail = [("Início", "/"), ("Blog", BLOG), (post["curto"], path)]
    msg = "Olá! Li um texto no blog da Kimera Co. e quero saber do Site Simples."
    texto = corpo(post)
    mins, palavras = minutos(texto)
    faq = post.get("faq") or []
    faq_bloco = ""
    if faq:
        faq_bloco = f"""
    <section class="kp-section" aria-labelledby="faq-t">
      <div class="container">
        <div class="kp-head"><h2 class="kp-h2" id="faq-t">Perguntas frequentes</h2></div>
{g.faq_html(faq)}
      </div>
    </section>
"""
    outros = [p for p in POSTS if p["slug"] != post["slug"]]
    rel = "\n".join(f'          <li><a href="{BLOG}{p["slug"]}/">{E(p["curto"])}</a></li>' for p in outros)
    rel += '\n          <li><a href="/site-barato/">Site Simples</a></li>'
    rel += "".join(f'\n          <li><a href="{u}">{E(t)}</a></li>' for t, u in post.get("links", []))

    body = f"""    <article>
    <section class="kp-hero kp-hero--post" aria-labelledby="h1">
      <div class="container">
        {g.breadcrumb_html(trail)}
        <p class="kp-eyebrow">Blog · {E(post['categoria'])}</p>
        <h1 class="kp-h1" id="h1">{post['h1']}</h1>
        <p class="kp-lead">{E(post['lead'])}</p>
        <p class="kp-meta">Por Kimera Co. · <time datetime="{post['data']}">{data_br(post['data'])}</time> · {mins} min de leitura</p>
      </div>
    </section>

    <section class="kp-section kp-section--post">
      <div class="container">
        <div class="kp-prose kp-article">
{texto}
        </div>
        <aside class="kp-card kp-oferta" aria-label="Site Simples">
          <h2 class="kp-oferta-t">Precisa de um site de uma página?</h2>
          <p>O <a class="kp-link" href="/site-barato/">Site Simples</a> da Kimera tem preço fixo, domínio no seu nome e fica pronto em {E(OFERTA['prazo'])}.</p>
{g.acoes(msg, ('/site-barato/', 'Ver o Site Simples'))}
        </aside>
      </div>
    </section>
{faq_bloco}
    <section class="kp-section" aria-labelledby="mais-t">
      <div class="container">
        <div class="kp-head"><h2 class="kp-h2" id="mais-t">Continue lendo</h2></div>
        <ul class="kp-links">
{rel}
        </ul>
      </div>
    </section>
    </article>"""

    imagem = g.SITE + post.get("imagem", "/assets/img/og-kimera.jpg")
    posting = {
        "@type": "BlogPosting",
        "@id": g.SITE + path + "#post",
        "headline": post["titulo"],
        "description": post["desc"],
        "url": g.SITE + path,
        "mainEntityOfPage": {"@id": g.SITE + path},
        "datePublished": post["data"],
        "dateModified": post.get("atualizado", post["data"]),
        "inLanguage": "pt-BR",
        "wordCount": palavras,
        "image": imagem,
        "author": g.org_ref(),
        "publisher": g.org_ref(),
        "isPartOf": {"@id": g.SITE + BLOG + "#blog"},
        "about": {"@id": g.SITE + OFERTA_PATH + "#servico"},
    }
    graph = [
        {"@type": "WebPage", "@id": g.SITE + path, "url": g.SITE + path, "name": post["titulo"],
         "inLanguage": "pt-BR", "isPartOf": {"@id": g.SITE + "/#website"}},
        g.breadcrumb_schema(trail),
        posting,
    ]
    if faq:
        graph.append(g.faq_schema(faq))
    tt = post["titulo"] + " | Kimera Co."
    return g.page(path, tt if len(tt) <= 60 else post["titulo"], post["desc"], body, graph,
                  og_image=post.get("imagem", "/assets/img/og-kimera.jpg"), wpp_msg=msg, og_type="article")


def gerar_blog_hub(g):
    E = g.E
    path = BLOG
    trail = [("Início", "/"), ("Blog", path)]
    title = "Blog | Sites para Pequenos Negócios | Kimera Co."
    desc = "Textos para quem tem pequeno negócio e quer um site: quanto custa, o que precisa ter, como aparecer no Google e casos reais de sites que a Kimera fez."
    msg = "Olá! Vim pelo blog da Kimera Co. e quero saber do Site Simples."
    ordenados = sorted(POSTS, key=lambda p: p["data"], reverse=True)
    cards = "\n".join(
        f'''          <a class="kp-card kp-post" href="{BLOG}{p["slug"]}/">
            <span class="kp-num">{E(p["categoria"])} · {data_br(p["data"])}</span>
            <h2 class="kp-post-t">{E(p["curto"])}</h2>
            <p>{E(p["desc"])}</p>
          </a>''' for p in ordenados
    )
    body = f"""    <section class="kp-hero" aria-labelledby="h1">
      <div class="container">
        {g.breadcrumb_html(trail)}
        <p class="kp-eyebrow">Blog da Kimera</p>
        <h1 class="kp-h1" id="h1">Site para pequeno negócio, <em>direto ao ponto</em></h1>
        <p class="kp-lead">Quanto custa, o que precisa ter, como aparecer no Google e o que a gente aprendeu fazendo sites para confeitaria, salão, oficina e MEI.</p>
      </div>
    </section>

    <section class="kp-section" aria-label="Matérias">
      <div class="container">
        <div class="kp-grid kp-grid--posts">
{cards}
        </div>
        <p class="kp-sub" style="margin-top:var(--sp-40)">Quer um site de uma página com preço fixo? <a class="kp-link" href="/site-barato/">Conheça o Site Simples</a>.</p>
      </div>
    </section>

{g.cta('Bora tirar o seu site <em style="font-style:normal;color:var(--c-accent)">do papel</em>?', 'Conta o que você faz. A resposta vem pelo WhatsApp.', msg)}"""
    graph = [
        {"@type": "Blog", "@id": g.SITE + path + "#blog", "url": g.SITE + path, "name": "Blog da Kimera Co.",
         "description": desc, "inLanguage": "pt-BR", "publisher": g.org_ref(),
         "blogPost": [{"@id": g.SITE + f"{BLOG}{p['slug']}/#post"} for p in ordenados]},
        {"@type": "CollectionPage", "@id": g.SITE + path, "url": g.SITE + path, "name": title,
         "inLanguage": "pt-BR", "isPartOf": {"@id": g.SITE + "/#website"}, "mainEntity": {"@id": g.SITE + path + "#blog"}},
        g.breadcrumb_schema(trail),
    ]
    return g.page(path, title, desc, body, graph, wpp_msg=msg)


def gerar_blog(g):
    out = [("oferta", gerar_oferta(g)), ("blog", gerar_blog_hub(g))]
    for p in POSTS:
        out.append(("post", gerar_post(g, p)))
    return out
