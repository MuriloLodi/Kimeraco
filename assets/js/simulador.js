/* Simulador de orçamento de site (/orcamento-de-site/). Dados em window.KS (gerado por _build/simulador.py).
   Tudo roda no navegador. A única chamada externa é a consulta de domínio na base pública do Registro.br (RDAP). */
(function () {
  if (!window.KS) return;
  var K = window.KS;
  function $(id) { return document.getElementById(id); }
  var el = {
    nome: $('ks-nome'), seg: $('ks-seg'), cidade: $('ks-cidade'), serv: $('ks-serv'), cor: $('ks-cor'),
    logo: $('ks-logo'), email: $('ks-email'), dom: $('ks-dom'), domBtn: $('ks-dom-btn'), domRes: $('ks-dom-res'),
    tela: $('ks-tela'), url: $('ks-url'), res: $('ks-resultado')
  };
  var domEstado = null; // {nome, st:'livre'|'ocupado'|'erro', vence}

  function esc(s) {
    return String(s || '').replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function semAcento(s) { return String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }
  function slugDom(s) { return semAcento(s).toLowerCase().replace(/[^a-z0-9]+/g, '').slice(0, 26); }
  function tam() { var r = document.querySelector('input[name="ks-tam"]:checked'); return r ? r.value : 'uma'; }
  function brl(n) { return 'R$ ' + String(n).replace(/\B(?=(\d{3})+(?!\d))/g, '.'); }

  function nome() { return el.nome.value.trim() || el.nome.placeholder; }
  function cidade() { return el.cidade.value.trim(); }
  function servicos() {
    var s = el.serv.value.split(',').map(function (x) { return x.trim(); }).filter(Boolean).slice(0, 3);
    return s.length ? s : K.seg[el.seg.value].serv;
  }
  function dominio() {
    var d = el.dom.value.trim().toLowerCase().replace(/^https?:\/\//, '').replace(/^www\./, '').replace(/\.com\.br$/, '').replace(/\s+/g, '');
    return d || slugDom(nome());
  }

  // Cor do texto em cima da cor da marca: preto ou branco, o que tiver mais contraste.
  function textoSobre(hex) {
    var h = (hex || '#e11d2a').replace('#', '');
    var r = parseInt(h.substr(0, 2), 16) / 255, g = parseInt(h.substr(2, 2), 16) / 255, b = parseInt(h.substr(4, 2), 16) / 255;
    var lin = function (c) { return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); };
    var L = 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b);
    return L > 0.4 ? '#111' : '#fff';
  }

  function plano() {
    var t = tam(), e = +el.email.value, logo = el.logo.checked;
    if (t === 'loja') return 'loja';
    if (t === 'completo') return 'premium';
    if (logo || e >= 3) return 'profissional';
    if (t === 'algumas' || e === 1) return 'essencial';
    return 'simples';
  }

  function previa() {
    var cor = el.cor.value || '#e11d2a', txt = textoSobre(cor), n = nome(), c = cidade(), seg = K.seg[el.seg.value];
    var cards = servicos().map(function (s) {
      return '<div class="ks-p-card"><span style="background:' + esc(cor) + '"></span>' + esc(s) + '</div>';
    }).join('');
    el.dom.placeholder = slugDom(n) || 'seunegocio';
    el.serv.placeholder = seg.serv.join(', ');
    el.url.textContent = dominio() + '.com.br';
    el.tela.style.setProperty('--ks-cor', cor);
    el.tela.innerHTML =
      '<div class="ks-p-nav"><span class="ks-p-logo" style="background:' + esc(cor) + ';color:' + txt + '">' + esc(n.charAt(0).toUpperCase()) + '</span><strong>' + esc(n) + '</strong><span class="ks-p-menu" aria-hidden="true">☰</span></div>' +
      '<div class="ks-p-hero" style="background:linear-gradient(160deg,' + esc(cor) + '22,transparent 70%)">' +
      '<p class="ks-p-tag">' + esc(seg.tag) + (c ? ' em ' + esc(c) : '') + '</p>' +
      '<h3>' + esc(n) + '</h3>' +
      '<span class="ks-p-btn" style="background:' + esc(cor) + ';color:' + txt + '">Pedir pelo WhatsApp</span></div>' +
      '<div class="ks-p-sec"><p class="ks-p-tit">O que fazemos</p>' + cards + '</div>' +
      '<div class="ks-p-sec"><p class="ks-p-tit">Onde atendemos</p><p class="ks-p-txt">' + esc(c || 'Sua cidade') + ' e região</p></div>' +
      '<div class="ks-p-foot">' + esc(dominio()) + '.com.br</div>';
  }

  function resultado() {
    var p = plano(), P = K.planos[p], simples = p === 'simples', loja = p === 'loja';
    var criacao = simples && K.preco ? brl(K.preco) + ' (preço fixo)' : 'Sob orçamento, fechado no WhatsApp';
    var hosp = simples ? 'Sem mensalidade' : (loja ? 'Depende da plataforma da loja' : brl(K.hosp) + ' por mês');
    var ano;
    if (simples && K.preco) ano = brl(K.preco + K.dom) + ' no total (site + domínio)';
    else if (loja) ano = 'Domínio de cerca de ' + brl(K.dom) + ' + projeto e plataforma da loja';
    else ano = brl(K.dom + 12 * K.hosp) + ' de domínio e hospedagem + o valor do projeto';
    var dom = '';
    if (domEstado && domEstado.nome === dominio()) {
      dom = domEstado.st === 'livre' ? '<tr><th scope="row">Domínio ' + esc(dominio()) + '.com.br</th><td>Parece livre. Registre logo no seu nome.</td></tr>'
        : domEstado.st === 'ocupado' ? '<tr><th scope="row">Domínio ' + esc(dominio()) + '.com.br</th><td>Já tem dono. Teste outra opção acima.</td></tr>' : '';
    }
    el.res.innerHTML =
      '<div class="ks-res-head"><p class="kp-eyebrow">Plano indicado para você</p><h2 class="kp-h2">' + esc(P.nome) + '</h2><p>' + esc(P.resumo) + '</p></div>' +
      '<div class="kp-table-wrap"><table class="kp-table"><tbody>' +
      '<tr><th scope="row">Criação do site</th><td>' + criacao + '</td></tr>' +
      '<tr><th scope="row">Prazo de entrega</th><td>' + esc(P.prazo) + '</td></tr>' +
      '<tr><th scope="row">Domínio .com.br</th><td>Cerca de ' + brl(K.dom) + ' por ano, no seu nome</td></tr>' +
      '<tr><th scope="row">Hospedagem</th><td>' + hosp + '</td></tr>' +
      dom +
      '<tr><th scope="row">Primeiro ano</th><td>' + ano + '</td></tr>' +
      '</tbody></table></div>' +
      '<div class="kp-actions"><a class="btn btn-primary" id="ks-wpp" target="_blank" rel="noopener noreferrer" href="' + esc(linkWpp(P)) + '">Receber o orçamento no WhatsApp</a>' +
      '<a class="btn btn-secondary" href="' + esc(P.url) + '">Ver o que vem no plano</a></div>';
  }

  function linkWpp(P) {
    var t = { uma: 'uma página', algumas: 'algumas páginas', completo: 'site completo', loja: 'loja com pagamento no site' }[tam()];
    var linhas = [
      'Olá! Fiz o simulador de orçamento no site da Kimera Co.',
      'Negócio: ' + nome() + ' (' + el.seg.options[el.seg.selectedIndex].text + ')' + (cidade() ? ' em ' + cidade() : ''),
      'Serviços: ' + servicos().join(', '),
      'Site: ' + t + (el.logo.checked ? ', com identidade visual' : '') + ', e-mails: ' + el.email.options[el.email.selectedIndex].text,
      'Domínio: ' + dominio() + '.com.br' + (domEstado && domEstado.nome === dominio() ? (domEstado.st === 'livre' ? ' (parece livre)' : domEstado.st === 'ocupado' ? ' (já tem dono)' : '') : ''),
      'Plano indicado: ' + P.nome
    ];
    return 'https://wa.me/' + K.wpp + '?text=' + encodeURIComponent(linhas.join('\n'));
  }

  function atualiza() { previa(); resultado(); }

  function consultaDominio() {
    var d = dominio();
    if (!/^[a-z0-9àáâãéêíóôõúüç-]{2,26}$/.test(d) || d.charAt(0) === '-' || d.charAt(d.length - 1) === '-' || /^\d+$/.test(d)) {
      el.domRes.textContent = 'Use de 2 a 26 caracteres: letras, números ou hífen, sem começar ou terminar com hífen.';
      return;
    }
    var host;
    try { host = new URL('http://' + d + '.com.br').hostname; } catch (e) { return; }
    el.domRes.textContent = 'Consultando ' + d + '.com.br...';
    el.domBtn.disabled = true;
    fetch('https://rdap.registro.br/domain/' + host, { headers: { accept: 'application/rdap+json' } })
      .then(function (r) {
        if (r.status === 404) return { st: 'livre' };
        if (r.status === 200) return r.json().then(function (j) {
          var v = ''; (j.events || []).forEach(function (e) { if (e.eventAction === 'expiration') v = new Date(e.eventDate).toLocaleDateString('pt-BR', { timeZone: 'UTC' }); });
          return { st: 'ocupado', vence: v };
        });
        return { st: 'erro' };
      })
      .catch(function () { return { st: 'erro' }; })
      .then(function (r) {
        r.nome = d; domEstado = r; el.domBtn.disabled = false;
        el.domRes.textContent = r.st === 'livre' ? d + '.com.br parece livre. Confirme e registre no Registro.br, no seu nome.'
          : r.st === 'ocupado' ? d + '.com.br já tem dono' + (r.vence ? ' (vence em ' + r.vence + ')' : '') + '. Tente juntar a cidade ou o que você faz.'
          : 'Não consegui consultar agora. Espere um minuto e tente de novo.';
        resultado();
      });
  }

  ['input', 'change'].forEach(function (ev) { document.getElementById('ks-form').addEventListener(ev, atualiza); });
  el.dom.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); consultaDominio(); } });
  el.domBtn.addEventListener('click', consultaDominio);
  document.getElementById('ks-form').addEventListener('submit', function (e) { e.preventDefault(); });
  atualiza();
})();
