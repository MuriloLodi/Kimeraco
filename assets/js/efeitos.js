// Efeitos da home: granulado, brilho que segue o mouse, cursor, texto que acende ao rolar,
// brilho nos cards, sites rolando dentro do navegador e escolha do tipo de projeto no CTA.
(() => {
  const reduced = document.documentElement.dataset.motion === 'reduced'
    || matchMedia('(prefers-reduced-motion: reduce)').matches;
  const finePointer = matchMedia('(hover: hover) and (pointer: fine)').matches;
  const lerp = (a, b, t) => a + (b - a) * t;
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));

  // ─── granulado + brilho + cursor ──────────────────────────────────
  const grain = document.createElement('div');
  grain.className = 'kx-grain'; grain.setAttribute('aria-hidden', 'true');
  document.body.appendChild(grain);

  if (finePointer && !reduced) {
    const aura = document.createElement('div');
    aura.className = 'kx-aura'; aura.setAttribute('aria-hidden', 'true');
    const dot = document.createElement('div');
    dot.className = 'kx-cursor'; dot.setAttribute('aria-hidden', 'true');
    document.body.append(aura, dot);
    let mx = innerWidth / 2, my = innerHeight / 2, ax = mx, ay = my, cx = mx, cy = my, shown = false;
    addEventListener('pointermove', e => {
      mx = e.clientX; my = e.clientY;
      if (!shown) { shown = true; ax = cx = mx; ay = cy = my; document.documentElement.classList.add('kx-has-cursor'); }
    }, { passive: true });
    document.addEventListener('pointerover', e => {
      dot.classList.toggle('is-link', !!e.target.closest('a, button, [role="button"], .portfolio-card, .kx-browser'));
    });
    document.addEventListener('pointerleave', () => dot.classList.add('is-out'));
    document.addEventListener('pointerenter', () => dot.classList.remove('is-out'));
    (function tick() {
      ax = lerp(ax, mx, 0.08); ay = lerp(ay, my, 0.08);
      cx = lerp(cx, mx, 0.25); cy = lerp(cy, my, 0.25);
      aura.style.transform = `translate3d(${ax}px, ${ay}px, 0)`;
      dot.style.transform = `translate3d(${cx}px, ${cy}px, 0)`;
      requestAnimationFrame(tick);
    })();
  }

  // ─── texto que acende palavra por palavra ─────────────────────────
  const scrubs = [...document.querySelectorAll('[data-scrub]')].map(el => {
    const words = el.textContent.trim().split(/\s+/);
    el.setAttribute('aria-label', el.textContent.trim());
    el.innerHTML = words.map(w => `<span class="kx-w" aria-hidden="true">${w}</span>`).join(' ');
    return { el, spans: [...el.querySelectorAll('.kx-w')], lit: -1 };
  });

  // ─── sites rolando dentro da moldura ──────────────────────────────
  const screens = [...document.querySelectorAll('.kx-vitrine-grid .kx-browser-screen img')]; // o carrossel rola por CSS

  function onScroll() {
    const vh = innerHeight;
    for (const s of scrubs) {
      const r = s.el.getBoundingClientRect();
      const p = reduced ? 1 : clamp((vh * 0.85 - r.top) / (vh * 0.55 + r.height * 0.4), 0, 1);
      const n = Math.round(p * s.spans.length);
      if (n !== s.lit) { s.spans.forEach((w, i) => w.classList.toggle('is-lit', i < n)); s.lit = n; }
    }
    if (!reduced) for (const img of screens) {
      const box = img.parentElement, r = box.getBoundingClientRect();
      if (r.bottom < -50 || r.top > vh + 50) continue;
      const p = clamp((vh - r.top) / (vh + r.height), 0, 1);
      const max = img.offsetHeight - box.offsetHeight;
      img.style.transform = `translate3d(0, ${-max * p}px, 0)`;
    }
  }
  addEventListener('scroll', onScroll, { passive: true });
  addEventListener('resize', onScroll);
  addEventListener('load', onScroll);
  onScroll();

  // ─── Método: cards empilhando (offset de cada um + número de fundo) ─
  document.querySelectorAll('#metodo .metodo-step').forEach((st, i) => {
    st.style.setProperty('--i', i);
    st.dataset.n = String(i + 1).padStart(2, '0');
  });

  // ─── Soluções: a tela fica parada e o conteúdo troca ao rolar ─────
  const sol = document.getElementById('solucoes');
  if (sol) {
    const panels = [...sol.querySelectorAll('.kx-sol-panel')];
    const tabs = [...sol.querySelectorAll('.kx-sol-tabs button')];
    const line = sol.querySelector('.kx-sol-line i');
    let active = -1;
    const setActive = i => {
      if (i === active) return;
      active = i;
      panels.forEach((p, j) => {
        p.classList.toggle('is-active', j === i);
        p.setAttribute('aria-hidden', j === i ? 'false' : 'true');
        p.querySelectorAll('a').forEach(a => a.tabIndex = j === i ? 0 : -1);
      });
      tabs.forEach((t, j) => t.classList.toggle('is-active', j === i));
      sol.dataset.shape = panels[i].dataset.shape; // as partículas leem isto
    };
    const update = () => {
      const r = sol.getBoundingClientRect();
      const total = sol.offsetHeight - innerHeight;
      const p = clamp(-r.top / total, 0, 1);
      if (line) line.style.transform = `scaleX(${p})`;
      setActive(Math.min(panels.length - 1, Math.floor(p * panels.length)));
    };
    tabs.forEach((t, i) => t.addEventListener('click', () => {
      const total = sol.offsetHeight - innerHeight;
      const y = sol.getBoundingClientRect().top + scrollY + total * ((i + 0.5) / panels.length);
      scrollTo({ top: y, behavior: reduced ? 'auto' : 'smooth' });
    }));
    addEventListener('scroll', update, { passive: true });
    addEventListener('resize', update);
    update();
  }

  // ─── Vitrine em arco: os sites giram numa roda grande ─────────────
  const arc = document.querySelector('.kx-carousel');
  if (arc) {
    arc.classList.add('kx-arc');
    const track = arc.querySelector('.kx-carousel-track');
    const base = [...track.children].filter(c => c.getAttribute('aria-hidden') !== 'true');
    let cards = [], R = 1600, step = 0.2, vis = 0.5, off = 0, hover = false, drag = null;

    const layout = () => {
      const w = innerWidth, cw = base[0].offsetWidth, gap = w < 700 ? 18 : 30;
      R = Math.max(w * (w < 700 ? 1.8 : 1.1), 700);
      step = (cw + gap) / R;
      vis = Math.asin(Math.min(1, (w / 2 + cw) / R));
      const n = Math.ceil((Math.ceil(2 * vis / step) + 2) / base.length) * base.length;
      while (track.children.length < n) {
        const c = base[track.children.length % base.length].cloneNode(true);
        c.setAttribute('aria-hidden', 'true');
        c.querySelectorAll('img').forEach(i => i.alt = '');
        track.appendChild(c);
      }
      cards = [...track.children].map((c, i) => (c.hidden = i >= n, c)).filter(c => !c.hidden);
      arc.style.setProperty('--R', R + 'px');
      arc.style.height = (base[0].offsetHeight + 28 + Math.min(220, R * (1 - Math.cos(step)) + 110)) + 'px';
    };

    let last = performance.now();
    const tick = now => {
      const dt = Math.min(0.05, (now - last) / 1000); last = now;
      if (!reduced && !hover && !drag) off -= step * dt / 3.2; // um site a cada ~3 s
      const span = step * cards.length;
      cards.forEach((c, i) => {
        const a = (((i * step + off) % span) + span) % span - span / 2;
        c.style.transform = `rotate(${a}rad)`;
        const d = Math.min(1, Math.abs(a) / vis);
        c.style.setProperty('--dim', (d * 0.7).toFixed(3)); // escurece nas pontas
        c.style.zIndex = 100 - Math.round(d * 99);          // o do meio fica por cima
      });
      requestAnimationFrame(tick);
    };

    arc.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') hover = true; });
    arc.addEventListener('pointerleave', () => { hover = false; });
    arc.addEventListener('pointerdown', e => {
      drag = { x: e.clientX, off, moved: false };
      arc.classList.add('is-drag');
      arc.setPointerCapture(e.pointerId);
    });
    arc.addEventListener('pointermove', e => {
      if (!drag) return;
      const dx = e.clientX - drag.x;
      if (Math.abs(dx) > 4) drag.moved = true;
      off = drag.off + dx / R;
    });
    const solta = () => { drag = null; arc.classList.remove('is-drag'); };
    arc.addEventListener('pointerup', solta);
    arc.addEventListener('pointercancel', solta);

    layout();
    addEventListener('resize', layout);
    addEventListener('load', layout);
    requestAnimationFrame(tick);
  }

  // ─── brilho que segue o mouse nos cards ───────────────────────────
  if (finePointer) {
    document.querySelectorAll('.value-card, .social-num-card, .kx-browser').forEach(card => {
      card.classList.add('kx-spot');
      card.addEventListener('pointermove', e => {
        const r = card.getBoundingClientRect();
        card.style.setProperty('--mx', (e.clientX - r.left) + 'px');
        card.style.setProperty('--my', (e.clientY - r.top) + 'px');
      });
    });
  }

  // ─── CTA: escolhe o tipo de projeto e monta a mensagem ────────────
  const chips = [...document.querySelectorAll('.kx-chip')];
  const cta = document.querySelector('#cta-final .cta-actions .btn-primary');
  if (chips.length && cta) {
    const base = 'Olá! Vim pelo site da Kimera Co. e quero pedir um orçamento';
    const original = cta.href;
    const update = () => {
      const sel = chips.filter(c => c.getAttribute('aria-pressed') === 'true').map(c => c.dataset.tipo);
      if (!sel.length) { cta.href = original; return; }
      const lista = sel.length > 1 ? sel.slice(0, -1).join(', ') + ' e ' + sel.at(-1) : sel[0];
      cta.href = 'https://wa.me/5545999997579?text=' + encodeURIComponent(`${base} de ${lista}.`);
    };
    chips.forEach(c => c.addEventListener('click', () => {
      c.setAttribute('aria-pressed', c.getAttribute('aria-pressed') === 'true' ? 'false' : 'true');
      update();
    }));
  }
})();
