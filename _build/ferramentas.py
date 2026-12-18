"""Ferramentas grátis para pequenos negócios (/ferramentas/).

Tudo roda no navegador de quem usa: nenhum dado é enviado para servidor, não há chave de API
nem backend. Cada ferramenta tem texto próprio (como usar, onde colocar, perguntas) para a
página não ser só um formulário.
"""

BASE = "/ferramentas/"

# ---------------------------------------------------------------------------
# Conteúdo de cada ferramenta
# ---------------------------------------------------------------------------

LINK_WPP = dict(
    slug="link-whatsapp",
    nome="Gerador de link do WhatsApp",
    curto="Link do WhatsApp",
    title="Gerador de Link do WhatsApp com Mensagem (Grátis)",
    h1='Gerador de link do WhatsApp <em>com mensagem pronta</em>',
    desc="Crie seu link do WhatsApp (wa.me) com mensagem pronta em segundos. Grátis, sem cadastro, funciona no celular. Copie e cole na bio, no Google e no site.",
    lead="Digite seu número e a mensagem que o cliente vai mandar. O link sai pronto para colar na bio do Instagram, no perfil do Google ou no seu site.",
)
QR_WPP = dict(
    slug="qr-code-whatsapp",
    nome="Gerador de QR Code do WhatsApp",
    curto="QR Code do WhatsApp",
    title="Gerador de QR Code do WhatsApp Grátis (Baixe em PNG)",
    h1='QR Code do WhatsApp <em>para imprimir</em>',
    desc="Gere um QR Code que abre uma conversa no seu WhatsApp com mensagem pronta. Grátis, sem cadastro. Baixe em PNG para balcão, cardápio, cartão e embalagem.",
    lead="O cliente aponta a câmera do celular e cai direto na conversa com você, com a mensagem já escrita. Bom para balcão, cardápio, cartão de visita e embalagem.",
)
ASSINATURA = dict(
    slug="assinatura-de-email",
    nome="Gerador de assinatura de e-mail",
    curto="Assinatura de e-mail",
    title="Gerador de Assinatura de E-mail Grátis (Gmail e Outlook)",
    h1='Gerador de assinatura <em>de e-mail</em>',
    desc="Monte uma assinatura de e-mail profissional com nome, cargo, telefone, WhatsApp e site. Grátis, sem cadastro. Copie e cole no Gmail ou no Outlook.",
    lead="Preencha os campos, veja a assinatura pronta e copie com um clique. Funciona no Gmail, no Outlook e na maioria dos programas de e-mail.",
)
CONTADOR = dict(
    slug="contador-de-caracteres",
    nome="Contador de caracteres",
    curto="Contador de caracteres",
    title="Contador de Caracteres para Bio, Google e Site (Grátis)",
    h1='Contador de caracteres <em>com os limites de cada lugar</em>',
    desc="Conte caracteres e veja na hora se o texto cabe na bio do Instagram, na descrição do Perfil da Empresa no Google, no título e na descrição do seu site.",
    lead="Cole o texto e veja quantos caracteres ele tem e se cabe em cada lugar: bio do Instagram, Perfil da Empresa no Google, título e descrição de página.",
)
TODAS = [LINK_WPP, QR_WPP, ASSINATURA, CONTADOR]  # DOMINIO entra no fim do arquivo


def _form_wpp(prefixo, extra_saida):
    return f"""        <div class="kp-tool" data-tool="{prefixo}">
          <div class="kp-tool-campos">
            <label class="kp-campo">
              <span>WhatsApp com DDD</span>
              <input type="tel" inputmode="tel" id="{prefixo}-tel" placeholder="(45) 99999-9999" autocomplete="tel">
            </label>
            <label class="kp-campo">
              <span>Mensagem que o cliente vai mandar (opcional)</span>
              <textarea id="{prefixo}-msg" rows="3" placeholder="Olá! Vi seu perfil e quero fazer um pedido."></textarea>
            </label>
            <p class="kp-tool-aviso" id="{prefixo}-aviso" role="status" aria-live="polite"></p>
          </div>
          <div class="kp-tool-saida">
{extra_saida}
          </div>
        </div>"""


JS_WPP_BASE = r"""
function kpNumero(v){var d=(v||'').replace(/\D/g,'');if(d.indexOf('00')===0)d=d.slice(2);if(d.length===10||d.length===11)d='55'+d;return d;}
function kpLink(tel,msg){var n=kpNumero(tel);if(n.length<12||n.length>13)return '';return 'https://wa.me/'+n+(msg&&msg.trim()?'?text='+encodeURIComponent(msg.trim()):'');}
function kpCopiar(texto,botao){var ok=function(){var t=botao.textContent;botao.textContent='Copiado!';setTimeout(function(){botao.textContent=t;},1600);};
 if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(texto).then(ok);}else{var a=document.createElement('textarea');a.value=texto;document.body.appendChild(a);a.select();try{document.execCommand('copy');ok();}catch(e){}document.body.removeChild(a);}}
"""


def _corpo_link(g):
    saida = """            <label class="kp-campo">
              <span>Seu link</span>
              <input type="text" id="lw-out" readonly placeholder="O link aparece aqui">
            </label>
            <div class="kp-actions">
              <button type="button" class="btn btn-primary" id="lw-copiar" disabled>Copiar link</button>
              <a class="btn btn-secondary" id="lw-testar" href="#" target="_blank" rel="noopener noreferrer" aria-disabled="true">Testar no WhatsApp</a>
            </div>"""
    script = f"""<script>{JS_WPP_BASE}
(function(){{var t=document.getElementById('lw-tel'),m=document.getElementById('lw-msg'),o=document.getElementById('lw-out'),c=document.getElementById('lw-copiar'),x=document.getElementById('lw-testar'),av=document.getElementById('lw-aviso');
function at(){{var l=kpLink(t.value,m.value);o.value=l;c.disabled=!l;x.href=l||'#';x.setAttribute('aria-disabled',l?'false':'true');
av.textContent=(t.value&&!l)?'Confira o número: DDD + número, como (45) 99999-9999.':'';}}
t.addEventListener('input',at);m.addEventListener('input',at);c.addEventListener('click',function(){{kpCopiar(o.value,c);}});
x.addEventListener('click',function(e){{if(x.getAttribute('aria-disabled')==='true')e.preventDefault();}});}})();
</script>"""
    secoes = [
        ("Como usar o link", [
            "Digite o número com DDD, do jeito que você escreveria para um cliente. A ferramenta coloca o código do Brasil (55) sozinha. Se o seu WhatsApp é de outro país, digite o número completo com o código do país.",
            "A mensagem é opcional, mas ajuda muito. Quando o cliente clica, a conversa abre com o texto já escrito, e ele só precisa apertar enviar. Mensagem do tipo \"Olá! Vi seu perfil no Instagram e quero fazer um pedido\" também te diz de onde o cliente veio.",
        ]),
        ("Onde colocar o link", [
            "<strong>Bio do Instagram:</strong> no campo de links do perfil. Um link direto para o WhatsApp tira um passo do caminho do cliente.",
            "<strong>Perfil da Empresa no Google:</strong> no campo de site ou de agendamento, se você ainda não tem site.",
            "<strong>Site:</strong> no botão de contato e no botão flutuante. Uma mensagem diferente em cada página (\"Quero um orçamento de bolo\", \"Quero agendar corte\") mostra de qual página o pedido veio.",
            "<strong>Anúncios e status:</strong> no botão do anúncio ou no texto do status.",
        ]),
        ("Dica: um link por lugar", [
            "Faça um link com uma mensagem diferente para cada lugar onde você divulga. Quando a conversa chegar, você sabe na hora se o cliente veio do Instagram, do Google ou do panfleto, sem precisar de nenhuma ferramenta paga.",
        ]),
    ]
    faq = [
        ("O link do WhatsApp expira?", "Não. O link wa.me funciona enquanto o número existir no WhatsApp. Se trocar de número, gere um link novo e troque nos lugares onde colou."),
        ("Funciona com WhatsApp Business?", "Funciona. O link abre a conversa com o número, seja WhatsApp normal ou Business."),
        ("Vocês guardam o meu número?", "Não. A ferramenta roda só no seu navegador: o número e a mensagem não são enviados para nenhum servidor."),
        ("Preciso salvar o número do cliente para ele me chamar?", "Não. O cliente clica no link e a conversa abre, mesmo sem ter o seu número salvo."),
    ]
    return _form_wpp("lw", saida), script, secoes, faq


def _corpo_qr(g):
    saida = """            <div class="kp-qr" id="qw-qr" aria-live="polite"><p>O QR Code aparece aqui.</p></div>
            <div class="kp-actions">
              <button type="button" class="btn btn-primary" id="qw-baixar" disabled>Baixar PNG</button>
            </div>"""
    script = f"""<script src="/assets/js/vendor/qrcode-generator-1.4.4.min.js"></script>
<script>{JS_WPP_BASE}
(function(){{var t=document.getElementById('qw-tel'),m=document.getElementById('qw-msg'),box=document.getElementById('qw-qr'),b=document.getElementById('qw-baixar'),av=document.getElementById('qw-aviso'),png='';
function at(){{var l=kpLink(t.value,m.value);av.textContent=(t.value&&!l)?'Confira o número: DDD + número, como (45) 99999-9999.':'';
if(!l||typeof qrcode!=='function'){{box.innerHTML='<p>O QR Code aparece aqui.</p>';b.disabled=true;png='';return;}}
var q=qrcode(0,'M');q.addData(l);q.make();var n=q.getModuleCount(),cel=10,mar=4,tam=(n+mar*2)*cel,cv=document.createElement('canvas');cv.width=cv.height=tam;
var cx=cv.getContext('2d');cx.fillStyle='#fff';cx.fillRect(0,0,tam,tam);cx.fillStyle='#000';
for(var r=0;r<n;r++)for(var c=0;c<n;c++)if(q.isDark(r,c))cx.fillRect((c+mar)*cel,(r+mar)*cel,cel,cel);
png=cv.toDataURL('image/png');box.innerHTML='';var im=new Image();im.src=png;im.alt='QR Code que abre o WhatsApp';im.width=240;im.height=240;box.appendChild(im);b.disabled=false;}}
t.addEventListener('input',at);m.addEventListener('input',at);
b.addEventListener('click',function(){{if(!png)return;var a=document.createElement('a');a.href=png;a.download='qrcode-whatsapp.png';document.body.appendChild(a);a.click();document.body.removeChild(a);}});}})();
</script>"""
    secoes = [
        ("Onde usar o QR Code", [
            "<strong>Balcão e caixa:</strong> o cliente que gostou chama você depois para encomendar de novo.",
            "<strong>Cardápio e embalagem:</strong> quem comeu e gostou pede o próximo direto pelo celular.",
            "<strong>Cartão de visita e panfleto:</strong> ninguém precisa digitar número.",
            "<strong>Carro, vitrine e fachada:</strong> funciona até para quem passa na rua com a loja fechada.",
        ]),
        ("Para imprimir sem dor de cabeça", [
            "Imprima com pelo menos 2 cm de lado; para fachada e vitrine, bem maior. Deixe uma borda branca em volta do código (a ferramenta já coloca) e teste com a câmera de dois celulares diferentes antes de mandar imprimir em quantidade.",
            "Escreva uma frase do lado do código, como \"Aponte a câmera e peça pelo WhatsApp\". Muita gente ainda não sabe que é só apontar a câmera.",
        ]),
        ("O que vai dentro do código", [
            "O QR Code guarda um link wa.me com o seu número e a mensagem. Se você trocar de número, o código impresso para de funcionar, então gere um novo. Se quiser um link para colar em vez de imprimir, use o <a class=\"kp-link\" href=\"/ferramentas/link-whatsapp/\">gerador de link do WhatsApp</a>.",
        ]),
    ]
    faq = [
        ("O QR Code do WhatsApp vence?", "Não. Ele é um link fixo para o seu número. Só para de funcionar se o número deixar de existir no WhatsApp."),
        ("Posso usar o QR Code em material impresso da minha empresa?", "Pode. A imagem é sua, gerada no seu navegador, sem marca d'água."),
        ("Vocês guardam o meu número?", "Não. Tudo é feito no seu navegador; o número não é enviado para nenhum servidor."),
    ]
    return _form_wpp("qw", saida), script, secoes, faq


def _corpo_assinatura(g):
    campos = [("as-nome", "Nome", "Ana Souza", "text"), ("as-cargo", "Cargo ou área", "Confeiteira", "text"),
              ("as-empresa", "Empresa", "Doces da Ana", "text"), ("as-tel", "Telefone ou WhatsApp", "(45) 99999-9999", "tel"),
              ("as-email", "E-mail", "contato@docesdaana.com.br", "email"), ("as-site", "Site", "docesdaana.com.br", "text"),
              ("as-ig", "Instagram (sem @)", "docesdaana", "text")]
    inputs = "\n".join(
        f'            <label class="kp-campo"><span>{r}</span><input type="{t}" id="{i}" placeholder="{p}"></label>'
        for i, r, p, t in campos)
    form = f"""        <div class="kp-tool">
          <div class="kp-tool-campos">
{inputs}
            <label class="kp-campo"><span>Cor de destaque</span><input type="color" id="as-cor" value="#e11d2a"></label>
          </div>
          <div class="kp-tool-saida">
            <div class="kp-assinatura" id="as-prev" aria-live="polite"></div>
            <div class="kp-actions">
              <button type="button" class="btn btn-primary" id="as-copiar">Copiar assinatura</button>
              <button type="button" class="btn btn-secondary" id="as-html">Copiar HTML</button>
            </div>
          </div>
        </div>"""
    script = r"""<script>
(function(){var ids=['nome','cargo','empresa','tel','email','site','ig','cor'],el={};ids.forEach(function(k){el[k]=document.getElementById('as-'+k);});
var prev=document.getElementById('as-prev');
function esc(s){return (s||'').replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function val(k){return (el[k].value||el[k].placeholder||'').trim();}
function html(){var cor=el.cor.value||'#e11d2a',l=[],tel=val('tel'),d=tel.replace(/\D/g,''),site=val('site').replace(/^https?:\/\//,''),ig=val('ig').replace(/^@/,'');
if(d.length===10||d.length===11)d='55'+d;
if(tel)l.push(d.length>=12?'<a href="https://wa.me/'+d+'" style="color:#222;text-decoration:none">'+esc(tel)+'</a>':esc(tel));
if(val('email'))l.push('<a href="mailto:'+esc(val('email'))+'" style="color:#222;text-decoration:none">'+esc(val('email'))+'</a>');
if(site)l.push('<a href="https://'+esc(site)+'" style="color:#222;text-decoration:none">'+esc(site)+'</a>');
if(ig)l.push('<a href="https://instagram.com/'+esc(ig)+'" style="color:#222;text-decoration:none">@'+esc(ig)+'</a>');
return '<table cellpadding="0" cellspacing="0" border="0" style="font-family:Arial,Helvetica,sans-serif;font-size:13px;line-height:1.5;color:#222"><tr>'+
'<td style="border-left:3px solid '+esc(cor)+';padding-left:12px">'+
'<div style="font-size:15px;font-weight:bold;color:#111">'+esc(val('nome'))+'</div>'+
'<div style="color:#555">'+esc(val('cargo'))+(val('cargo')&&val('empresa')?' · ':'')+'<span style="color:'+esc(cor)+';font-weight:bold">'+esc(val('empresa'))+'</span></div>'+
'<div style="margin-top:6px">'+l.join(' &nbsp;|&nbsp; ')+'</div></td></tr></table>';}
function at(){prev.innerHTML=html();}
ids.forEach(function(k){el[k].addEventListener('input',at);});at();
function aviso(b){var t=b.textContent;b.textContent='Copiado!';setTimeout(function(){b.textContent=t;},1600);}
document.getElementById('as-copiar').addEventListener('click',function(){var b=this,h=html();
 if(window.ClipboardItem&&navigator.clipboard&&window.isSecureContext){navigator.clipboard.write([new ClipboardItem({'text/html':new Blob([h],{type:'text/html'}),'text/plain':new Blob([prev.innerText],{type:'text/plain'})})]).then(function(){aviso(b);});}
 else{var r=document.createRange();r.selectNodeContents(prev);var s=getSelection();s.removeAllRanges();s.addRange(r);try{document.execCommand('copy');aviso(b);}catch(e){}s.removeAllRanges();}});
document.getElementById('as-html').addEventListener('click',function(){var b=this,h=html();
 if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(h).then(function(){aviso(b);});}});
})();
</script>"""
    secoes = [
        ("Como colocar no Gmail", [
            "Clique em <strong>Copiar assinatura</strong>. No Gmail, abra a engrenagem, <strong>Ver todas as configurações</strong>, desça até <strong>Assinatura</strong>, crie uma nova e cole (Ctrl+V). Desça até o fim da página e salve.",
        ]),
        ("Como colocar no Outlook", [
            "No Outlook na web ou no programa, vá em <strong>Configurações</strong>, <strong>E-mail</strong>, <strong>Redigir e responder</strong> (ou <strong>Assinaturas</strong>), crie uma assinatura e cole. Se a formatação sumir, use <strong>Copiar HTML</strong> em programas que aceitam assinatura em HTML.",
        ]),
        ("O que uma boa assinatura tem", [
            "Nome, o que você faz e um jeito rápido de falar com você. Telefone que vira link do WhatsApp, e-mail e site bastam. Evite imagem grande no lugar do texto: muitos programas de e-mail bloqueiam imagem, e a assinatura some.",
            "Assinatura com e-mail @suaempresa.com.br passa mais confiança do que @gmail.com. Se ainda não tem, veja como funciona o <a class=\"kp-link\" href=\"/email-profissional/\">e-mail profissional</a> e o <a class=\"kp-link\" href=\"/blog/como-registrar-dominio-com-br/\">registro do domínio .com.br</a>.",
        ]),
    ]
    faq = [
        ("A assinatura funciona no celular?", "Funciona. Ela é feita em tabela simples com estilos dentro do HTML, o formato que os aplicativos de e-mail mostram melhor."),
        ("Vocês guardam meus dados?", "Não. Tudo é montado no seu navegador; nada é enviado para servidor."),
        ("Posso usar logo na assinatura?", "Esta versão é só texto, de propósito: assinatura em texto nunca quebra. Se precisar de logo, coloque a imagem pelo próprio editor de assinatura do Gmail ou do Outlook depois de colar."),
    ]
    return form, script, secoes, faq


LIMITES = [
    ("bio", "Bio do Instagram", 150),
    ("gbp", "Descrição do Perfil da Empresa no Google", 750),
    ("title", "Título de página (aparece no Google)", 60),
    ("meta", "Descrição de página (aparece no Google)", 155),
    ("wpp", "Recado do WhatsApp Business", 139),
]


def _corpo_contador(g):
    linhas = "\n".join(
        f'              <li data-lim="{n}"><span>{r}</span><strong id="cc-{k}">0 / {n}</strong></li>' for k, r, n in LIMITES)
    form = f"""        <div class="kp-tool">
          <div class="kp-tool-campos">
            <label class="kp-campo"><span>Seu texto</span><textarea id="cc-txt" rows="7" placeholder="Cole ou digite aqui"></textarea></label>
            <p class="kp-tool-aviso"><span id="cc-car">0</span> caracteres · <span id="cc-pal">0</span> palavras · <span id="cc-lin">0</span> linhas</p>
          </div>
          <div class="kp-tool-saida">
            <ul class="kp-limites">
{linhas}
            </ul>
          </div>
        </div>"""
    keys = ",".join(f"'{k}'" for k, _, _ in LIMITES)
    script = f"""<script>
(function(){{var t=document.getElementById('cc-txt'),ks=[{keys}];
function conta(s){{return Array.from(s).length;}}
function at(){{var s=t.value,n=conta(s);document.getElementById('cc-car').textContent=n;
document.getElementById('cc-pal').textContent=s.trim()?s.trim().split(/\\s+/).length:0;
document.getElementById('cc-lin').textContent=s?s.split(/\\n/).length:0;
ks.forEach(function(k){{var e=document.getElementById('cc-'+k),li=e.parentNode,lim=+li.getAttribute('data-lim');e.textContent=n+' / '+lim;li.classList.toggle('kp-passou',n>lim);}});}}
t.addEventListener('input',at);at();}})();
</script>"""
    secoes = [
        ("De onde vêm os limites", [
            "<strong>Bio do Instagram:</strong> 150 caracteres, contando espaços e emojis. Emoji às vezes conta como mais de um caractere no aplicativo; se ficar no limite, teste no próprio Instagram.",
            "<strong>Perfil da Empresa no Google:</strong> a descrição aceita até 750 caracteres. As primeiras linhas são as que mais aparecem, então comece pelo que você faz e onde atende.",
            "<strong>Título e descrição de página:</strong> o Google não tem um limite fixo de caracteres; ele corta pelo espaço na tela. Por volta de 60 caracteres no título e 155 na descrição é o que costuma aparecer inteiro.",
            "<strong>Recado do WhatsApp Business:</strong> o campo \"Recado\" do perfil aceita 139 caracteres.",
        ]),
        ("Para que serve na prática", [
            "Escrever a bio, a descrição do Google e o título do site no tamanho certo evita texto cortado no meio da frase, que passa uma impressão de descuido. Se for escrever a descrição do perfil no Google, veja também <a class=\"kp-link\" href=\"/blog/google-maps-sem-endereco/\">como aparecer no Google Maps trabalhando de casa</a>.",
        ]),
    ]
    faq = [
        ("Espaço conta como caractere?", "Conta. Espaços, pontuação e emojis entram na conta em todos esses lugares."),
        ("O texto que eu colo fica salvo?", "Não. A contagem é feita no seu navegador e nada é enviado para servidor."),
    ]
    return form, script, secoes, faq


DOMINIO = dict(
    slug="consultar-dominio",
    nome="Consulta de domínio .com.br",
    curto="Consultar domínio .com.br",
    title="Consultar Domínio .com.br Grátis: Veja se Está Livre",
    h1='Consultar domínio .com.br: <em>veja se está livre</em>',
    desc="Digite o nome e veja na hora se o domínio .com.br está livre ou já tem dono, com data de vencimento e sugestões de nome. Grátis, sem cadastro.",
    lead="Digite o nome que você quer para o site. A consulta vai direto na base pública do Registro.br e mostra se o .com.br está livre, quando vence se já tiver dono e outras opções de nome.",
)


def _corpo_dominio(g):
    form = """        <div class="kp-tool">
          <div class="kp-tool-campos">
            <label class="kp-campo">
              <span>Nome do domínio</span>
              <input type="text" id="cd-nome" placeholder="docesdaana" autocomplete="off" autocapitalize="none" spellcheck="false" maxlength="60">
            </label>
            <label class="kp-campo">
              <span>Cidade, para sugerir outras opções (opcional)</span>
              <input type="text" id="cd-cidade" placeholder="toledo" autocomplete="off" autocapitalize="none" spellcheck="false" maxlength="40">
            </label>
            <div class="kp-actions">
              <button type="button" class="btn btn-primary" id="cd-btn">Consultar</button>
            </div>
            <p class="kp-tool-aviso" id="cd-aviso" role="status" aria-live="polite"></p>
          </div>
          <div class="kp-tool-saida">
            <ul class="kp-limites kp-dominios" id="cd-res" aria-live="polite">
              <li><span>O resultado aparece aqui.</span></li>
            </ul>
          </div>
        </div>"""
    script = r"""<script>
(function(){
var nome=document.getElementById('cd-nome'),cid=document.getElementById('cd-cidade'),btn=document.getElementById('cd-btn'),av=document.getElementById('cd-aviso'),res=document.getElementById('cd-res'),rodando=false;
var OK=/^[a-z0-9àáâãéêíóôõúüç-]{2,26}$/;
function limpa(v){v=(v||'').toLowerCase().trim().replace(/^https?:\/\//,'').replace(/^www\./,'').split('/')[0];
 v=v.replace(/\.com\.br$/,'').replace(/\.(com|br|net)$/,'');return v.replace(/\s+/g,'').replace(/\./g,'');}
function valido(n){return OK.test(n)&&n.charAt(0)!=='-'&&n.charAt(n.length-1)!=='-'&&!/^\d+$/.test(n);}
function puny(n){try{return new URL('http://'+n+'.com.br').hostname;}catch(e){return '';}}
function esc(s){return s.replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function data(iso){var d=new Date(iso);return isNaN(d)?'':d.toLocaleDateString('pt-BR',{timeZone:'UTC'});}
function consulta(n){var h=puny(n);if(!h)return Promise.resolve({st:'erro'});
 return fetch('https://rdap.registro.br/domain/'+h,{headers:{accept:'application/rdap+json'}}).then(function(r){
  if(r.status===404)return {st:'livre'};
  if(r.status===200)return r.json().then(function(j){var v='';(j.events||[]).forEach(function(e){if(e.eventAction==='expiration')v=data(e.eventDate);});return {st:'ocupado',vence:v};});
  return {st:'erro'};}).catch(function(){return {st:'erro'};});}
function linha(n,r){var d=esc(n)+'.com.br',t,c='';
 if(r.st==='livre'){t='Parece livre';c='kp-livre';}
 else if(r.st==='ocupado'){t='Já tem dono'+(r.vence?' · vence em '+r.vence:'');c='kp-passou';}
 else{t='Não consegui consultar';c='';}
 return '<li class="'+c+'"><span>'+d+'</span><strong>'+t+'</strong></li>';}
function sugestoes(n,c){var s=[],add=function(x){if(x!==n&&valido(x)&&s.indexOf(x)<0)s.push(x);};
 if(c){add(n+c);add(n+'-'+c);}add(n+'oficial');add(n+'br');return s.slice(0,4);}
function roda(){if(rodando)return;var n=limpa(nome.value),c=limpa(cid.value).replace(/[^a-z0-9àáâãéêíóôõúüç]/g,'');
 if(!n){res.innerHTML='';av.textContent='Digite o nome que você quer, sem o .com.br.';return;}
 if(!valido(n)){res.innerHTML='';av.textContent='O nome precisa ter de 2 a 26 caracteres: letras, números ou hífen, sem começar ou terminar com hífen e sem ser só número.';return;}
 av.textContent='Consultando...';rodando=true;btn.disabled=true;res.innerHTML='';
 var lista=[n].concat(sugestoes(n,c)),i=0;
 (function prox(){if(i>=lista.length){rodando=false;btn.disabled=false;av.textContent=lista.length>1?'A primeira linha é o nome que você digitou; as outras são sugestões.':'';return;}
  var x=lista[i++];consulta(x).then(function(r){res.insertAdjacentHTML('beforeend',linha(x,r));setTimeout(prox,350);});})();}
btn.addEventListener('click',roda);
[nome,cid].forEach(function(e){e.addEventListener('keydown',function(ev){if(ev.key==='Enter'){ev.preventDefault();roda();}});});
})();
</script>"""
    secoes = [
        ("Como ler o resultado", [
            "<strong>Parece livre:</strong> a base pública do Registro.br não tem esse domínio. Na maioria das vezes dá para registrar na hora. Confirme no site do <a class=\"kp-link\" href=\"https://registro.br/\" target=\"_blank\" rel=\"noopener\">Registro.br</a>, porque alguns nomes são reservados ou estão em processo de liberação e só aparecem lá.",
            "<strong>Já tem dono:</strong> alguém já registrou. A ferramenta mostra a data de vencimento, mas um domínio vencido não fica livre no mesmo dia: ele passa por um período em que o dono ainda pode renovar e depois por um processo de liberação do Registro.br.",
            "<strong>Não consegui consultar:</strong> a base do Registro.br limita consultas seguidas. Espere um minuto e tente de novo.",
        ]),
        ("Está livre. E agora?", [
            "Registre no seu nome, com o seu CPF ou o CNPJ da empresa, direto no Registro.br. O .com.br custa cerca de R$ 40 por ano. O passo a passo está em <a class=\"kp-link\" href=\"/blog/como-registrar-dominio-com-br/\">como registrar um domínio .com.br</a>.",
            "Não deixe para depois um nome que você gostou: o registro é de quem pedir primeiro. E não deixe o domínio no nome de quem vai fazer o seu site. Se um dia vocês pararem de trabalhar juntos, o endereço do site e do e-mail continua seu.",
        ]),
        ("Como escolher um bom nome", [
            "Curto, fácil de falar ao telefone e sem letra que gere dúvida. Se você precisa soletrar o nome toda vez, o cliente vai errar. Evite hífen quando der: as pessoas esquecem dele.",
            "O nome do negócio é a primeira opção. Se estiver ocupado, juntar a cidade ou o que você faz costuma funcionar: docesdaanatoledo, anadocesfinos. Não use marca de outra empresa no nome, mesmo que o domínio esteja livre, porque o dono da marca pode pedir o domínio de volta.",
            "Com o domínio registrado, você já pode ter um <a class=\"kp-link\" href=\"/blog/email-com-dominio-proprio/\">e-mail com domínio próprio</a>, como contato@seunegocio.com.br, mesmo antes de ter site.",
        ]),
    ]
    faq = [
        ("A consulta é oficial?", "A ferramenta consulta a base pública de dados de domínios do Registro.br (RDAP), a mesma informação que o Registro.br mostra. O registro em si só é feito no site do Registro.br."),
        ("Quais nomes são aceitos no .com.br?", "De 2 a 26 caracteres, com letras, números, hífen e letras com acento ou ç. O nome não pode começar nem terminar com hífen e não pode ser só número."),
        ("Pessoa física pode registrar .com.br?", "Pode. O .com.br aceita CPF ou CNPJ. Para empresa, prefira o CNPJ, assim o domínio fica com o negócio."),
        ("Vocês guardam o nome que eu pesquisei?", "Não. A consulta sai do seu navegador direto para o Registro.br; a Kimera não recebe nem guarda o que você digita."),
    ]
    return form, script, secoes, faq


PALETA = dict(
    slug="paleta-de-cores",
    nome="Gerador de paleta de cores para marca",
    curto="Paleta de cores",
    title="Gerador de Paleta de Cores para Marca (Grátis, com HEX)",
    h1='Gerador de paleta de cores <em>para a sua marca</em>',
    desc="Escolha a cor principal da sua marca e receba uma paleta com tons de apoio, cor de destaque e teste de leitura. Grátis, sem cadastro, com códigos HEX.",
    lead="Escolha a cor principal do seu negócio. A ferramenta monta os tons de apoio, sugere uma cor de destaque e mostra se o texto fica legível em cima de cada cor.",
)


def _corpo_paleta(g):
    form = """        <div class="kp-tool">
          <div class="kp-tool-campos">
            <label class="kp-campo"><span>Cor principal da marca</span><input type="color" id="pc-cor" value="#e11d2a"></label>
            <label class="kp-campo"><span>Ou digite o código HEX</span><input type="text" id="pc-hex" value="#e11d2a" maxlength="7" spellcheck="false" autocapitalize="none"></label>
            <p class="kp-tool-aviso" id="pc-aviso" role="status" aria-live="polite">Toque numa cor da paleta para copiar o código.</p>
          </div>
          <div class="kp-tool-saida">
            <ul class="pc-lista" id="pc-lista" aria-label="Paleta gerada"></ul>
            <div class="pc-amostra" id="pc-amostra"><strong>Nome do seu negócio</strong><span>Assim fica um botão e um título com a sua cor.</span><em id="pc-btn">Pedir orçamento</em></div>
          </div>
        </div>"""
    script = r"""<script>
(function(){var c=document.getElementById('pc-cor'),h=document.getElementById('pc-hex'),l=document.getElementById('pc-lista'),av=document.getElementById('pc-aviso'),am=document.getElementById('pc-amostra'),bt=document.getElementById('pc-btn');
function hx2rgb(x){x=x.replace('#','');return[0,2,4].map(function(i){return parseInt(x.substr(i,2),16);});}
function rgb2hsl(r,g,b){r/=255;g/=255;b/=255;var M=Math.max(r,g,b),m=Math.min(r,g,b),H=0,S=0,L=(M+m)/2,d=M-m;if(d){S=L>.5?d/(2-M-m):d/(M+m);H=M===r?(g-b)/d+(g<b?6:0):M===g?(b-r)/d+2:(r-g)/d+4;H*=60;}return[H,S,L];}
function hsl2hx(H,S,L){H=((H%360)+360)%360;S=Math.max(0,Math.min(1,S));L=Math.max(0,Math.min(1,L));var k=function(n){return(n+H/30)%12;},a=S*Math.min(L,1-L),f=function(n){var v=L-a*Math.max(-1,Math.min(k(n)-3,Math.min(9-k(n),1)));return('0'+Math.round(v*255).toString(16)).slice(-2);};return'#'+f(0)+f(8)+f(4);}
function lum(x){return hx2rgb(x).map(function(v){v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4);}).reduce(function(s,v,i){return s+v*[.2126,.7152,.0722][i];},0);}
function contraste(a,b){var x=lum(a),y=lum(b);return(Math.max(x,y)+.05)/(Math.min(x,y)+.05);}
function leg(fundo){var w=contraste(fundo,'#ffffff'),k=contraste(fundo,'#111111');var cor=w>=k?'#ffffff':'#111111',r=Math.max(w,k);return{cor:cor,r:r,ok:r>=4.5};}
function gera(x){var t=rgb2hsl.apply(null,hx2rgb(x)),H=t[0],S=t[1],L=t[2];
return[['Principal',x],['Escura (texto e rodapé)',hsl2hx(H,Math.min(S,.6),.16)],['Média',hsl2hx(H,S,Math.max(.25,L-.15))],['Clara',hsl2hx(H,S*.7,Math.min(.85,L+.3))],['Fundo suave',hsl2hx(H,S*.5,.96)],['Destaque (cor oposta)',hsl2hx(H+180,Math.max(S,.5),Math.min(Math.max(L,.4),.6))],['Neutra (cinza da marca)',hsl2hx(H,.08,.45)]];}
function at(x){if(!/^#[0-9a-fA-F]{6}$/.test(x))return;x=x.toLowerCase();c.value=x;h.value=x;
l.innerHTML=gera(x).map(function(p){var g=leg(p[1]);return'<li><button type="button" data-hex="'+p[1]+'" style="background:'+p[1]+';color:'+g.cor+'"><strong>'+p[1].toUpperCase()+'</strong><span>'+p[0]+'</span><small>'+(g.ok?'Texto legível':'Texto difícil de ler')+'</small></button></li>';}).join('');
var g=leg(x);am.style.borderColor=x;am.querySelector('strong').style.color=x;bt.style.background=x;bt.style.color=g.cor;}
c.addEventListener('input',function(){at(c.value);});h.addEventListener('input',function(){var v=h.value.trim();if(v[0]!=='#')v='#'+v;at(v);});
l.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var v=b.getAttribute('data-hex').toUpperCase();(navigator.clipboard?navigator.clipboard.writeText(v):Promise.reject()).then(function(){av.textContent='Copiado: '+v;},function(){av.textContent='Código: '+v;});});
at(c.value);})();
</script>"""
    secoes = [
        ("Como a paleta é montada", [
            "A ferramenta parte da sua cor principal e mexe só na claridade e na intensidade dela para criar os tons de apoio: uma versão escura para textos e rodapé, uma média, uma clara e um fundo bem suave. Como todas vêm da mesma cor, elas combinam entre si.",
            "A <strong>cor de destaque</strong> é a oposta no círculo das cores. Ela serve para chamar atenção em poucos lugares, como um selo de promoção ou um detalhe no Instagram. Usada em tudo, ela briga com a principal.",
            "A <strong>neutra</strong> é um cinza puxado para a cor da marca. Fica melhor que um cinza puro em textos secundários, linhas e ícones.",
        ]),
        ("O teste de leitura", [
            "Cada cor mostra se um texto branco ou preto em cima dela fica fácil de ler. O cálculo segue a regra de contraste usada em acessibilidade na web (WCAG): abaixo de 4,5 para 1, o texto pequeno fica difícil de ler, principalmente no celular e no sol.",
            "Se a sua cor principal aparecer como \"difícil de ler\", ela ainda pode ser a cor da marca. Só não use ela de fundo atrás de texto pequeno: deixe para títulos grandes, ícones e detalhes.",
        ]),
        ("Paleta pronta não é identidade visual", [
            "A paleta ajuda a manter o Instagram, o cardápio e o site com a mesma cara. Uma <a class=\"kp-link\" href=\"/identidade-visual/\">identidade visual</a> completa vai além: logo com versões, fontes, regras de uso e as cores com os códigos certos para impressão. Se a sua marca ainda não tem logo, vale fazer as duas coisas juntas. As <a class=\"kp-link\" href=\"/artes-para-redes-sociais/\">artes para redes sociais</a> da Kimera já saem no padrão da sua paleta.",
            "Para entender como escolher a cor principal, leia <a class=\"kp-link\" href=\"/blog/cores-da-marca/\">como escolher as cores da sua marca</a>.",
        ]),
    ]
    faq = [
        ("Posso usar essas cores no Canva?", "Pode. Copie o código HEX de cada cor e cole no Canva, no Instagram ou em qualquer programa de arte. No Canva, dá para salvar a paleta no kit de marca."),
        ("Para impressão serve o código HEX?", "O HEX é para tela. Para gráfica, a cor precisa ser convertida para CMYK, e o resultado muda conforme o papel. Numa identidade visual feita por designer, os dois códigos já vêm definidos."),
        ("A cor que eu escolho fica salva?", "Não. A paleta é montada no seu navegador e nada é enviado para servidor."),
    ]
    return form, script, secoes, faq


CORPOS = {"link-whatsapp": _corpo_link, "qr-code-whatsapp": _corpo_qr,
          "assinatura-de-email": _corpo_assinatura, "contador-de-caracteres": _corpo_contador,
          "consultar-dominio": _corpo_dominio, "paleta-de-cores": _corpo_paleta}
TODAS.insert(0, DOMINIO)
TODAS.append(PALETA)


def gerar_ferramenta(g, f):
    E = g.E
    path = f"{BASE}{f['slug']}/"
    trail = [("Início", "/"), ("Ferramentas grátis", BASE), (f["curto"], path)]
    form, script, secoes, faq = CORPOS[f["slug"]](g)
    outras = "\n".join(
        f'          <a class="kp-card" href="{BASE}{x["slug"]}/"><h3>{E(x["nome"])}</h3><p>{E(x["lead"])}</p></a>'
        for x in TODAS if x is not f)
    sec_html = "\n".join(f"""    <section class="kp-section" aria-labelledby="s{i}-t">
      <div class="container kp-split">
        <div><h2 class="kp-h2" id="s{i}-t">{E(t)}</h2></div>
        <div class="kp-prose">
{chr(10).join(f"          <p>{p}</p>" for p in ps)}
        </div>
      </div>
    </section>""" for i, (t, ps) in enumerate(secoes))
    msg = "Olá! Vim pelas ferramentas grátis da Kimera Co. e quero saber do Site Simples."
    body = f"""    <section class="kp-hero" aria-labelledby="h1">
      <div class="container">
        {g.breadcrumb_html(trail)}
        <p class="kp-eyebrow">Ferramenta grátis · sem cadastro</p>
        <h1 class="kp-h1" id="h1">{f['h1']}</h1>
        <p class="kp-lead">{E(f['lead'])}</p>
{form}
        <p class="kp-fonte">Roda no seu navegador: nada do que você digita é enviado para servidor.</p>
      </div>
    </section>

{sec_html}

    <section class="kp-section" aria-labelledby="oferta-t">
      <div class="container kp-split">
        <div><h2 class="kp-h2" id="oferta-t">Quer um site para colocar tudo isso?</h2></div>
        <div class="kp-prose">
          <p>O <a class="kp-link" href="/site-barato/">Site Simples</a> é uma página com o que o seu negócio faz, fotos, endereço ou área de atendimento e botão de WhatsApp com mensagem pronta, no seu próprio domínio. Preço fixo, feito por gente, sem mensalidade de plataforma.</p>
        </div>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="faq-t">
      <div class="container">
        <div class="kp-head"><h2 class="kp-h2" id="faq-t">Perguntas frequentes</h2></div>
{g.faq_html(faq)}
      </div>
    </section>

    <section class="kp-section" aria-labelledby="mais-t">
      <div class="container">
        <div class="kp-head"><h2 class="kp-h2" id="mais-t">Outras ferramentas grátis</h2></div>
        <div class="kp-grid">
{outras}
        </div>
      </div>
    </section>
{script}"""
    graph = [
        {"@type": "WebPage", "@id": g.SITE + path, "url": g.SITE + path, "name": f["title"], "description": f["desc"],
         "inLanguage": "pt-BR", "isPartOf": {"@id": g.SITE + "/#website"}},
        {"@type": "WebApplication", "name": f["nome"], "url": g.SITE + path, "applicationCategory": "BusinessApplication",
         "operatingSystem": "Qualquer (navegador)", "isAccessibleForFree": True, "inLanguage": "pt-BR",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "BRL"}, "provider": g.org_ref()},
        g.breadcrumb_schema(trail),
        g.faq_schema(faq),
    ]
    return g.page(path, f["title"], f["desc"], body, graph, wpp_msg=msg)


def gerar_hub(g):
    E = g.E
    path = BASE
    trail = [("Início", "/"), ("Ferramentas grátis", path)]
    title = "Ferramentas Grátis para Pequenos Negócios | Kimera Co."
    desc = "Ferramentas grátis e sem cadastro: consulta de domínio .com.br, link e QR Code do WhatsApp, assinatura de e-mail, paleta de cores e contador de caracteres."
    cards = "\n".join(
        f'          <a class="kp-card" href="{BASE}{x["slug"]}/"><h3>{E(x["nome"])}</h3><p>{E(x["lead"])}</p></a>' for x in TODAS)
    body = f"""    <section class="kp-hero" aria-labelledby="h1">
      <div class="container">
        {g.breadcrumb_html(trail)}
        <p class="kp-eyebrow">Grátis · sem cadastro · roda no navegador</p>
        <h1 class="kp-h1" id="h1">Ferramentas grátis <em>para pequenos negócios</em></h1>
        <p class="kp-lead">Coisas pequenas que fazem o cliente chegar mais fácil até você: consulta de domínio .com.br, link e QR Code do WhatsApp, assinatura de e-mail, paleta de cores para a marca e textos no tamanho certo para a bio e para o Google.</p>
      </div>
    </section>

    <section class="kp-section" aria-labelledby="lista-t">
      <div class="container">
        <div class="kp-head"><h2 class="kp-h2" id="lista-t">Escolha a ferramenta</h2></div>
        <div class="kp-grid">
          <a class="kp-card" href="/orcamento-de-site/"><h3>Simulador de orçamento de site</h3><p>Responda poucas perguntas, veja uma prévia do seu site, consulte o domínio e peça o orçamento pelo WhatsApp.</p></a>
{cards}
        </div>
      </div>
    </section>"""
    graph = [
        {"@type": "CollectionPage", "@id": g.SITE + path, "url": g.SITE + path, "name": title, "description": desc,
         "inLanguage": "pt-BR", "isPartOf": {"@id": g.SITE + "/#website"}},
        g.breadcrumb_schema(trail),
    ]
    return g.page(path, title, desc, body, graph)


def gerar_ferramentas(g):
    out = [("ferramentas", gerar_hub(g))]
    for f in TODAS:
        out.append(("ferramenta", gerar_ferramenta(g, f)))
    return out
