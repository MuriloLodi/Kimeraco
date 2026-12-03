# Matérias do blog. Cada item vira /blog/<slug>/.
# "corpo" é HTML. {PRECO} vira " por R$ X" quando o preço do Site Simples estiver definido em blog.py, ou some.
# Regras: sem promessa de ganho em R$, sem inventar número, toda matéria liga para /site-barato/.

POSTS = [
    dict(
        slug="site-por-100-reais",
        curto="Site por 100 reais existe?",
        titulo="Site por 100 Reais Existe? O que Esperar de um Site Barato",
        h1="Site por 100 reais existe? <em>O que dá para esperar</em> de um site barato",
        desc="Site por 100 reais existe, mas tem limite. Veja o que vem nesse preço, os custos que ficam por fora e o que perguntar antes de pagar.",
        lead="Existe, e não é golpe por si só. Mas o valor do anúncio quase nunca conta a história toda. Veja o que cabe nesse preço e onde estão as pegadinhas.",
        categoria="Preço",
        data="2026-12-02",
        links=[("Quanto custa um site", "/quanto-custa-um-site/"), ("Site para MEI", "/site-para-mei/")],
        corpo="""          <p>Basta pesquisar <strong>site por 100 reais</strong> no Google para achar anúncio no Mercado Livre, no Fiverr e em grupo de Facebook. Então existe. O que você precisa descobrir é o que vem nesse preço e o que acontece com o site depois que você paga.</p>
          <p>A Kimera faz sites para pequenos negócios e também tem uma oferta nessa faixa de preço, o <a href="/site-barato/">Site Simples</a>. Por isso dá para falar dos dois lados: onde um site barato economiza de forma honesta e onde a economia vira problema mais tarde.</p>

          <h2>Por que um site pode custar tão pouco</h2>
          <p>Um site caro e um barato podem ficar parecidos na tela do celular. O que muda é a quantidade de horas de trabalho. Para um site de R$ 100 a R$ 200 fechar a conta, quem faz precisa cortar horas em três lugares:</p>
          <ul>
            <li><strong>Modelo pronto.</strong> Em vez de desenhar do zero, a pessoa parte de um layout que já existe e troca cores, logo e fotos.</li>
            <li><strong>Uma página só.</strong> Tudo fica numa página comprida: quem é você, o que vende, fotos e contato.</li>
            <li><strong>Processo curto.</strong> Você responde um questionário e manda o material. Sem reunião de uma hora e sem dez rodadas de ajuste.</li>
          </ul>
          <p>Para quem está começando, isso basta: uma página bem feita resolve. O problema aparece quando o preço baixo vem de cortes que você não enxerga na hora de fechar.</p>

          <h2>O que dá para esperar de um site nessa faixa</h2>
          <p>Um site barato bem feito costuma ter:</p>
          <ul>
            <li>uma página com as seções básicas do seu negócio;</li>
            <li>layout que funciona no celular;</li>
            <li>botão de WhatsApp;</li>
            <li>seu nome, cidade, serviços e fotos;</li>
            <li>título e descrição para aparecer direito no Google;</li>
            <li>endereço próprio, como seunegocio.com.br, se você registrar o domínio.</li>
          </ul>
          <p>E o que fica de fora: blog, loja com carrinho e pagamento, painel para você editar sozinho, várias páginas, design exclusivo e texto de venda trabalhado. Se você precisa disso, é outro tipo de projeto, e vale ler o guia de <a href="/quanto-custa-um-site/">quanto custa um site</a>.</p>

          <h2>Os custos que ficam por fora</h2>
          <p>O valor do anúncio é a criação. Confira o que pode vir depois:</p>
          <div class="kp-table-wrap">
            <table class="kp-table">
              <thead><tr><th scope="col">Custo</th><th scope="col">Quanto</th><th scope="col">Observação</th></tr></thead>
              <tbody>
                <tr><th scope="row">Domínio .com.br</th><td>Cerca de R$ 40 por ano</td><td>Pago direto no Registro.br, no seu CPF ou CNPJ.</td></tr>
                <tr><th scope="row">Hospedagem</th><td>De zero a mensalidade</td><td>Site de uma página, sem painel, pode ficar em hospedagem sem custo mensal.</td></tr>
                <tr><th scope="row">E-mail com o seu domínio</th><td>Pago por conta</td><td>Opcional. Dá para começar só com o WhatsApp.</td></tr>
                <tr><th scope="row">Mudanças depois de pronto</th><td>Depende de quem fez</td><td>Pergunte antes quanto custa trocar um preço ou uma foto.</td></tr>
              </tbody>
            </table>
          </div>

          <h2>As armadilhas do site barato</h2>
          <ul>
            <li><strong>Domínio no nome de quem fez.</strong> Se o registro está no CPF de outra pessoa, o endereço do seu negócio é dela. Se ela some, o site some junto.</li>
            <li><strong>Mensalidade escondida.</strong> O site sai por R$ 100, mas só continua no ar enquanto você paga uma mensalidade para quem fez. Pergunte o que acontece se você parar de pagar.</li>
            <li><strong>Site preso numa plataforma.</strong> Se foi montado num construtor, na conta de outra pessoa, você não consegue levar para outro lugar.</li>
            <li><strong>Site que o Google não acha.</strong> Sem título, descrição e Search Console, o site existe, mas quase ninguém chega nele pela busca.</li>
            <li><strong>Texto de exemplo esquecido.</strong> Modelo pronto vem com texto de mentira. Leia cada seção antes de pagar a parte final.</li>
          </ul>

          <h2>Perguntas para fazer antes de pagar</h2>
          <ol>
            <li>O domínio vai ficar no meu nome?</li>
            <li>Tem mensalidade? Se tiver, o que acontece se eu parar?</li>
            <li>Quantas rodadas de ajuste estão incluídas?</li>
            <li>Quem escreve o texto?</li>
            <li>Posso ver um site que você já fez, funcionando no celular?</li>
            <li>O site vai estar no Google Search Console?</li>
            <li>Se eu quiser trocar um preço depois, quanto custa e em quanto tempo fica pronto?</li>
          </ol>
          <p>Se a pessoa responde tudo isso sem enrolar, dá para confiar no preço baixo.</p>

          <h2>E fazer sozinho no Wix ou no Canva?</h2>
          <p>Às vezes compensa. Os construtores têm plano grátis, mas aí o endereço fica com o nome da plataforma e o site mostra a marca dela. Para usar o seu domínio, você vai para o plano pago, que é cobrado todo mês ou todo ano enquanto o site existir. E montar, escrever e ajustar fica por sua conta.</p>
          <p>Para quem gosta de mexer nisso, pode valer. Se você mal tem tempo de responder o direct, o site tende a ficar pela metade.</p>

          <h2>Como é o Site Simples da Kimera</h2>
          <p>É a nossa versão de site barato, feita para não cair nas armadilhas de cima. Uma página, modelo da Kimera adaptado às suas cores e ao seu logo, texto escrito por nós a partir de um questionário, domínio registrado no seu nome, Search Console configurado na entrega e preço fixo{PRECO}. A lista completa do que vem e do que não vem está na página do <a href="/site-barato/">Site Simples</a>.</p>
          <p>Um exemplo de site de uma página feito assim é o da Docelê Encanto, uma doceria de Toledo (PR). Contamos como foi em <a href="/blog/site-para-doceria-case-docele-encanto/">site para doceria: como fizemos o da Docelê</a>.</p>""",
        faq=[
            ("Site de 100 reais é confiável?", "Pode ser. O que define é o que vem junto: domínio no seu nome, nenhuma mensalidade escondida, ajustes incluídos e sites anteriores que você possa abrir e testar no celular."),
            ("Quanto custa manter um site barato por mês?", "Um site de uma página, sem painel, pode ficar numa hospedagem sem custo mensal. Aí o custo fixo é o domínio, de cerca de R$ 40 por ano no Registro.br."),
            ("Site barato aparece no Google?", "Aparece se tiver título e descrição, texto que diga o que você faz e a cidade que atende, e se for enviado ao Google Search Console. O preço do site não decide isso."),
        ],
    ),

    dict(
        slug="site-ou-instagram",
        curto="Site ou só Instagram?",
        titulo="Site ou Só Instagram? O que um Pequeno Negócio Precisa",
        h1="Site ou só Instagram: <em>o que um pequeno negócio precisa</em>?",
        desc="Site ou só Instagram? Veja quando o Instagram dá conta, o que ele não faz pelo seu negócio e como usar os dois juntos sem gastar muito.",
        lead="Para começar, o Instagram dá conta. Quando as mesmas perguntas chegam todo dia no direct e quem pesquisa no Google não te acha, está na hora de ter um site, nem que seja de uma página.",
        categoria="Começando",
        data="2026-12-02",
        links=[("Site para MEI", "/site-para-mei/"), ("Site para salão de beleza", "/site-para-salao-de-beleza/")],
        corpo="""          <p>Muito pequeno negócio nasce no Instagram e vai bem assim por um tempo. A dúvida sobre ter <strong>site ou só Instagram</strong> costuma aparecer quando o negócio cresce um pouco: mais gente pergunta a mesma coisa, aparece cliente de fora do seu círculo e o cardápio já não cabe nos destaques.</p>
          <p>Os dois fazem coisas diferentes. Dá para saber quando cada um basta e usar os dois sem gastar muito.</p>

          <h2>Quando só o Instagram basta</h2>
          <ul>
            <li>Você ainda está testando se o produto ou serviço vende.</li>
            <li>Quase todo cliente vem por indicação ou já te segue.</li>
            <li>Você não tem como atender mais gente agora, então não faz sentido buscar cliente novo.</li>
          </ul>
          <p>Nesses casos, cuide bem da bio, dos destaques e do Perfil da Empresa no Google (que é gratuito) e deixe o site para depois.</p>

          <h2>O que o Instagram não faz por você</h2>
          <ul>
            <li><strong>Aparecer para quem pesquisa no Google.</strong> Quem digita "manicure perto de mim" ou "docinhos para festa em Toledo" vê o mapa do Google e sites. Post de Instagram quase nunca aparece nessa busca.</li>
            <li><strong>Deixar a informação parada no lugar.</strong> Preço, cardápio e área de entrega se perdem no feed. A pessoa pergunta no direct o que já estava num post de três semanas atrás.</li>
            <li><strong>Te dar controle.</strong> O alcance muda sem aviso, e uma conta pode ser invadida ou bloqueada. Se todo o seu negócio está ali, ele fica junto.</li>
            <li><strong>Passar a mesma confiança.</strong> Para quem não te conhece, um endereço .com.br com CNPJ e contato pesa mais que um perfil.</li>
          </ul>

          <h2>Site e Instagram lado a lado</h2>
          <div class="kp-table-wrap">
            <table class="kp-table">
              <thead><tr><th scope="col">&nbsp;</th><th scope="col">Instagram</th><th scope="col">Site</th></tr></thead>
              <tbody>
                <tr><th scope="row">Quem te encontra</th><td>Seguidores, Explorar e Reels</td><td>Quem pesquisa no Google pelo que você faz</td></tr>
                <tr><th scope="row">Cardápio e preços</th><td>Espalhados em posts e destaques</td><td>Sempre no mesmo lugar</td></tr>
                <tr><th scope="row">Bom para</th><td>Mostrar o dia a dia e lançamentos</td><td>Responder as perguntas de sempre e receber pedido</td></tr>
                <tr><th scope="row">Custo</th><td>Grátis, mas toma tempo todo dia</td><td>Criação uma vez e domínio de cerca de R$ 40 por ano</td></tr>
                <tr><th scope="row">Quem manda</th><td>A plataforma</td><td>Você</td></tr>
              </tbody>
            </table>
          </div>

          <h2>Como usar os dois juntos</h2>
          <p>Funciona melhor quando cada um faz uma coisa. No Instagram você mostra o que muda toda semana: bastidores, novidades, clientes felizes. No site fica o que não muda: o que você vende, quanto custa mais ou menos, como pedir e onde atende. O link da bio aponta para o site.</p>
          <p>No site da Docelê Encanto, uma doceria de Toledo (PR), fizemos uma página só para o link da bio. A caixa de docinhos abre na tela, mostra os sabores e leva direto para o pedido. Os links dessa página são marcados para separar quem chegou pelo Instagram. Contamos o projeto inteiro em <a href="/blog/site-para-doceria-case-docele-encanto/">como fizemos o site da Docelê</a>.</p>

          <h2>E o Perfil da Empresa no Google?</h2>
          <p>Faça, com ou sem site. É grátis e é ele que aparece no mapa quando alguém procura um serviço perto de casa. Se você trabalha em casa e não atende no local, dá para esconder o endereço e mostrar só as cidades que atende. Com site, o perfil ganha um link para onde mandar a pessoa, e um ajuda o outro.</p>

          <h2>Quanto custa ter os dois</h2>
          <p>O Instagram é grátis. Um site de uma página não precisa custar caro: o <a href="/site-barato/">Site Simples</a> da Kimera tem preço fixo{PRECO}, e o custo que fica é o domínio, de cerca de R$ 40 por ano. Se você é MEI, veja também o que o <a href="/site-para-mei/">site de um MEI precisa ter</a>.</p>""",
        faq=[
            ("Preciso de site se vendo só pelo WhatsApp?", "Não é obrigatório. Mas um site de uma página responde as perguntas de sempre antes da conversa e faz o cliente chegar no WhatsApp sabendo o que quer, o que poupa o seu tempo."),
            ("Linktree serve como site?", "Serve como lista de links, mas não aparece no Google pelo que você faz e não mostra cardápio, preço nem fotos de um jeito organizado. Uma página própria na bio faz o mesmo papel e ainda funciona como site."),
            ("Ter site tira seguidor do Instagram?", "Não. O site manda gente para o Instagram também, com um link no topo ou no rodapé. Os dois se ajudam."),
        ],
    ),

    dict(
        slug="site-para-doceria-case-docele-encanto",
        curto="Site para doceria: o case da Docelê Encanto",
        titulo="Site para Doceria: Como Fizemos o da Docelê Encanto",
        h1="Site para doceria: <em>como fizemos o da Docelê Encanto</em>",
        desc="Como a Kimera fez o site da Docelê Encanto, doceria de Toledo (PR): cardápio que vira pedido no WhatsApp, página da bio e SEO local sem loja aberta.",
        lead="Uma doceria de encomenda que vende pelo Instagram e pelo WhatsApp, sem loja aberta ao público. Estas foram as decisões do site e o que dá para copiar no seu.",
        categoria="Case",
        data="2026-12-02",
        imagem="/assets/img/docele-capa.webp",
        links=[("Site para confeitaria", "/site-para-confeitaria/")],
        corpo="""          <figure class="kp-shot">
            <img src="/assets/img/docele-capa.webp" alt="Página inicial do site da Docelê Encanto, com docinhos de festa e o botão Montar minha caixa" width="1200" height="750" decoding="async">
            <figcaption>Página inicial de doceleencanto.com.br</figcaption>
          </figure>
          <p>A Docelê Encanto faz docinhos de festa por encomenda em Toledo, no Paraná. Vende pelo Instagram e pelo WhatsApp e não tem loja aberta ao público. Em dezembro de 2026 a Kimera fez o site dela, o <a href="https://doceleencanto.com.br/" target="_blank" rel="noopener">doceleencanto.com.br</a>.</p>
          <p>Este texto conta as decisões do projeto para quem tem doceria ou confeitaria e está pensando num <strong>site para doceria</strong>. Uma ressalva: o site entrou no ar agora, então ainda não há números de visita nem de pedidos para mostrar. Quando houver, a gente atualiza esta página.</p>

          <h2>O ponto de partida</h2>
          <p>O material era o que quase toda doceria tem: cardápio em PDF, fotos das caixas tiradas no celular, a logo e o Instagram. A Docelê trabalha com duas linhas, tradicional e gourmet, vendidas em cento e meio cento, com 12 sabores no total.</p>
          <p>Em doceria de encomenda, cada pedido costuma virar uma conversa longa no WhatsApp: quais sabores tem, quanto custa o cento, dá para misturar, entrega onde. O site foi pensado para responder isso antes da conversa começar.</p>

          <h2>1. O cardápio vira um pedido montado</h2>
          <figure class="kp-shot kp-shot--phone">
            <img src="/assets/img/docele-cardapio-celular.webp" alt="Tela de celular do site da Docelê com o passo a passo Monte sua caixa: escolha da linha e do tamanho" width="375" height="812" loading="lazy" decoding="async">
            <figcaption>O "Monte sua caixa" no celular</figcaption>
          </figure>
          <p>A parte principal do site é o "Monte sua caixa". A pessoa escolhe a linha, o tamanho e os sabores, e o site soma o valor. No fim, um botão abre o WhatsApp da Docelê com a mensagem do pedido já escrita. A Docelê recebe o pedido organizado e só confirma data e pagamento.</p>
          <p>Três detalhes que fizeram diferença:</p>
          <ul>
            <li><strong>As regras da caixa ficam no site.</strong> Quantos sabores cabem num cento e num meio cento está programado, então o cliente não monta uma caixa que a doceria não faz.</li>
            <li><strong>Preço e sabor ficam num lugar só.</strong> Mudou o preço do cento, muda no site inteiro, inclusive na página da bio.</li>
            <li><strong>Sem servidor e sem cadastro.</strong> O pedido vai direto pelo link do WhatsApp. O site não guarda dado de ninguém, o que deixa tudo mais simples e mais seguro.</li>
          </ul>

          <h2>2. Uma página para cada linha de docinho</h2>
          <p>Além da página inicial, o site tem uma página para os <a href="https://doceleencanto.com.br/docinhos-tradicionais" target="_blank" rel="noopener">docinhos tradicionais</a> e outra para os <a href="https://doceleencanto.com.br/docinhos-gourmet" target="_blank" rel="noopener">docinhos gourmet</a>. Cada uma tem preços, sabores, exemplos de caixa, perguntas frequentes e um botão que já abre o pedido na linha certa.</p>
          <p>Para o Google, isso conta muito: quem pesquisa por docinho gourmet cai numa página que fala só disso, e não numa página genérica.</p>

          <h2>3. Uma página para o link da bio</h2>
          <figure class="kp-shot kp-shot--phone">
            <img src="/assets/img/docele-bio-celular.webp" alt="Página da bio do Instagram da Docelê no celular, com a caixa de docinhos aberta e os sabores" width="375" height="812" loading="lazy" decoding="async">
            <figcaption>A página /bio, feita para o link do Instagram</figcaption>
          </figure>
          <p>No lugar do Linktree, o link da bio do Instagram leva para doceleencanto.com.br/bio. É uma página feita para o celular: a caixa abre na tela, dá para tocar nos docinhos para ver cada sabor e tem até um sorteio de sabor para quem está indeciso. Os botões levam para o pedido, para o cardápio e para o WhatsApp.</p>
          <p>Os links dessa página têm uma marcação de origem, para separar quem veio do Instagram de quem veio do Google. É assim que, daqui a alguns meses, vai dar para saber de onde vêm os pedidos.</p>

          <h2>4. SEO local para quem não tem loja aberta</h2>
          <p>A Docelê entrega em Toledo, mas não recebe cliente em casa. Para o Google, isso é um negócio de área de atendimento: aparece pela cidade, sem mostrar endereço. O site foi montado assim:</p>
          <ul>
            <li>Toledo no título da página, no título principal e no texto, junto com a entrega na cidade.</li>
            <li>Dados estruturados (o código que o Google lê) dizendo que é uma confeitaria que atende Toledo, com o cardápio e os preços.</li>
            <li>Perguntas frequentes no site e no código, para o Google e os assistentes de IA entenderem preço, sabores e como pedir.</li>
            <li>Nenhum endereço inventado. Endereço falso derruba o perfil no Google.</li>
          </ul>
          <p>Na medição do Google para celular (Lighthouse), o site tirou 100 em SEO e 100 em boas práticas.</p>

          <h2>5. Avisar o Google e o Bing</h2>
          <p>Site novo não aparece sozinho de um dia para o outro. Na entrega, o domínio foi verificado no Google Search Console e no Bing Webmaster Tools, o mapa do site foi enviado aos dois e as páginas foram avisadas ao Bing pelo IndexNow. A partir daqui, o Search Console mostra por quais buscas o site começa a aparecer.</p>

          <h2>O que ainda falta (e não é no site)</h2>
          <p>O que mais pesa para aparecer no mapa do Google é o Perfil da Empresa e as avaliações dos clientes. Quem cria e cuida disso é a própria Docelê, porque a verificação do Google chega no celular do negócio. A Kimera deixou o passo a passo pronto: categoria Confeitaria, endereço escondido, área de atendimento em Toledo, fotos reais e o link de avaliação para mandar depois de cada entrega.</p>

          <h2>O que dá para copiar no site da sua doceria</h2>
          <ul>
            <li>Cardápio em texto, com preço, e não só em imagem.</li>
            <li>Um jeito de montar o pedido que já chega pronto no WhatsApp.</li>
            <li>Uma página por linha de produto, se você tiver mais de uma.</li>
            <li>A cidade em que você entrega no título e no texto.</li>
            <li>Uma página própria no link da bio.</li>
            <li>Search Console configurado no dia em que o site vai ao ar.</li>
          </ul>
          <p>Se a sua doceria está começando, uma página com cardápio e pedido pelo WhatsApp já resolve: é o que entra no <a href="/site-barato/">Site Simples</a>{PRECO}. Para ver o que um site de confeitaria precisa ter, leia também <a href="/site-para-confeitaria/">site para confeitaria</a>.</p>""",
        faq=[
            ("Quanto tempo levou para fazer o site da Docelê?", "A primeira versão, com o cardápio e o pedido pelo WhatsApp, ficou pronta em poucos dias. Depois vieram as páginas de cada linha, a página da bio e o SEO local."),
            ("Dá para fazer um site assim no Site Simples?", "Uma página com cardápio, fotos e pedido pelo WhatsApp, sim. O site da Docelê tem mais que isso (páginas por linha e a página da bio), então é um projeto maior."),
        ],
    ),
]
