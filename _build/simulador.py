"""Simulador de orçamento de site com prévia (/orcamento-de-site/).

A pessoa responde poucas perguntas, vê uma prévia do site com o nome, as cores e os serviços dela,
consulta o domínio .com.br (base pública do Registro.br, RDAP) e recebe o plano indicado com prazo
e custos conhecidos. O botão final manda tudo para o WhatsApp da Kimera.

Regras: nada de preço inventado. Os únicos valores mostrados são:
- Site Simples: OFERTA["preco"] (blog.py)
- Domínio .com.br: cerca de R$ 40 por ano (Registro.br)
- Hospedagem dos planos Essencial, Profissional e Premium: HOSPEDAGEM_MES (informado pelo Murilo em 17/12/2026)
Os planos maiores continuam "sob orçamento", como em planos.html.
Tudo roda no navegador; nada é enviado para servidor até a pessoa tocar no botão do WhatsApp.
"""
import json

PATH = "/orcamento-de-site/"
HOSPEDAGEM_MES = 30
DOMINIO_ANO = 40

SEGMENTOS = [
    ("doceria", "Doceria ou confeitaria", "Doces feitos com carinho para a sua festa", "Bolos|Docinhos de festa|Encomendas"),
    ("restaurante", "Restaurante, lanchonete ou marmitaria", "Comida boa, pedido fácil pelo WhatsApp", "Cardápio do dia|Marmitas|Entrega"),
    ("salao", "Salão, barbearia ou estética", "Seu horário marcado sem complicação", "Corte|Coloração|Manicure"),
    ("oficina", "Oficina ou autopeças", "Seu carro em boas mãos, com orçamento claro", "Mecânica geral|Revisão|Troca de óleo"),
    ("saude", "Clínica, consultório ou dentista", "Atendimento de saúde perto de você", "Consultas|Exames|Agendamento"),
    ("escritorio", "Escritório (contabilidade, advocacia, engenharia)", "Atendimento profissional para a sua empresa", "Consultoria|Abertura de empresa|Planejamento"),
    ("loja", "Loja ou comércio", "Os produtos que você procura, na sua cidade", "Produtos|Promoções|Entrega"),
    ("servicos", "Prestador de serviço (reformas, limpeza, técnico)", "Serviço bem feito, do orçamento à entrega", "Orçamento grátis|Serviços|Atendimento"),
    ("outro", "Outro tipo de negócio", "O que você precisa, perto de você", "Serviço 1|Serviço 2|Serviço 3"),
]

PLANOS = {
    "simples": dict(nome="Site Simples", prazo="até 7 dias úteis", url="/site-barato/",
                    resumo="Uma página com o que você faz, serviços, fotos, área de atendimento e botão de WhatsApp."),
    "essencial": dict(nome="Plano Essencial", prazo="até 15 dias", url="/planos.html",
                      resumo="Site com até 3 páginas, 1 e-mail profissional e 4 artes para redes sociais."),
    "profissional": dict(nome="Plano Profissional", prazo="até 21 dias", url="/planos.html",
                         resumo="Site com até 5 páginas, identidade visual básica, 3 e-mails profissionais e 8 artes."),
    "premium": dict(nome="Plano Premium", prazo="até 30 dias", url="/planos.html",
                    resumo="Site completo e personalizado, identidade visual com manual da marca, 15 artes e suporte por 3 meses."),
    "loja": dict(nome="Loja virtual", prazo="combinado no orçamento", url="/loja-virtual/",
                 resumo="Catálogo, carrinho e pagamento no site. O escopo muda muito de loja para loja."),
}

FAQ = [
    ("O valor que aparece é o preço final?", "Para o Site Simples, sim: o preço é fixo. Para os outros planos, o simulador mostra o plano indicado, o prazo e os custos que todo site tem (domínio e hospedagem). O valor do projeto é fechado na conversa pelo WhatsApp, depois de entender o que você precisa."),
    ("A prévia é o meu site pronto?", "Não. É um rascunho montado com as suas respostas, para você enxergar o caminho. O site de verdade é feito com as suas fotos, os seus textos e o layout pensado para o seu negócio."),
    ("Vocês guardam o que eu digito?", "Não. O simulador roda no seu navegador. Nada é enviado para a Kimera até você tocar no botão do WhatsApp, e aí vai só o resumo que você vê na tela."),
    ("Por que tem custo de domínio e hospedagem?", "O domínio é o endereço do site (seunegocio.com.br) e é pago por ano ao Registro.br, no seu nome. A hospedagem é onde o site fica no ar. No Site Simples o site é uma página estática e não tem mensalidade de hospedagem."),
    ("Preciso ter logo, textos e fotos?", "Não precisa ter tudo. Mande o que tiver. Se não tiver logo, os planos Profissional e Premium incluem identidade visual."),
]


def _opcoes():
    return "\n".join(f'                <option value="{k}">{n}</option>' for k, n, _, _ in SEGMENTOS)


def gerar_simulador(g):
    from blog import OFERTA
    E = g.E
    trail = [("Início", "/"), ("Orçamento de site", PATH)]
    title = "Orçamento de Site Grátis: Simule o Preço e Veja uma Prévia"
    desc = "Simule o orçamento do seu site em 1 minuto: veja uma prévia com o nome do seu negócio, consulte o domínio .com.br e descubra o plano, o prazo e os custos."
    dados = {
        "seg": {k: {"tag": t, "serv": s.split("|")} for k, _, t, s in SEGMENTOS},
        "planos": PLANOS, "preco": OFERTA.get("preco"), "hosp": HOSPEDAGEM_MES, "dom": DOMINIO_ANO,
        "wpp": g.WPP_NUM,
    }
    body = f"""    <section class="kp-hero" aria-labelledby="h1">
      <div class="container">
        {g.breadcrumb_html(trail)}
        <p class="kp-eyebrow">Grátis · sem cadastro · 1 minuto</p>
        <h1 class="kp-h1" id="h1">Orçamento de site: <em>simule e veja uma prévia</em></h1>
        <p class="kp-lead">Responda algumas perguntas sobre o seu negócio. Na hora você vê um rascunho do seu site, descobre se o domínio .com.br está livre e recebe o plano indicado, com prazo e custos.</p>

        <div class="ks-sim">
          <form class="ks-form" id="ks-form" novalidate>
            <fieldset>
              <legend>1. Seu negócio</legend>
              <label class="kp-campo"><span>Nome do negócio</span><input type="text" id="ks-nome" placeholder="Doces da Ana" maxlength="40" autocomplete="organization"></label>
              <label class="kp-campo"><span>O que você faz</span><select id="ks-seg">
{_opcoes()}
              </select></label>
              <label class="kp-campo"><span>Cidade</span><input type="text" id="ks-cidade" placeholder="Toledo" maxlength="40" autocomplete="address-level2"></label>
              <label class="kp-campo"><span>Seus 3 principais serviços ou produtos (separe por vírgula)</span><input type="text" id="ks-serv" placeholder="Bolos, Docinhos de festa, Encomendas" maxlength="120"></label>
              <label class="kp-campo"><span>Cor da sua marca</span><input type="color" id="ks-cor" value="#e11d2a"></label>
            </fieldset>
            <fieldset>
              <legend>2. O que o site precisa ter</legend>
              <div class="ks-opcoes" role="radiogroup" aria-label="Tamanho do site">
                <label><input type="radio" name="ks-tam" value="uma" checked><span><strong>Uma página com tudo</strong>O que você faz, serviços, fotos e WhatsApp.</span></label>
                <label><input type="radio" name="ks-tam" value="algumas"><span><strong>Algumas páginas</strong>Uma página para cada serviço ou área.</span></label>
                <label><input type="radio" name="ks-tam" value="completo"><span><strong>Site completo</strong>Muitas páginas, blog, portfólio, área de notícias.</span></label>
                <label><input type="radio" name="ks-tam" value="loja"><span><strong>Vender com pagamento no site</strong>Carrinho, frete e pagamento online.</span></label>
              </div>
              <label class="kp-check"><input type="checkbox" id="ks-logo"> Ainda não tenho logo e quero uma identidade visual</label>
              <label class="kp-campo"><span>Quantos e-mails profissionais (contato@seunegocio.com.br)?</span><select id="ks-email">
                <option value="0">Nenhum por enquanto</option><option value="1">1</option><option value="3">2 ou 3</option><option value="9">Mais de 3</option>
              </select></label>
            </fieldset>
            <fieldset>
              <legend>3. Seu domínio</legend>
              <label class="kp-campo"><span>Endereço que você quer</span><span class="ks-dom"><input type="text" id="ks-dom" placeholder="docesdaana" autocapitalize="none" spellcheck="false" maxlength="40"><em>.com.br</em></span></label>
              <div class="kp-actions"><button type="button" class="btn btn-secondary" id="ks-dom-btn">Ver se está livre</button></div>
              <p class="kp-tool-aviso" id="ks-dom-res" role="status" aria-live="polite"></p>
            </fieldset>
          </form>

          <div class="ks-lado">
            <div class="ks-celular" aria-label="Prévia do site">
              <div class="ks-barra"><span id="ks-url">seunegocio.com.br</span></div>
              <div class="ks-tela" id="ks-tela"></div>
            </div>
            <p class="kp-fonte">Prévia de rascunho, montada com as suas respostas.</p>
          </div>
        </div>

        <div class="ks-resultado" id="ks-resultado" aria-live="polite"></div>
        <p class="kp-fonte">Roda no seu navegador: nada é enviado para a Kimera até você tocar no botão do WhatsApp. A consulta de domínio vai direto à base pública do Registro.br.</p>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="como-t">
      <div class="container kp-split">
        <div><h2 class="kp-h2" id="como-t">Como o orçamento é calculado</h2></div>
        <div class="kp-prose">
          <p>O que mais muda o preço de um site é o tamanho dele, quem cria a marca e se tem venda com pagamento online. O simulador usa essas respostas para indicar o plano. Os custos que todo site tem também aparecem: o <strong>domínio .com.br</strong>, de cerca de R$ {DOMINIO_ANO} por ano no Registro.br, e a <strong>hospedagem</strong>, de R$ {HOSPEDAGEM_MES} por mês nos planos Essencial, Profissional e Premium.</p>
          <p>Para quem precisa de uma página só, o <a class="kp-link" href="/site-barato/">Site Simples</a> tem preço fixo{(" de R$ " + str(OFERTA["preco"])) if OFERTA.get("preco") else ""} e não tem mensalidade de hospedagem. Os outros planos têm o valor fechado na conversa, depois de entender o que você precisa. A explicação completa do que pesa no preço está no guia <a class="kp-link" href="/quanto-custa-um-site/">quanto custa um site</a>.</p>
        </div>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="dom-t">
      <div class="container kp-split">
        <div><h2 class="kp-h2" id="dom-t">Domínio: registre no seu nome</h2></div>
        <div class="kp-prose">
          <p>Se o domínio aparecer livre, não deixe para depois: o registro é de quem pedir primeiro. Ele deve ficar no seu CPF ou no CNPJ do negócio, nunca no nome de quem faz o site. Veja <a class="kp-link" href="/blog/como-registrar-dominio-com-br/">como registrar um domínio .com.br</a> ou teste outros nomes na <a class="kp-link" href="/ferramentas/consultar-dominio/">consulta de domínio</a>.</p>
        </div>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="faq-t">
      <div class="container">
        <div class="kp-head"><h2 class="kp-h2" id="faq-t">Perguntas frequentes</h2></div>
{g.faq_html(FAQ)}
      </div>
    </section>
<script>var KS={json.dumps(dados, ensure_ascii=False)};</script>
<script src="/assets/js/simulador.js?v=20261217" defer></script>"""
    graph = [
        {"@type": "WebPage", "@id": g.SITE + PATH, "url": g.SITE + PATH, "name": title, "description": desc,
         "inLanguage": "pt-BR", "isPartOf": {"@id": g.SITE + "/#website"}},
        {"@type": "WebApplication", "name": "Simulador de orçamento de site", "url": g.SITE + PATH,
         "applicationCategory": "BusinessApplication", "operatingSystem": "Qualquer (navegador)",
         "isAccessibleForFree": True, "inLanguage": "pt-BR",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "BRL"}, "provider": g.org_ref()},
        g.breadcrumb_schema(trail),
        g.faq_schema(FAQ),
    ]
    return [("simulador", g.page(PATH, title, desc, body, graph,
                                 wpp_msg="Olá! Vim pelo simulador de orçamento da Kimera Co."))]
