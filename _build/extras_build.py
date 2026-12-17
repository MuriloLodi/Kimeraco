"""Páginas por segmento, guia de preço e página de freelancer. Chamado por gerar.py."""
from segmentos import SEGMENTOS

HUB = "/segmentos/"


def _cards(g, itens, num=False):
    E = g.E
    out = []
    for i, (t, d) in enumerate(itens):
        n = f'<span class="kp-num">{i + 1:02d}</span>' if num else ""
        out.append(f'          <div class="kp-card">{n}<h3>{E(t)}</h3><p>{E(d)}</p></div>')
    return "\n".join(out)


def _lis(itens):
    return "\n".join(f"            <li>{i}</li>" for i in itens)


def _prose(ps):
    return "\n".join(f"          <p>{p}</p>" for p in ps)


def _outros_segmentos(g, atual=None):
    E = g.E
    return "\n".join(
        f'          <li><a href="/{s["slug"]}/">Site para {E(s["nome"].lower())}</a></li>'
        for s in SEGMENTOS if s["slug"] != atual
    )


def gerar_segmento(g, s):
    E = g.E
    path = f"/{s['slug']}/"
    trail = [("Início", "/"), ("Sites por segmento", HUB), (s["nome"], path)]
    msg = f"Olá! Vim pelo site da Kimera Co. Tenho um(a) {s['singular']} e quero um orçamento de site."
    figura = ""
    if s.get("imagem"):
        src, alt, cap = s["imagem"]
        figura = f"""        <figure class="kp-figure" style="margin-bottom:var(--sp-20)">
          <img src="{src}" alt="{E(alt)}" width="960" height="720" loading="lazy" decoding="async">
          <figcaption>{E(cap)}</figcaption>
        </figure>"""
    servicos = "\n".join(f'          <li><a href="/{x["slug"]}/">{E(x["menu"])}</a></li>' for x in g.SERVICOS)
    body = f"""    <section class="kp-hero" aria-labelledby="h1">
      <div class="container">
        {g.breadcrumb_html(trail)}
        <p class="kp-eyebrow">Site para {E(s['nome'].lower())}</p>
        <h1 class="kp-h1" id="h1">{s['h1']}</h1>
        <p class="kp-lead">{E(s['lead'])}</p>
{g.acoes(msg)}
        <ul class="kp-badges">
          <li>Atendimento 100% online</li>
          <li>Todo o Brasil</li>
          <li>Orçamento pelo WhatsApp</li>
        </ul>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="ctx-t">
      <div class="container kp-split">
        <div><h2 class="kp-h2" id="ctx-t">Como o cliente escolhe um(a) {E(s['singular'])}</h2></div>
        <div class="kp-prose">
{_prose(s['contexto'])}
        </div>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="est-t">
      <div class="container">
        <div class="kp-head">
          <h2 class="kp-h2" id="est-t">As páginas que o site precisa ter</h2>
          <p class="kp-sub">Ponto de partida que ajustamos ao seu caso na conversa inicial.</p>
        </div>
        <div class="kp-grid">
{_cards(g, s['estrutura'], num=True)}
        </div>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="reg-t">
      <div class="container kp-split">
        <div>
{figura}
          <div class="kp-card">
            <h3>{E(s['regras_titulo'])}</h3>
            <ul class="kp-list" style="margin-top:var(--sp-20)">
{_lis(s['regras'])}
            </ul>
          </div>
        </div>
        <div>
          <h2 class="kp-h2" id="reg-t">Erros comuns que fazem perder cliente</h2>
          <ul class="kp-list" style="margin-top:var(--sp-24)">
{_lis(s['erros'])}
          </ul>
          <div class="kp-prose" style="margin-top:var(--sp-32)"><p><strong>Qual plano escolher:</strong> {E(s['plano'])} {'<a href="/site-barato/">Conheça o Site Simples</a> ou <a href="/planos.html">veja os planos</a>.' if s.get('oferta') else '<a href="/planos.html">Ver planos</a>.'}</p></div>
        </div>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="faq-t">
      <div class="container">
        <div class="kp-head"><h2 class="kp-h2" id="faq-t">Perguntas frequentes</h2></div>
{g.faq_html(s['faq'])}
      </div>
    </section>

    <section class="kp-section" aria-labelledby="mais-t">
      <div class="container">
        <div class="kp-head">
          <h2 class="kp-h2" id="mais-t">Outros segmentos e serviços</h2>
          <p class="kp-sub">Também atendemos por região: <a class="kp-link" href="/criacao-de-sites/">veja como funciona em cada estado</a>.</p>
        </div>
        <ul class="kp-links">
{_outros_segmentos(g, s['slug'])}
        </ul>
        <div class="kp-region">
          <h3>Serviços</h3>
          <ul class="kp-links">
{servicos}
          </ul>
        </div>
      </div>
    </section>

{g.cta(f'Vamos fazer o site do seu <em style="font-style:normal;color:var(--c-accent)">{E(s["singular"])}</em>?', 'Conta como funciona o seu negócio. A resposta vem pelo WhatsApp, com caminho e valor.', msg)}"""
    graph = [
        {"@type": "WebPage", "@id": g.SITE + path, "url": g.SITE + path, "name": s["title"], "description": s["desc"],
         "inLanguage": "pt-BR", "isPartOf": {"@id": g.SITE + "/#website"}},
        g.breadcrumb_schema(trail),
        {"@type": "Service", "name": f"Criação de site para {s['nome'].lower()}", "serviceType": "Criação de sites",
         "audience": {"@type": "BusinessAudience", "name": s["nome"]},
         "provider": g.org_ref(), "areaServed": {"@type": "Country", "name": "Brasil"}, "url": g.SITE + path},
        g.faq_schema(s["faq"]),
    ]
    return g.page(path, s["title"], s["desc"], body, graph, wpp_msg=msg)


def gerar_hub_segmentos(g):
    E = g.E
    path = HUB
    trail = [("Início", "/"), ("Sites por segmento", path)]
    title = "Sites por Segmento: Confeitarias, Salões, MEI, Clínicas e Mais | Kimera Co."
    desc = "Sites pensados para cada tipo de negócio: confeitarias, salões, MEI, oficinas, restaurantes, clínicas, dentistas, psicólogos, advogados, contabilidade e imobiliárias."
    msg = "Olá! Vim pelo site da Kimera Co. e quero um orçamento de site."
    cards = "\n".join(
        f'          <a class="kp-card" href="/{s["slug"]}/" style="display:block"><h3>Site para {E(s["nome"].lower())}</h3><p>{E(s["lead"].split(". ")[0])}.</p></a>'
        for s in SEGMENTOS
    )
    body = f"""    <section class="kp-hero" aria-labelledby="h1">
      <div class="container">
        {g.breadcrumb_html(trail)}
        <p class="kp-eyebrow">Sites por segmento</p>
        <h1 class="kp-h1" id="h1">Cada tipo de negócio <em>pede um site diferente</em></h1>
        <p class="kp-lead">Um escritório de advocacia segue as regras da OAB, uma clínica precisa do CRM à vista, um restaurante vive do cardápio no celular. Escolha o seu segmento e veja o que funciona no seu caso.</p>
{g.acoes(msg)}
      </div>
    </section>

    <section class="kp-section" aria-labelledby="seg-t">
      <div class="container">
        <div class="kp-head"><h2 class="kp-h2" id="seg-t">Escolha o seu segmento</h2></div>
        <div class="kp-grid">
{cards}
        </div>
        <p class="kp-sub" style="margin-top:var(--sp-40)">Seu segmento não está na lista? A gente atende qualquer tipo de empresa. <a class="kp-link" href="{E(g.wpp(msg))}" target="_blank" rel="noopener noreferrer">Chama no WhatsApp</a>.</p>
      </div>
    </section>

{g.cta('Seu negócio, <em style="font-style:normal;color:var(--c-accent)">seu site</em>', 'Conta o que sua empresa faz. A resposta vem pelo WhatsApp.', msg)}"""
    graph = [
        {"@type": "CollectionPage", "@id": g.SITE + path, "url": g.SITE + path, "name": title, "description": desc,
         "inLanguage": "pt-BR", "isPartOf": {"@id": g.SITE + "/#website"},
         "hasPart": [{"@type": "WebPage", "url": g.SITE + f"/{s['slug']}/", "name": s["title"]} for s in SEGMENTOS]},
        g.breadcrumb_schema(trail),
    ]
    return g.page(path, title, desc, body, graph, wpp_msg=msg)


PRECO_FAQ = [
    ("Quanto custa um site simples?", "Depende do que \"simples\" significa no seu caso: quantas páginas, quem escreve os textos, se entra identidade visual. Para quem precisa de uma página só, a Kimera tem o Site Simples, de uma página, com preço fixo. Para o resto, você conta o que precisa e recebe uma proposta com valor fechado. Fora a criação, há o domínio, de cerca de R$ 40 por ano no Registro.br para .com.br."),
    ("Quanto custa manter um site por mês?", "Depende de como ele foi feito. Sites estáticos podem ficar em hospedagens gratuitas ou baratas; sites com painel ou loja têm mensalidade de hospedagem ou de plataforma. Se quiser terceirizar atualizações e suporte, existe a manutenção mensal, orçada conforme o site."),
    ("Por que um site custa tão diferente de um lugar para outro?", "Porque o preço junta coisas diferentes: tema pronto ou design exclusivo, quem escreve os textos, quantas páginas, se tem loja, integrações, SEO e suporte. Dois orçamentos só são comparáveis quando incluem as mesmas coisas."),
    ("Site feito em Wix ou construtor pronto é mais barato?", "A mensalidade pode parecer menor, mas você paga para sempre, fica preso à plataforma e o resultado costuma ser mais lento e genérico. Para quem quer só testar uma ideia pode servir; para empresa que quer aparecer no Google, um site próprio costuma compensar."),
    ("Loja virtual custa quanto?", "Loja virtual tem orçamento próprio, porque o valor muda com a plataforma (Shopify, WooCommerce ou sob medida), o número de produtos e as integrações. Fora a criação, existe a mensalidade da plataforma e as taxas do meio de pagamento."),
    ("Quanto tempo leva para fazer um site?", "Na Kimera, de 15 a 30 dias, conforme o tamanho do projeto. O que mais atrasa costuma ser a espera por textos, fotos e aprovações, então ter esse material em mãos encurta o prazo."),
    ("Vale a pena escolher o orçamento mais barato?", "Só se ele incluir o que você precisa. Um site barato que não aparece no Google, demora para abrir no celular ou deixa o domínio no nome de outra pessoa acaba saindo caro. Compare o que está incluso antes de comparar o valor."),
    ("O que devo mandar para pedir um orçamento de site?", "O que sua empresa faz, quem é o seu cliente, quais páginas você imagina, se já tem logo, textos e fotos, e um ou dois sites de que você gosta. Com isso dá para fechar escopo e valor sem ficar no chute."),
    ("Como peço um orçamento na Kimera?", "Pelo WhatsApp: conte o que sua empresa faz, o que precisa no site e se já tem logo, textos e fotos. A resposta vem com escopo, prazo e valor fechado. O pagamento é 50% na entrada e 50% na entrega, por Pix, transferência ou cartão."),
]


def gerar_guia_preco(g):
    E = g.E
    path = "/quanto-custa-um-site/"
    trail = [("Início", "/"), ("Quanto custa um site", path)]
    title = "Quanto Custa Fazer um Site em 2026? Custos e Orçamento | Kimera Co."
    desc = "Quanto custa fazer um site em 2026: o que pesa no preço de cada tipo de site, os custos fixos (domínio, hospedagem, e-mail), custos escondidos e como pedir um orçamento certo."
    msg = "Olá! Li o guia no site da Kimera Co. e quero um orçamento para o meu site."
    tabela = [
        ("Domínio .com.br", "Cerca de R$ 40 por ano", "Registro direto no Registro.br, no seu CPF ou CNPJ."),
        ("Hospedagem", "De gratuita a mensalidade", "Site estático pode ficar em hospedagem gratuita; site com painel ou loja precisa de servidor ou plataforma paga."),
        ("E-mail profissional", "Varia por provedor", "Google Workspace e Microsoft 365 cobram por conta; algumas hospedagens incluem caixas."),
        ("Criação do site", "Pagamento único, sob orçamento", "Muda com número de páginas, textos, identidade visual, integrações e suporte."),
        ("Manutenção", "Opcional, mensal", "Atualizações de conteúdo, backup, correções e suporte, para quem não quer mexer no site."),
    ]
    linhas = "\n".join(
        f"            <tr><th scope=\"row\">{E(a)}</th><td>{E(b)}</td><td>{E(c)}</td></tr>" for a, b, c in tabela
    )
    fatores = [
        ("Design exclusivo ou tema pronto", "Tema pronto é mais barato e mais rápido, mas fica com a cara de outros sites. Design exclusivo leva mais horas e diferencia a marca."),
        ("Número de páginas", "Cada página tem texto, layout e SEO próprios. Um site de 3 páginas e um de 15 são projetos bem diferentes."),
        ("Quem escreve os textos", "Texto pronto do cliente barateia. Copy escrita para vender e para o Google exige trabalho a mais."),
        ("Loja e integrações", "Pagamento, frete, nota fiscal, sistema de agenda ou ERP aumentam o escopo."),
        ("SEO e velocidade", "Fazer o site carregar rápido e estar pronto para o Google exige cuidado técnico que nem todo orçamento inclui."),
        ("Suporte depois da entrega", "Alguns preços baixos não incluem nenhum ajuste depois que o site vai ao ar."),
    ]
    checklist = [
        "O design é <strong>exclusivo</strong> ou é um tema pronto adaptado?",
        "Quantas páginas estão incluídas e quem escreve os textos?",
        "Domínio e hospedagem ficam no <strong>seu</strong> nome?",
        "O site sai otimizado para o Google (títulos, velocidade, Search Console)?",
        "Quantas rodadas de ajuste estão incluídas antes da entrega?",
        "O que acontece depois que o site vai ao ar: tem suporte? Por quanto tempo?",
        "Tem contrato com escopo, prazo e forma de pagamento?",
    ]
    lis = "\n".join(f"            <li>{i}</li>" for i in checklist)
    tipos = [
        ("Site de uma página", "/site-barato/", "MEI e pequeno negócio que está começando", "Modelo pronto adaptado à sua marca, uma página só e texto a partir de um questionário. Na Kimera é o Site Simples, com preço fixo.", "Menor"),
        ("Landing page", "/landing-page/", "Quem vende um produto ou serviço só, ou roda anúncio", "Uma página longa. Pesam a copy de venda, a velocidade e a integração com WhatsApp, formulário ou pixel de anúncio.", "Menor"),
        ("Site institucional", "/site-institucional/", "Empresa que quer ser encontrada e passar confiança", "Número de páginas, quem escreve os textos e se entra identidade visual junto.", "Intermediário"),
        ("Site com blog", "/servicos.html", "Quem quer atrair visita pelo Google com conteúdo", "Painel para publicar, modelo de artigo e os primeiros textos, se forem escritos por nós.", "Intermediário"),
        ("Loja virtual", "/loja-virtual/", "Quem vende online com carrinho e pagamento", "Plataforma, quantidade de produtos cadastrados, frete, meio de pagamento e integrações.", "Maior"),
    ]
    linhas_tipos = "\n".join(
        f'            <tr><th scope="row"><a href="{u}">{E(t)}</a></th><td>{E(p)}</td><td>{E(o)}</td><td>{E(r)}</td></tr>'
        for t, u, p, o, r in tipos
    )
    armadilhas = [
        "<strong>Domínio no nome da agência.</strong> Se o registro não está no seu CPF ou CNPJ, trocar de fornecedor vira dor de cabeça.",
        "<strong>Mensalidade obrigatória para o site continuar no ar.</strong> Pergunte se dá para levar o site para outra hospedagem e o que acontece se você parar de pagar.",
        "<strong>Fidelidade e multa.</strong> Contratos de 12 ou 24 meses aparecem escondidos em planos com entrada baixa.",
        "<strong>Ajuste cobrado à parte.</strong> Algumas propostas não incluem nenhuma rodada de alteração antes da entrega.",
        "<strong>Texto e foto por sua conta, sem aviso.</strong> Se a proposta não diz quem produz o conteúdo, o site pode ficar parado esperando por você.",
        "<strong>Site que ninguém acha.</strong> Sem títulos, velocidade e Search Console, o site existe, mas não aparece no Google.",
    ]
    lis_armadilhas = "\n".join(f"            <li>{i}</li>" for i in armadilhas)
    pedido = [
        ("O que a empresa faz", "Uma ou duas frases sobre o que você vende e em que cidade ou região atende."),
        ("Quem é o seu cliente", "Quem compra de você e o que essa pessoa procura antes de chamar."),
        ("Páginas que você imagina", "Pode ser uma lista simples: início, serviços, sobre, contato. A gente ajusta depois."),
        ("O material que já existe", "Logo, textos, fotos, Instagram. Quanto mais pronto, menor o escopo."),
        ("Sites de referência", "Um ou dois sites de que você gosta, de qualquer ramo. Ajuda a acertar o estilo."),
        ("Prazo", "Se existe uma data, como uma inauguração ou uma campanha, avise logo no começo."),
    ]
    body = f"""    <section class="kp-hero" aria-labelledby="h1">
      <div class="container">
        {g.breadcrumb_html(trail)}
        <p class="kp-eyebrow">Guia · atualizado em 2026</p>
        <h1 class="kp-h1" id="h1">Quanto custa <em>fazer um site</em> em 2026?</h1>
        <p class="kp-lead">Resposta honesta: depende do que entra no projeto. Um site de três páginas com texto pronto e um site completo com identidade visual e loja são trabalhos muito diferentes. Este guia mostra o que pesa no preço de cada tipo de site, os custos que aparecem depois e como pedir um orçamento que dê para comparar.</p>
{g.acoes(msg)}
        <dl class="kp-facts">
          <div class="kp-fact"><dt>Criação</dt><dd>Pagamento único, sob orçamento</dd></div>
          <div class="kp-fact"><dt>Domínio .com.br</dt><dd>Cerca de R$ 40 por ano</dd></div>
          <div class="kp-fact"><dt>Prazo comum</dt><dd>De 15 a 30 dias</dd></div>
          <div class="kp-fact"><dt>Pagamento</dt><dd>50% na entrada, 50% na entrega</dd></div>
        </dl>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="res-t">
      <div class="container kp-split">
        <div><h2 class="kp-h2" id="res-t">A resposta curta</h2></div>
        <div class="kp-prose">
          <p>O preço de um site é a soma de duas partes. A primeira é a <strong>criação</strong>, paga uma vez, que muda conforme o tipo de site, o número de páginas, quem escreve os textos e o que precisa ser integrado. A segunda são os <strong>custos de manter o site no ar</strong>: domínio, hospedagem e, se você quiser, e-mail profissional e manutenção.</p>
          <p>Por isso a mesma pergunta recebe respostas tão diferentes. Um orçamento só faz sentido quando diz o que está incluso. Mais abaixo tem uma lista de perguntas para fazer antes de fechar com qualquer pessoa, inclusive com a gente.</p>
          <p>Para ter uma ideia rápida do seu caso, use o <a class="kp-link" href="/orcamento-de-site/">simulador de orçamento de site</a>: em um minuto ele organiza o seu pedido, mostra o prazo estimado e uma prévia do site com o nome do seu negócio, e manda tudo para o orçamento no WhatsApp.</p>
        </div>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="tip-t">
      <div class="container">
        <div class="kp-head">
          <h2 class="kp-h2" id="tip-t">Quanto custa cada tipo de site</h2>
          <p class="kp-sub">O tipo de site é o que mais mexe no valor. A última coluna compara os tipos entre si, do menor investimento ao maior.</p>
        </div>
        <div class="kp-table-wrap">
          <table class="kp-table">
            <thead><tr><th scope="col">Tipo</th><th scope="col">Para quem</th><th scope="col">O que pesa no preço</th><th scope="col">Investimento</th></tr></thead>
            <tbody>
{linhas_tipos}
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="tab-t">
      <div class="container">
        <div class="kp-head">
          <h2 class="kp-h2" id="tab-t">Os custos de ter um site, item por item</h2>
          <p class="kp-sub">Alguns são fixos e pagos direto por você; a criação é o que varia de um projeto para outro.</p>
        </div>
        <div class="kp-table-wrap">
          <table class="kp-table">
            <thead><tr><th scope="col">Item</th><th scope="col">Como é cobrado</th><th scope="col">Observação</th></tr></thead>
            <tbody>
{linhas}
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="fat-t">
      <div class="container">
        <div class="kp-head">
          <h2 class="kp-h2" id="fat-t">O que faz o preço de um site subir ou descer</h2>
          <p class="kp-sub">Antes de comparar dois orçamentos, confira se eles incluem as mesmas coisas.</p>
        </div>
        <div class="kp-grid">
{_cards(g, fatores, num=True)}
        </div>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="chk-t">
      <div class="container kp-split">
        <div>
          <h2 class="kp-h2" id="chk-t">7 perguntas para fazer antes de fechar qualquer orçamento</h2>
          <p class="kp-sub">Servem para a Kimera e para qualquer outro profissional. Se a resposta não estiver no orçamento, pergunte.</p>
        </div>
        <ul class="kp-list">
{lis}
        </ul>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="arm-t">
      <div class="container kp-split">
        <div>
          <h2 class="kp-h2" id="arm-t">Custos escondidos que aparecem depois</h2>
          <p class="kp-sub">O valor de entrada baixo às vezes esconde um custo que só aparece meses depois.</p>
        </div>
        <ul class="kp-list">
{lis_armadilhas}
        </ul>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="ped-t">
      <div class="container">
        <div class="kp-head">
          <h2 class="kp-h2" id="ped-t">Como pedir um orçamento de site e receber um valor certo</h2>
          <p class="kp-sub">Quanto mais claro o pedido, mais exato o orçamento. Mande isto para qualquer profissional e compare as respostas.</p>
        </div>
        <div class="kp-grid">
{_cards(g, pedido, num=True)}
        </div>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="diy-t">
      <div class="container kp-split">
        <div><h2 class="kp-h2" id="diy-t">Fazer sozinho ou contratar?</h2></div>
        <div class="kp-prose">
          <p><strong>Fazer sozinho</strong> num construtor como Wix ou similares custa pouco para começar e serve para testar uma ideia. Em troca, você paga a mensalidade enquanto o site existir, gasta horas aprendendo a ferramenta e costuma ficar com um site mais lento e parecido com muitos outros.</p>
          <p><strong>Contratar</strong> custa mais no começo, mas o site sai pensado para o seu cliente, rápido no celular e pronto para o Google, com domínio e hospedagem no seu nome. Para empresa que quer receber contato pelo site, essa costuma ser a conta que fecha.</p>
          <p>Se você já tem um site e só precisa que alguém cuide dele, veja a <a href="/manutencao-de-sites/">manutenção de sites</a>. Para e-mail com o nome da empresa, veja <a href="/email-profissional/">e-mail profissional</a>.</p>
        </div>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="ex-t">
      <div class="container kp-split">
        <div><h2 class="kp-h2" id="ex-t">Três projetos, três escopos</h2></div>
        <div class="kp-prose">
          <p><strong>Psicóloga que atende online.</strong> Início, sobre e contato, com 1 e-mail profissional e algumas artes para o Instagram. Projeto enxuto, pronto em cerca de duas semanas.</p>
          <p><strong>Escritório de contabilidade.</strong> Até 5 páginas (início, serviços, abertura de empresa, sobre e contato), identidade visual básica, e-mails da equipe, Google Analytics e WhatsApp integrado.</p>
          <p><strong>Clínica com várias especialidades.</strong> Uma página por especialidade, identidade visual com manual da marca, artes para redes sociais e suporte prioritário nos primeiros meses.</p>
          <p>Cada um recebe uma proposta diferente, com valor fechado antes de começar. Veja o que vem em cada pacote na página de <a href="/planos.html">planos</a>.</p>
        </div>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="faq-t">
      <div class="container">
        <div class="kp-head"><h2 class="kp-h2" id="faq-t">Perguntas sobre preço e orçamento</h2></div>
{g.faq_html(PRECO_FAQ)}
      </div>
    </section>

{g.cta('Quer saber quanto fica <em style="font-style:normal;color:var(--c-accent)">o seu site</em>?', 'Manda o que sua empresa faz e o que precisa. A resposta vem pelo WhatsApp com escopo, prazo e valor fechado.', msg)}"""
    graph = [
        {"@type": "Article", "@id": g.SITE + path + "#artigo", "headline": "Quanto custa fazer um site em 2026?",
         "description": desc, "inLanguage": "pt-BR", "url": g.SITE + path, "datePublished": "2026-11-21",
         "dateModified": "2026-12-02",  # mude quando reescrever o guia
         "author": g.org_ref(), "publisher": g.org_ref(),
         "image": g.SITE + "/assets/img/og-kimera.jpg", "mainEntityOfPage": g.SITE + path},
        g.breadcrumb_schema(trail),
        g.faq_schema(PRECO_FAQ),
    ]
    return g.page(path, title, desc, body, graph, wpp_msg=msg)


FREELA_FAQ = [
    ("É melhor contratar freelancer ou agência para fazer site?", "Depende do projeto. Freelancer costuma ser mais barato e mais próximo, mas pode faltar processo e suporte. Agência tem estrutura, mas costuma custar mais e o projeto passa por várias pessoas. A Kimera fica no meio: você fala direto com quem faz, com contrato, prazo e suporte definidos."),
    ("Como saber se um freelancer de sites é confiável?", "Peça portfólio com sites no ar, confira se eles carregam rápido no celular, peça contrato com escopo e prazo, e confirme que domínio e hospedagem ficam no seu nome. Desconfie de quem fica com os acessos."),
    ("Freelancer de sites atende cliente de outra cidade?", "Atende. Site não precisa de visita: briefing, aprovação e entrega acontecem online. A Kimera tem base em Toledo (PR) e atende o Brasil inteiro assim."),
    ("Quanto cobra um freelancer para fazer um site?", "Varia muito com experiência e escopo. Na Kimera o valor é fechado antes de começar, depois de uma conversa sobre o que você precisa. Veja o guia de quanto custa um site para saber o que comparar entre orçamentos."),
    ("Os acessos do site ficam comigo?", "Sim. Domínio e hospedagem ficam no seu nome desde o começo. Você não fica refém de ninguém."),
]


def gerar_freelancer(g):
    E = g.E
    path = "/freelancer-de-sites/"
    trail = [("Início", "/"), ("Freelancer de sites", path)]
    title = "Freelancer de Criação de Sites com Contrato e Suporte | Kimera Co."
    desc = "Procurando freelancer para criar seu site? Na Kimera você fala direto com quem faz, com contrato, prazo, valor fechado e suporte. Atendimento online para todo o Brasil."
    msg = "Olá! Vim pelo site da Kimera Co. e procuro alguém para fazer o site da minha empresa."
    comp = [
        ("Freelancer comum", "Costuma cobrar menos e ter contato direto. O risco é sumir no meio do projeto, não ter contrato ou ficar com os acessos do seu site."),
        ("Agência grande", "Processo e equipe completos. Em compensação, custa mais e o projeto passa por atendimento, gerente e só depois por quem executa."),
        ("Kimera Co.", "Contato direto com quem desenha e programa, mas com contrato, prazo, valor fechado no orçamento, portfólio no ar e suporte depois da entrega."),
    ]
    checklist = [
        "Portfólio com sites <strong>no ar</strong>, não só imagens.",
        "Contrato com escopo, prazo e valor por escrito.",
        "Domínio e hospedagem registrados no <strong>seu</strong> nome.",
        "Layout apresentado para aprovação antes da programação.",
        "Site testado no celular e com velocidade boa no Lighthouse.",
        "Combinado claro sobre ajustes e suporte depois da entrega.",
    ]
    body = f"""    <section class="kp-hero" aria-labelledby="h1">
      <div class="container">
        {g.breadcrumb_html(trail)}
        <p class="kp-eyebrow">Freelancer de sites</p>
        <h1 class="kp-h1" id="h1">Freelancer de sites, <em>com a segurança de uma empresa</em></h1>
        <p class="kp-lead">Você quer falar direto com quem vai fazer o seu site, sem intermediário e sem o custo de uma agência grande. Mas também quer contrato, prazo e alguém que responda depois da entrega. É assim que a Kimera trabalha, com atendimento online para qualquer cidade do Brasil.</p>
{g.acoes(msg, ('/portfolio.html', 'Ver portfólio'))}
      </div>
    </section>

    <section class="kp-section" aria-labelledby="cmp-t">
      <div class="container">
        <div class="kp-head"><h2 class="kp-h2" id="cmp-t">Freelancer, agência ou Kimera?</h2></div>
        <div class="kp-grid">
{_cards(g, comp)}
        </div>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="chk-t">
      <div class="container kp-split">
        <div>
          <h2 class="kp-h2" id="chk-t">Checklist antes de contratar qualquer pessoa para fazer seu site</h2>
          <p class="kp-sub">Vale para a Kimera e para qualquer outro profissional.</p>
        </div>
        <ul class="kp-list">
{_lis(checklist)}
        </ul>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="como-t">
      <div class="container">
        <div class="kp-head"><h2 class="kp-h2" id="como-t">Como funciona com a Kimera</h2></div>
        <div class="kp-grid kp-grid--4">
{_cards(g, g.ETAPAS_REMOTO, num=True)}
        </div>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="faq-t">
      <div class="container">
        <div class="kp-head"><h2 class="kp-h2" id="faq-t">Perguntas frequentes</h2></div>
{g.faq_html(FREELA_FAQ)}
        <p class="kp-sub" style="margin-top:var(--sp-32)">Quer comparar valores? Leia o guia <a class="kp-link" href="/quanto-custa-um-site/">quanto custa um site</a> ou veja os <a class="kp-link" href="/segmentos/">sites por segmento</a>.</p>
      </div>
    </section>

{g.cta('Fale direto <em style="font-style:normal;color:var(--c-accent)">com quem faz</em>', 'Manda uma mensagem contando o que sua empresa precisa. A resposta vem pelo WhatsApp.', msg)}"""
    graph = [
        {"@type": "WebPage", "@id": g.SITE + path, "url": g.SITE + path, "name": title, "description": desc,
         "inLanguage": "pt-BR", "isPartOf": {"@id": g.SITE + "/#website"}},
        g.breadcrumb_schema(trail),
        {"@type": "Service", "name": "Criação de sites", "serviceType": "Criação de sites", "provider": g.org_ref(),
         "areaServed": {"@type": "Country", "name": "Brasil"}, "url": g.SITE + path},
        g.faq_schema(FREELA_FAQ),
    ]
    return g.page(path, title, desc, body, graph, wpp_msg=msg)


def gerar_extras(g):
    out = [("hub-seg", gerar_hub_segmentos(g))]
    for s in SEGMENTOS:
        out.append(("segmento", gerar_segmento(g, s)))
    out.append(("guia", gerar_guia_preco(g)))
    out.append(("freela", gerar_freelancer(g)))
    return out
