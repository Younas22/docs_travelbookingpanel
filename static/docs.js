(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const root = document.documentElement;

  // menu on phones
  const menu = $('.menu'), shade = $('.shade');
  const toggle = open => { root.classList.toggle('open', open); shade.hidden = !open; menu.setAttribute('aria-expanded', open); if (open) $('.side a').focus({ preventScroll: true }); };
  menu.onclick = () => toggle(!root.classList.contains('open'));
  shade.onclick = () => toggle(false);
  const cur = $('.side [aria-current]'); if (cur) { const s = $('.side'); s.scrollTop = cur.offsetTop - s.clientHeight / 2; }

  // copy buttons
  const done = (b, t) => { const o = b.textContent; b.textContent = t; setTimeout(() => b.textContent = o, 1500); };
  $$('[data-copy]').forEach(b => b.onclick = async () => { await navigator.clipboard.writeText($('code', b.parentNode).textContent); done(b, 'Copied'); });
  const cp = $('.copy'); if (cp) cp.onclick = async () => { const t = await (await fetch(cp.dataset.page)).text(); await navigator.clipboard.writeText(t); done($('span', cp), 'Copied'); };

  // screenshots open large
  const zoom = $('.zoom');
  $$('[data-zoom]').forEach(a => a.onclick = ev => { if (ev.ctrlKey || ev.metaKey) return; ev.preventDefault(); const i = $('img', zoom); i.src = a.href; i.alt = $('img', a).alt; zoom.showModal(); });
  zoom.onclick = () => zoom.close();

  // on this page
  const links = $$('.toc a');
  if (links.length) {
    const heads = links.map(a => document.getElementById(decodeURIComponent(a.hash.slice(1))));
    const mark = () => { let n = -1; heads.forEach((h, i) => { if (h.getBoundingClientRect().top < 140) n = i; }); links.forEach((a, i) => a.classList.toggle('on', i === n)); };
    addEventListener('scroll', mark, { passive: true }); mark();
  }

  // search
  const dlg = $('.search'), input = $('input', dlg), hits = $('.hits'); let data;
  const esc = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const hint = '<p>Type a word, for example booking, markup or wallet.</p>';
  const open = async () => { if (!dlg.open) dlg.showModal(); input.select(); if (!input.value) hits.innerHTML = hint; data ??= await (await fetch('/search.json')).json(); };
  $$('[data-search]').forEach(b => b.onclick = open);
  addEventListener('keydown', ev => { if ((ev.ctrlKey || ev.metaKey) && ev.key.toLowerCase() === 'k' || ev.key === '/' && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)) { ev.preventDefault(); open(); } if (ev.key === 'Escape') toggle(false); });
  dlg.onclick = ev => { if (ev.target === dlg) dlg.close(); };
  input.oninput = () => {
    const words = input.value.toLowerCase().split(/\s+/).filter(Boolean);
    if (!words.length || !data) { hits.innerHTML = hint; return; }
    const found = data.map(p => {
      let score = 0; const t = p.t.toLowerCase(), h = p.h.map(x => x[1]).join(' ').toLowerCase(), x = (p.d + ' ' + p.x).toLowerCase();
      for (const w of words) { const s = (t.includes(w) ? 12 : 0) + (h.includes(w) ? 5 : 0) + (x.includes(w) ? 1 + Math.min(3, x.split(w).length - 2) : 0); if (!s) return null; score += s; }
      const head = p.h.find(y => words.some(w => y[1].toLowerCase().includes(w))), full = p.d + ' ' + p.x, at = full.toLowerCase().indexOf(words[0]), from = Math.max(0, full.lastIndexOf(' ', Math.max(0, at - 40)));
      return { p, score, head, bit: (from ? '…' : '') + full.slice(from, from + 130).trim() + '…' };
    }).filter(Boolean).sort((a, b) => b.score - a.score).slice(0, 8);
    const re = new RegExp('(' + words.map(w => esc(w).replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|') + ')', 'gi');
    hits.innerHTML = found.length ? found.map(({ p, head, bit }, i) => `<a href="${p.u}${head ? '#' + head[0] : ''}"${i ? '' : ' class="on"'}><small>${p.s}</small><b>${esc(p.t)}${head ? ': ' + esc(head[1]) : ''}</b>${esc(bit).replace(re, '<mark>$1</mark>')}</a>`).join('') : '<p>Nothing found. Try another word, or ask us on WhatsApp.</p>';
  };
  input.onkeydown = ev => {
    const a = $$('a', hits), n = a.findIndex(x => x.classList.contains('on'));
    if (ev.key === 'Enter') { ev.preventDefault(); if (a[n]) { dlg.close(); location.href = a[n].href; } }
    if (/^Arrow(Up|Down)$/.test(ev.key) && a.length) { ev.preventDefault(); a[n]?.classList.remove('on'); const m = a[(n + (ev.key === 'ArrowDown' ? 1 : -1) + a.length) % a.length]; m.classList.add('on'); m.scrollIntoView({ block: 'nearest' }); }
  };
  hits.onclick = ev => { if (ev.target.closest('a')) dlg.close(); };
})();
