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

    dict(
        slug="google-maps-sem-endereco",
        curto="Google Maps trabalhando de casa",
        titulo="Como Aparecer no Google Maps Trabalhando de Casa",
        h1="Como aparecer no Google Maps <em>trabalhando de casa</em>",
        desc="Dá para aparecer no Google Maps sem loja e sem mostrar o endereço de casa. Veja como configurar o Perfil da Empresa e o que faz o Google suspender.",
        lead="Doceira, manicure que atende a domicílio, eletricista, diarista: dá para aparecer no mapa do Google sem loja aberta e sem expor o endereço da sua casa.",
        categoria="Google",
        data="2026-12-03",
        links=[("Site para confeitaria", "/site-para-confeitaria/"), ("Site para MEI", "/site-para-mei/")],
        corpo="""          <p>Quando alguém pesquisa "docinhos para festa" ou "eletricista perto de mim", o Google mostra primeiro um mapa com três empresas. Muita gente acha que só aparece ali quem tem loja com porta para a rua. Não é bem assim: dá para <strong>aparecer no Google Maps trabalhando de casa</strong>, sem mostrar o seu endereço para ninguém.</p>
          <p>O nome disso no Google é <strong>empresa de área de atendimento</strong>. Você diz em quais cidades ou bairros atende, esconde o endereço e o perfil aparece para quem pesquisa nessas regiões.</p>

          <h2>Quem pode usar a área de atendimento</h2>
          <p>Serve para quem vai até o cliente ou entrega no endereço dele e não recebe ninguém no próprio endereço. Alguns exemplos:</p>
          <ul>
            <li>confeitaria ou doceria de encomenda que entrega na cidade;</li>
            <li>manicure, cabeleireira ou maquiadora que atende a domicílio;</li>
            <li>eletricista, encanador, pintor, diarista;</li>
            <li>fotógrafo, personal trainer, técnico de informática.</li>
          </ul>
          <p>Se você recebe cliente em casa, com horário marcado, aí o caso é outro: o Google trata como endereço de atendimento, e o endereço aparece no perfil.</p>

          <h2>Passo a passo para criar o perfil</h2>
          <ol>
            <li>Entre em <strong>business.google.com</strong> com a conta Google que você usa no celular.</li>
            <li>Escreva o <strong>nome real do negócio</strong>, do jeito que aparece na sua fachada, nota ou Instagram.</li>
            <li>Escolha a categoria principal. Seja específico: "Confeitaria" é melhor que "Loja de alimentos".</li>
            <li>Quando o Google perguntar se os clientes podem ir até você, responda que não.</li>
            <li>Informe o endereço quando o Google pedir. Ele usa isso só para verificar, e o endereço fica escondido.</li>
            <li>Adicione as cidades ou bairros que você atende.</li>
            <li>Coloque telefone, WhatsApp e o endereço do seu site.</li>
            <li>Faça a verificação. O Google pode pedir um vídeo mostrando o negócio, uma ligação ou outro método que aparecer na tela.</li>
          </ol>

          <h2>O que faz o Google suspender o perfil</h2>
          <p>Suspensão é o pior cenário, porque o perfil some do mapa e voltar dá trabalho. Os motivos mais comuns:</p>
          <ul>
            <li><strong>Palavra-chave no nome.</strong> "Docelê Encanto" está certo. "Docelê Encanto Docinhos Toledo Entrega" chama a suspensão.</li>
            <li><strong>Endereço que não é seu.</strong> Endereço de amigo, de caixa postal ou de coworking onde você nunca está.</li>
            <li><strong>Endereço aparecendo sem atender no local.</strong> Se você não recebe cliente, esconda o endereço.</li>
            <li><strong>Um perfil por cidade.</strong> Quem trabalha de casa tem um perfil só, com várias cidades na área de atendimento.</li>
          </ul>

          <h2>O que ajuda o perfil a aparecer</h2>
          <p>Ninguém controla a posição no mapa, mas algumas coisas pesam a seu favor:</p>
          <ul>
            <li><strong>Avaliações de clientes.</strong> Peça depois de cada entrega ou serviço, mandando o link curto de avaliação pelo WhatsApp. Responda todas, inclusive as ruins.</li>
            <li><strong>Fotos reais.</strong> Do produto, do serviço pronto, da embalagem. Coloque fotos novas com frequência.</li>
            <li><strong>Perfil completo.</strong> Horário, descrição, serviços e produtos preenchidos.</li>
            <li><strong>Site com a cidade no texto.</strong> O site reforça para o Google o que você faz e onde atende.</li>
          </ul>

          <h2>Quanto tempo leva para aparecer no mapa</h2>
          <p>Depois da verificação, o perfil costuma aparecer em poucos dias para quem pesquisa o nome do seu negócio. Aparecer para buscas como "doceria em Toledo" leva mais tempo e depende das avaliações, das fotos e de quantos concorrentes atendem a mesma região.</p>
          <p>Enquanto isso, use o perfil todo dia como vitrine: poste fotos de encomendas entregues, responda perguntas e mantenha o horário certo nos feriados. Perfil parado passa a impressão de negócio fechado.</p>
          <p>Uma conferência rápida antes de dar o perfil por pronto:</p>
          <ul>
            <li>nome igual ao do Instagram e do site;</li>
            <li>categoria principal específica;</li>
            <li>endereço escondido e cidades da área de atendimento preenchidas;</li>
            <li>WhatsApp e site no perfil;</li>
            <li>pelo menos 10 fotos reais.</li>
          </ul>

          <h2>Por que o site ajuda o perfil</h2>
          <p>O perfil tem espaço curto. O site explica com calma o que você vende, quanto custa, como pedir e quais cidades atende. Quando o perfil aponta para um site que diz as mesmas coisas, com o mesmo nome e o mesmo telefone, o Google tem mais certeza de quem você é.</p>
          <p>Foi o caminho que seguimos com a Docelê Encanto, doceria de Toledo (PR) que não tem loja aberta. O site fala de Toledo e da entrega na cidade, e o perfil no Google fica como área de atendimento, sem endereço. O projeto está contado em <a href="/blog/site-para-doceria-case-docele-encanto/">como fizemos o site da Docelê</a>.</p>

          <h2>Precisa de um site para ligar no perfil?</h2>
          <p>Não precisa ser grande. Uma página com o que você faz, onde atende, fotos e WhatsApp resolve. É o que entra no <a href="/site-barato/">Site Simples</a> da Kimera{PRECO}, com domínio no seu nome. Se você é MEI, veja também o que o <a href="/site-para-mei/">site de um MEI precisa ter</a>.</p>""",
        faq=[
            ("Posso aparecer no Google Maps sem endereço?", "Pode. Na configuração do Perfil da Empresa, diga que não atende clientes no local, esconda o endereço e informe as cidades ou bairros que você atende."),
            ("O Google mostra o endereço da minha casa?", "Não, se você marcar que não recebe clientes no local. O endereço é usado só para a verificação e fica escondido do público."),
            ("Posso ter um perfil para cada cidade que atendo?", "Não. Quem trabalha de casa deve ter um perfil só, com todas as cidades na área de atendimento. Perfis repetidos podem ser suspensos."),
        ],
    ),

    dict(
        slug="o-que-o-site-de-um-mei-precisa-ter",
        curto="O que o site de um MEI precisa ter",
        titulo="Site para MEI: o que Precisa Ter (CNPJ, Contato e Mais)",
        h1="Site para MEI: <em>o que ele precisa ter</em>",
        desc="O que o site de um MEI precisa ter: CNPJ, contato que funciona, domínio no seu nome e privacidade. Lista prática para conferir antes de publicar.",
        lead="Site de MEI não precisa ser grande. Precisa ter as informações certas, cumprir o básico da lei e estar no seu nome. Esta é a lista para conferir.",
        categoria="MEI",
        data="2026-12-03",
        links=[("Site para MEI", "/site-para-mei/"), ("Site ou só Instagram?", "/blog/site-ou-instagram/")],
        corpo="""          <p>Quem é MEI costuma fazer tudo sozinho, e o site entra na lista de coisas que ficam para depois. Quando chega a hora, aparece a dúvida: o que um <strong>site para MEI</strong> precisa ter? A resposta cabe numa lista curta. Ela mistura o que a lei pede, o que passa confiança e o que evita dor de cabeça no futuro.</p>
          <p>Este texto é um guia prático, não uma consulta jurídica. Se você vende pela internet, vale confirmar os detalhes com o seu contador.</p>

          <h2>1. Nome empresarial e CNPJ</h2>
          <p>Se o seu site vende produto ou serviço, a regra do comércio eletrônico (Decreto 7.962, de 2013) pede que ele mostre, em lugar fácil de achar, o <strong>nome empresarial e o CNPJ</strong>, além de endereço físico e eletrônico para contato. O rodapé é o lugar comum para isso.</p>
          <p>Mesmo quando o site só apresenta o seu trabalho e o pedido acontece pelo WhatsApp, mostrar o CNPJ passa confiança. Quem não te conhece vê que existe uma empresa formalizada por trás.</p>
          <p>E se você trabalha de casa e não quer mostrar o endereço completo? Converse com o seu contador sobre o seu caso. No Google, dá para esconder o endereço do perfil; explicamos em <a href="/blog/google-maps-sem-endereco/">como aparecer no Google Maps trabalhando de casa</a>.</p>

          <h2>2. O que você faz, em uma frase</h2>
          <p>A primeira tela do site precisa responder: quem é você, o que faz e onde atende. "Bolos e docinhos por encomenda em Toledo (PR)" diz mais que "Seja bem-vindo ao nosso site". Quem chega pelo Google decide em segundos se ficou no lugar certo.</p>

          <h2>3. Contato que funciona</h2>
          <ul>
            <li><strong>WhatsApp com mensagem pronta.</strong> O botão abre a conversa com um texto inicial, como "Oi, vim pelo site e quero um orçamento".</li>
            <li><strong>E-mail que você lê.</strong> Se não lê, deixe só o WhatsApp.</li>
            <li><strong>Horário de atendimento</strong>, para o cliente saber quando esperar resposta.</li>
          </ul>

          <h2>4. Domínio no seu CPF ou CNPJ</h2>
          <p>O endereço do site (seunegocio.com.br) é registrado no Registro.br e custa cerca de R$ 40 por ano. O MEI pode registrar no próprio CNPJ. O cuidado é um só: <strong>o domínio precisa estar no seu nome</strong>, e não no de quem fez o site. Se estiver no nome de outra pessoa, o endereço do seu negócio é dela.</p>

          <h2>5. Política de privacidade, se tiver formulário</h2>
          <p>Se o site tem formulário que pede nome, telefone ou e-mail, ele coleta dados pessoais, e a LGPD entra em cena. O básico é ter uma página de privacidade dizendo que dados você coleta, para quê e como a pessoa pede para apagar. Se o contato é só pelo botão do WhatsApp e o site não guarda nada, a necessidade é menor, mas a página ainda passa seriedade.</p>

          <h2>6. Fotos reais do seu trabalho</h2>
          <p>Banco de imagem deixa o site com cara de qualquer empresa. Fotos do celular, bem iluminadas, mostrando o produto pronto ou o serviço feito, convencem mais. Pegue as melhores do seu Instagram.</p>

          <h2>7. Funcionar bem no celular</h2>
          <p>A maioria das pessoas vai abrir o seu site pelo celular, vindo do Instagram ou do Google. Abra você mesmo no seu celular antes de publicar: o texto está legível? O botão do WhatsApp aparece sem precisar procurar?</p>

          <h2>8. Estar no Google</h2>
          <p>Site no ar não quer dizer site no Google. Na entrega, o site precisa ter título e descrição pensados para a busca e ser cadastrado no Google Search Console, a ferramenta gratuita do Google que mostra se o site foi encontrado e por quais buscas aparece.</p>

          <h2>Erros que mais aparecem em site de MEI</h2>
          <ul>
            <li><strong>Telefone antigo.</strong> O número mudou, o site não. Confira o WhatsApp a cada troca de chip.</li>
            <li><strong>Preço desatualizado.</strong> Se não dá para manter o preço em dia, use "a partir de" ou combine pelo WhatsApp.</li>
            <li><strong>Link do Instagram quebrado.</strong> Mudou o @, mude o link.</li>
            <li><strong>Site esquecido.</strong> Abra o seu site uma vez por mês, do celular, como se fosse cliente.</li>
          </ul>

          <h2>O que o site de um MEI não precisa ter</h2>
          <ul>
            <li>Dez páginas. Uma página bem feita resolve para começar.</li>
            <li>Blog, se você não vai escrever.</li>
            <li>Loja com carrinho, se você vende pelo WhatsApp.</li>
            <li>Animação pesada que faz o site demorar a abrir.</li>
          </ul>

          <h2>Um site de MEI pronto</h2>
          <p>O <a href="/site-barato/">Site Simples</a> da Kimera foi pensado para esse caso: uma página com o que você faz, fotos, WhatsApp e onde atende, domínio no seu nome, Search Console configurado e preço fixo{PRECO}. Na página de <a href="/site-para-mei/">site para MEI</a> tem a estrutura que costumamos usar.</p>""",
        faq=[
            ("MEI é obrigado a ter site?", "Não. Mas se tiver site e vender por ele, precisa mostrar nome empresarial, CNPJ e contato, como pede a regra do comércio eletrônico."),
            ("Posso registrar o domínio no CNPJ do MEI?", "Pode. O Registro.br aceita o CNPJ do MEI para registrar um domínio .com.br, e esse é o melhor caminho para o endereço ficar com a empresa."),
            ("Site de MEI precisa de política de privacidade?", "Se o site tem formulário que coleta nome, telefone ou e-mail, sim. É a forma de cumprir o básico da LGPD."),
        ],
    ),

    dict(
        slug="como-registrar-dominio-com-br",
        curto="Como registrar um domínio .com.br",
        titulo="Domínio .com.br: Como Registrar no Seu Nome, Passo a Passo",
        h1="Como registrar um domínio .com.br <em>no seu nome</em>",
        desc="Quanto custa e como registrar um domínio .com.br no Registro.br, no seu CPF ou CNPJ: passo a passo, renovação e o erro que mais dá dor de cabeça.",
        lead="O domínio é o endereço do seu negócio na internet. Registrar leva poucos minutos, custa cerca de R$ 40 por ano e precisa ficar no seu nome.",
        categoria="Começando",
        data="2026-12-03",
        links=[("E-mail profissional", "/email-profissional/"), ("Site por 100 reais existe?", "/blog/site-por-100-reais/")],
        corpo="""          <p>O domínio é o endereço que a pessoa digita para chegar no seu site, como kimeraco.com.br. Ele vale mais do que parece: vai no cartão, na bio do Instagram, no adesivo do carro, no e-mail. Por isso ele precisa ser seu, de verdade. Dá para <strong>registrar um domínio .com.br</strong> em poucos minutos, sem depender de ninguém.</p>

          <h2>Onde se registra um .com.br</h2>
          <p>Todo domínio terminado em .br é administrado pelo <strong>Registro.br</strong>, o órgão brasileiro responsável por isso. Dá para registrar direto lá, sem intermediário. Algumas hospedagens também registram por você, mas aí confira em nome de quem o domínio fica.</p>
          <p>O preço de um .com.br no Registro.br é de cerca de R$ 40 por ano.</p>

          <h2>Antes de registrar: escolha o nome</h2>
          <ul>
            <li><strong>Curto e fácil de falar.</strong> Teste dizendo em voz alta para alguém e veja se a pessoa consegue escrever.</li>
            <li><strong>Sem hífen</strong>, se der. Hífen é difícil de explicar por telefone.</li>
            <li><strong>Igual ou parecido com o nome do negócio</strong> e com o @ do Instagram.</li>
            <li>Se o nome que você quer já tiver dono, tente juntar a cidade ou o que você faz: docesdamaria.com.br, mariadocestoledo.com.br.</li>
          </ul>

          <h2>Passo a passo no Registro.br</h2>
          <ol>
            <li>Entre em <strong>registro.br</strong> e digite o nome na busca para ver se está disponível.</li>
            <li>Se estiver livre, clique para registrar. O site pede para você entrar ou criar uma conta.</li>
            <li>Crie a conta com o <strong>seu CPF</strong> ou, se tiver empresa, faça o registro no <strong>CNPJ</strong>. O MEI pode usar o próprio CNPJ.</li>
            <li>Confira os dados: o titular do domínio precisa ser você ou a sua empresa.</li>
            <li>Escolha por quanto tempo quer registrar e pague. As formas de pagamento aparecem no fim do pedido.</li>
            <li>O domínio só fica seu depois que o pagamento é confirmado. Se o prazo vencer sem pagamento, o pedido é cancelado e o nome volta a ficar livre.</li>
          </ol>

          <h2>Depois de registrar: apontar para o site</h2>
          <p>Registrar o domínio é como comprar o número de telefone. Ainda falta ligar esse número a um aparelho, que é o seu site. Isso se faz no painel do Registro.br, em "DNS", colocando os dados que a hospedagem do site informar.</p>
          <p>Essa parte assusta, mas é trabalho de quem faz o site. Você registra no seu nome e passa o acesso, ou faz junto numa chamada de vídeo. O que não pode é a pessoa registrar no CPF dela "para facilitar".</p>

          <h2>Por que o domínio nunca deve ficar no nome de quem fez o site</h2>
          <ul>
            <li>Se você trocar de fornecedor, precisa que a pessoa transfira o domínio. Se ela sumir ou não quiser, você perde o endereço.</li>
            <li>Se a pessoa esquecer de renovar, o seu site sai do ar e o nome pode ser registrado por outro.</li>
            <li>O e-mail com o seu domínio (contato@seunegocio.com.br) também depende dele.</li>
          </ul>
          <p>Se o seu domínio hoje está no nome de outra pessoa, peça a transferência para o seu CPF ou CNPJ. O próprio Registro.br tem o caminho para isso.</p>

          <h2>.com.br ou .com?</h2>
          <p>Para negócio que atende no Brasil, o .com.br é o caminho mais natural: as pessoas estão acostumadas, e ele mostra logo que a empresa é daqui. O .com serve bem para quem vende para fora do país ou quando o .com.br já tem dono. Se puder, registre o .com.br primeiro.</p>

          <h2>Quanto tempo leva para o site abrir no domínio novo</h2>
          <p>Depois que o pagamento é confirmado e o DNS é configurado, o site costuma abrir no endereço novo em algumas horas. Em alguns casos leva mais tempo para todos os provedores de internet atualizarem. Se não abrir no mesmo dia, espere um pouco antes de mexer em tudo de novo.</p>

          <h2>Renovação: o que não pode esquecer</h2>
          <p>O domínio é pago por período. Antes de vencer, o Registro.br manda aviso para o e-mail da conta, então use um e-mail que você lê. Se quiser esquecer o assunto por um tempo, dá para pagar mais de um ano de uma vez.</p>

          <h2>Site e domínio no seu nome desde o começo</h2>
          <p>No <a href="/site-barato/">Site Simples</a> da Kimera{PRECO}, o domínio é registrado no seu CPF ou CNPJ, e a gente explica cada passo do Registro.br. Se você quer também um e-mail com o seu domínio, veja <a href="/email-profissional/">e-mail profissional</a>. E se está comparando preços de site, leia <a href="/blog/site-por-100-reais/">site por 100 reais existe?</a></p>""",
        faq=[
            ("Quanto custa um domínio .com.br?", "No Registro.br, cerca de R$ 40 por ano. Dá para pagar mais de um ano de uma vez."),
            ("Pessoa física pode registrar .com.br?", "Pode, usando o CPF. Quem tem empresa, inclusive MEI, pode registrar no CNPJ."),
            ("O que acontece se eu não renovar o domínio?", "O site e o e-mail com aquele endereço param de funcionar, e depois de um tempo o nome volta a ficar livre para outra pessoa registrar."),
        ],
    ),

    dict(
        slug="wix-canva-ou-contratar-site",
        curto="Wix, Canva ou contratar um site",
        titulo="Wix ou Contratar Site: o que Compensa para Começar",
        h1="Wix, Canva ou contratar alguém: <em>o que compensa para quem está começando</em>",
        desc="Wix ou contratar site? Compare o plano grátis, a mensalidade, o seu tempo e o que cada caminho entrega para quem está abrindo um pequeno negócio.",
        lead="Dá para montar o site sozinho, e às vezes compensa. Veja o que cada caminho pede de dinheiro e de tempo, e quando vale mais a pena pagar para alguém fazer.",
        categoria="Preço",
        data="2026-12-08",
        links=[("Quanto custa um site", "/quanto-custa-um-site/"), ("Site por 100 reais existe?", "/blog/site-por-100-reais/")],
        corpo="""          <p>Quem está começando um negócio costuma chegar na mesma dúvida: montar o site sozinho num construtor como o Wix ou o Canva, ou contratar alguém? Não existe resposta única. A comparação de <strong>Wix ou contratar site</strong> depende de quanto tempo você tem, do que o negócio precisa e de quanto você quer gastar por mês, e não só de quanto custa no primeiro dia.</p>
          <p>A Kimera faz sites e tem interesse nesse assunto, então vale avisar: aqui o objetivo é mostrar os dois lados com o que cada caminho entrega de verdade. Para alguns negócios, fazer sozinho é a melhor escolha.</p>

          <h2>O que são Wix e Canva nessa conversa</h2>
          <p>São ferramentas em que você escolhe um modelo, troca textos e fotos e publica. Não precisa saber programar. O Wix e outros construtores têm mais recursos de site, e o Canva também permite publicar uma página simples. Em todos, o site mora na conta da plataforma e funciona enquanto você usa o serviço.</p>

          <h2>O que muda no plano grátis</h2>
          <p>Os construtores costumam ter um plano sem custo. Ele serve para testar e aprender, mas tem três limites que importam para quem vende:</p>
          <ul>
            <li><strong>Endereço da plataforma.</strong> O site abre num endereço que leva o nome do construtor, e não em seunegocio.com.br.</li>
            <li><strong>Marca da plataforma.</strong> Aparece um aviso ou um banner do construtor na página.</li>
            <li><strong>Menos recursos.</strong> Algumas funções ficam só nos planos pagos.</li>
          </ul>
          <p>Para um negócio que quer passar confiança, endereço próprio faz diferença. Você vai precisar do plano pago, ou de outro caminho, para usar o seu domínio.</p>

          <h2>A mensalidade que não acaba</h2>
          <p>No plano pago, a cobrança é mensal ou anual e dura enquanto o site existir. Se você para de pagar, o site sai do ar, e o que você montou fica preso na plataforma. Em geral não dá para levar o site pronto para outro lugar: se mudar de ideia, refaz do zero.</p>
          <p>Já um site feito em arquivos simples e hospedado sem custo mensal tem só o domínio como gasto fixo, de cerca de R$ 40 por ano no Registro.br. Vale perguntar isso para qualquer fornecedor, seja plataforma ou pessoa.</p>

          <h2>O custo que ninguém coloca na conta: o seu tempo</h2>
          <p>Montar um site sozinho exige tempo para:</p>
          <ul>
            <li>aprender a ferramenta;</li>
            <li>escolher o modelo e ajustar para o celular;</li>
            <li>escrever os textos e tratar as fotos;</li>
            <li>configurar o domínio e o Google.</li>
          </ul>
          <p>Para quem gosta disso, é tempo bem gasto. Para quem atende cliente o dia inteiro, o site vai sendo adiado e fica pela metade. Um site começado e nunca publicado não traz cliente nenhum.</p>

          <h2>Wix, Canva ou contratar: quando cada um compensa</h2>
          <div class="kp-table-wrap">
            <table class="kp-table">
              <thead><tr><th scope="col">&nbsp;</th><th scope="col">Fazer sozinho</th><th scope="col">Contratar</th></tr></thead>
              <tbody>
                <tr><th scope="row">Dinheiro no começo</th><td>Pode ser zero no plano grátis</td><td>Pagamento único ou parcelado, conforme o combinado</td></tr>
                <tr><th scope="row">Dinheiro depois</th><td>Mensalidade enquanto o site existir, no plano pago</td><td>Depende do acordo; pergunte antes de fechar</td></tr>
                <tr><th scope="row">Seu tempo</th><td>Alto no início</td><td>Questionário, envio das fotos e conferência</td></tr>
                <tr><th scope="row">Endereço próprio</th><td>Só em plano pago</td><td>Deve ser registrado no seu nome</td></tr>
                <tr><th scope="row">Mudar o site depois</th><td>Você mesmo mexe, quando quiser</td><td>Depende de quem fez e do combinado</td></tr>
                <tr><th scope="row">Levar para outro lugar</th><td>Em geral não dá</td><td>Depende do formato; pergunte</td></tr>
              </tbody>
            </table>
          </div>
          <p>Em resumo:</p>
          <ul>
            <li><strong>Fazer sozinho compensa</strong> se você gosta de mexer em ferramenta, tem tempo livre, ainda está testando a ideia e aceita um site mais simples no começo.</li>
            <li><strong>Contratar compensa</strong> se o seu tempo vale mais atendendo cliente, se você quer o site pronto logo e com domínio no seu nome, ou se já tentou sozinho e não saiu do rascunho.</li>
          </ul>

          <h2>Perguntas para fazer em qualquer um dos dois caminhos</h2>
          <ol>
            <li>O endereço do site vai ser seunegocio.com.br e vai estar no meu CPF ou CNPJ?</li>
            <li>Existe mensalidade? O que acontece se eu parar de pagar?</li>
            <li>Consigo levar o site para outro lugar se quiser?</li>
            <li>O site abre bem no celular?</li>
            <li>Alguém vai cadastrar o site no Google Search Console?</li>
            <li>Quanto custa e quanto demora trocar um preço ou uma foto?</li>
          </ol>
          <p>Quem vai por conta própria precisa achar as respostas na própria plataforma. Quem contrata precisa ouvir as respostas antes de pagar. Se a pessoa enrola, desconfie.</p>

          <h2>Um exemplo para pensar</h2>
          <p>Imagine uma manicure que atende a domicílio e tem pouco tempo livre. Se ela gosta de aprender, pode montar uma página no construtor num fim de semana e ajustar com calma. Se ela já sabe que vai deixar o site para depois, talvez seja melhor pagar uma vez por uma página pronta e usar o fim de semana para descansar ou atender mais uma cliente.</p>
          <p>Imagine agora uma doceria que muda o cardápio todo mês. Aqui conta quem vai trocar os preços: se for você, o construtor facilita. Se for o fornecedor, combine antes quanto custa cada mudança e em quanto tempo ela fica pronta.</p>
          <p>Nos dois casos a pergunta certa é a mesma: quem vai cuidar do site daqui a seis meses, e quanto isso custa em dinheiro e em tempo?</p>

          <h2>E o Instagram, não resolve?</h2>
          <p>Para começar, às vezes sim. Mas ele não aparece para quem pesquisa no Google, e o cardápio e os preços se perdem no feed. Explicamos a diferença em <a href="/blog/site-ou-instagram/">site ou só Instagram</a>.</p>

          <h2>Uma terceira opção: site simples, pronto e no seu nome</h2>
          <p>Entre montar tudo sozinho e pagar por um projeto grande existe o meio-termo. O <a href="/site-barato/">Site Simples</a> da Kimera é uma página, com modelo adaptado às suas cores e ao seu logo, texto escrito por nós a partir de um questionário, domínio registrado no seu nome, Search Console configurado na entrega e preço fixo{PRECO}. Sem mensalidade da Kimera para o site continuar no ar.</p>
          <p>Para entender o que entra em cada faixa de preço, leia <a href="/quanto-custa-um-site/">quanto custa um site</a> e também <a href="/blog/site-por-100-reais/">site por 100 reais existe?</a></p>""",
        faq=[
            ("Wix ou contratar um site: qual sai mais barato?", "No primeiro mês, o plano grátis do construtor. Mas ele não dá endereço próprio. Some a mensalidade do plano pago, o domínio e o seu tempo antes de comparar com um preço único de quem faz."),
            ("Dá para ter domínio próprio no Wix?", "Dá, nos planos pagos. O domínio .com.br é registrado no Registro.br, por cerca de R$ 40 por ano, e conectado ao construtor. Confirme sempre que ele fica no seu nome."),
            ("Se eu fizer sozinho, posso passar o site para outra pessoa depois?", "Em geral não dá para levar o site pronto de um construtor para outro lugar. Muitas vezes é preciso refazer. Guarde os textos e as fotos em uma pasta sua para não perder o trabalho."),
        ],
    ),

    dict(
        slug="email-com-dominio-proprio",
        curto="E-mail com domínio próprio",
        titulo="Como Criar E-mail com Domínio Próprio (contato@suaempresa)",
        h1="Como criar e-mail com <em>domínio próprio</em>",
        desc="Como ter um e-mail contato@suaempresa.com.br: as opções, como apontar o domínio no Registro.br e os erros que fazem o e-mail cair no spam.",
        lead="Um e-mail no endereço da sua empresa passa mais confiança do que um @gmail.com. Montar não é difícil, mas tem três ou quatro detalhes que fazem diferença.",
        categoria="Começando",
        data="2026-12-10",
        links=[("E-mail profissional", "/email-profissional/"), ("Gerador de assinatura de e-mail", "/ferramentas/assinatura-de-email/")],
        corpo="""          <p>Quando um cliente recebe um orçamento de <strong>contato@docesdaana.com.br</strong>, ele entende na hora que existe uma empresa por trás. Quando recebe de docesdaana2019@gmail.com, a impressão é outra, mesmo que o trabalho seja ótimo. Ter <strong>e-mail com domínio próprio</strong> é um dos jeitos mais baratos de parecer o negócio sério que você já é.</p>
          <p>Este guia explica o que você precisa, quais são as opções e o passo a passo para o e-mail funcionar sem cair no spam.</p>

          <h2>O que você precisa antes de começar</h2>
          <ul>
            <li><strong>Um domínio registrado no seu nome</strong>, como suaempresa.com.br. Se ainda não tem, veja <a href="/blog/como-registrar-dominio-com-br/">como registrar um domínio .com.br</a>. O domínio é a parte depois do @.</li>
            <li><strong>Um serviço de e-mail</strong> que guarda as mensagens e entrega as que você manda. O domínio sozinho não recebe e-mail: ele só aponta para esse serviço.</li>
            <li><strong>Acesso à configuração do domínio</strong> (no Registro.br, é a área de DNS). É lá que você diz para onde os e-mails devem ir.</li>
          </ul>

          <h2>As opções que existem</h2>
          <p>Existem basicamente três caminhos. Os preços mudam com frequência, então confira o valor atual no site de cada serviço antes de decidir.</p>
          <div class="kp-tablewrap">
            <table class="kp-table">
              <thead><tr><th scope="col">Opção</th><th scope="col">Como funciona</th><th scope="col">Bom para</th></tr></thead>
              <tbody>
                <tr><th scope="row">Google Workspace</th><td>O e-mail fica dentro do Gmail que você já conhece, com agenda e Drive. Cobrança mensal por pessoa.</td><td>Quem quer o Gmail de sempre, só que com o endereço da empresa</td></tr>
                <tr><th scope="row">Microsoft 365</th><td>E-mail no Outlook, com Word e Excel no pacote, conforme o plano. Cobrança mensal ou anual por pessoa.</td><td>Quem já trabalha com Outlook e Office</td></tr>
                <tr><th scope="row">E-mail da hospedagem</th><td>Muitas hospedagens de site incluem algumas contas de e-mail no plano. Você lê pelo webmail ou configura no celular.</td><td>Quem já paga hospedagem e quer gastar pouco</td></tr>
              </tbody>
            </table>
          </div>
          <p>Há também serviços menores, alguns com plano grátis e limites (poucas contas, pouco espaço, sem aplicativo). Servem para testar, mas leia as regras antes de colocar o e-mail no cartão de visita.</p>

          <h2>Passo a passo, do domínio ao primeiro e-mail</h2>
          <ol>
            <li><strong>Escolha o serviço</strong> e crie a conta usando o seu domínio. O serviço vai pedir para provar que o domínio é seu.</li>
            <li><strong>Prove que o domínio é seu.</strong> Normalmente o serviço mostra um registro do tipo TXT para você colar no DNS do domínio. No Registro.br, entre no domínio, abra a parte de DNS e adicione o registro.</li>
            <li><strong>Aponte os e-mails para o serviço.</strong> O serviço informa os registros <strong>MX</strong>. Eles dizem ao mundo: "e-mail para este domínio vai para tal lugar". Apague MX antigos que não usa mais e cadastre os novos exatamente como o serviço mostra.</li>
            <li><strong>Configure SPF, DKIM e DMARC.</strong> São três registros de texto que provam que os e-mails saíram mesmo de você. Sem eles, boa parte das mensagens vai para o spam. O próprio serviço de e-mail mostra os valores a copiar.</li>
            <li><strong>Espere a propagação.</strong> Mudança no DNS pode levar de alguns minutos a algumas horas para valer em todo lugar.</li>
            <li><strong>Teste.</strong> Mande um e-mail do novo endereço para um Gmail e para um Outlook, responda de volta e veja se nada caiu no spam.</li>
          </ol>

          <h2>Os erros que mais dão dor de cabeça</h2>
          <ul>
            <li><strong>Pular o SPF e o DKIM.</strong> O e-mail até sai, mas o cliente não vê porque foi para o spam. É o erro mais comum.</li>
            <li><strong>Domínio no nome de outra pessoa.</strong> Se quem fez o site registrou o domínio no CPF dele, o seu e-mail depende dele para sempre. Confira no Registro.br quem é o titular.</li>
            <li><strong>Deixar o domínio vencer.</strong> Venceu, o site e o e-mail param juntos. Deixe a renovação automática ligada ou anote a data.</li>
            <li><strong>Criar uma conta para cada pessoa sem precisar.</strong> Em serviços cobrados por pessoa, endereços como orcamento@ e financeiro@ podem ser apelidos (aliases) da mesma conta, sem custo a mais.</li>
            <li><strong>Mexer no DNS do site sem saber.</strong> Os registros do site e os do e-mail ficam no mesmo lugar. Apagar o registro errado tira o site do ar. Na dúvida, tire um print de tudo antes de mudar.</li>
          </ul>

          <h2>Quais endereços criar</h2>
          <p>Para um negócio pequeno, um endereço principal resolve: <strong>contato@</strong> ou o seu nome, como <strong>ana@</strong>. Endereço com nome passa um atendimento mais pessoal; contato@ fica bem em quem tem mais de uma pessoa respondendo. Evite endereços longos ou com números, que são difíceis de ditar por telefone.</p>

          <h2>Depois de pronto: assinatura e Google</h2>
          <p>Com o e-mail funcionando, monte uma assinatura com nome, telefone que abre o WhatsApp e o endereço do site. Dá para fazer em um minuto no nosso <a href="/ferramentas/assinatura-de-email/">gerador de assinatura de e-mail grátis</a>. Aproveite e troque o e-mail no Perfil da Empresa no Google, no Instagram e na nota fiscal, para o cliente ver o mesmo endereço em todo lugar.</p>

          <h2>Prefere que alguém configure?</h2>
          <p>Se mexer em DNS não é com você, a Kimera configura o <a href="/email-profissional/">e-mail profissional</a> no seu domínio, com SPF, DKIM e DMARC, e deixa tudo no seu nome. Se você ainda não tem site, o <a href="/site-barato/">Site Simples</a> já sai com o domínio registrado no seu CPF ou CNPJ.</p>""",
        faq=[
            ("Dá para ter e-mail com domínio próprio de graça?", "Existem serviços com plano grátis e limites de contas e de espaço, e algumas hospedagens incluem e-mail no plano do site. O domínio em si é pago: um .com.br custa cerca de R$ 40 por ano no Registro.br."),
            ("Posso continuar usando o aplicativo do Gmail?", "Pode. Com o Google Workspace o e-mail fica no próprio Gmail. Com outros serviços, dá para adicionar a conta no aplicativo do Gmail ou do Outlook no celular."),
            ("Por que meu e-mail novo está caindo no spam?", "Na maioria das vezes faltam os registros SPF, DKIM e DMARC no DNS do domínio. Cadastre os três com os valores que o seu serviço de e-mail informa e teste de novo."),
        ],
    ),
]
