{
const CARDS = __CARDS__;
const WAYS = __WAYS__;
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const store = {get(k, d) { try { return JSON.parse(localStorage.getItem('tg.' + k)) ?? d } catch (e) { return d } },
               set(k, v) { try { localStorage.setItem('tg.' + k, JSON.stringify(v)) } catch (e) {} }};
const state = {filter: store.get('filter', 'All'), way: store.get('way', 'od'), grid: store.get('grid', false), small: store.get('small', false), cmp: store.get('cmp', [])};
const META = ['All', 'Selected', 'Recommended', 'Exchange', 'Route', 'Hub', 'Flow', 'Layer', 'Link'];
const px16 = u => (u * 16 / 24).toFixed(2);
const gridSvg = '<svg class="gr" viewBox="0 0 24 24" aria-hidden="true"><g stroke="currentColor" stroke-width=".05" opacity=".35">' +
  Array.from({length: 25}, (_, i) => `<path d="M${i} 0V24M0 ${i}H24"/>`).join('') +
  '</g><rect x="2" y="2" width="20" height="20" fill="none" stroke="#FB9800" stroke-width=".08" stroke-dasharray=".4 .3"/></svg>';
const way = () => WAYS.find(w => w.k === state.way) || WAYS[0];

function card(c) {
  const w = way(), s = state.small ? 's' : 'c', on = state.cmp.includes(c.id);
  return `<article class="card cut9" data-id="${c.id}">
    <div class="stage" style="--bgc:${w.bg};--fgc:${w.fg};color:${w.fg}">
      <svg class="big" viewBox="0 0 24 24" role="img" aria-label="${c.name} candidate"><use href="#${s}${c.id}"/></svg>${gridSvg}
      <div class="ladder" aria-hidden="true">${[32, 24, 16].map(z => `<svg style="width:${z}px;height:${z}px" viewBox="0 0 24 24"><use href="#${z < 32 ? 's' : 'c'}${c.id}"/></svg>`).join('')}</div>
      ${c.sel ? '<span class="rb st st-canon">Selected</span>' : c.rec ? '<span class="rb st st-open">Round-2 shortlist</span>' : ''}
    </div>
    <div class="body">
      <h3><span class="id">${c.id}</span>${c.name}<span class="en">${c.en} · ${c.meta}</span></h3>
      <p>${c.why}</p>
      <div class="meta"><span>Parts <b>${c.m.pieces}</b></span><span>Min gap <b>${px16(c.ms.min_gap)} px</b> at 16</span><span>Ink <b>${Math.round(c.m.ink * 100)}%</b></span></div>
      <div class="acts"><button class="btn ghost" type="button" data-det="${c.id}">Details</button>
      <label class="tog"><input type="checkbox" data-cmp="${c.id}" ${on ? 'checked' : ''} ${!on && state.cmp.length >= 3 ? 'disabled' : ''}> Compare</label></div>
    </div></article>`;
}

function render() {
  const list = CARDS.filter(c => state.filter === 'All' || (state.filter === 'Recommended' ? c.rec : state.filter === 'Selected' ? c.sel : c.meta === state.filter));
  $('#cards').innerHTML = list.map(card).join('');
  $('#none').hidden = list.length > 0;
  $$('#filters .chip').forEach(b => b.setAttribute('aria-pressed', b.dataset.f === state.filter));
  document.body.classList.toggle('grid-on', state.grid);
  tray();
}

function tray() {
  $('#tray').hidden = state.cmp.length === 0;
  $('#trayItems').innerHTML = state.cmp.map(id => `<svg viewBox="0 0 24 24" role="img" aria-label="${CARDS.find(c => c.id === id).name}"><use href="#c${id}"/></svg>`).join('');
  $('#trayOpen').disabled = state.cmp.length < 2;
  document.body.style.paddingBottom = state.cmp.length ? '72px' : '';
}

function ladder(id, cls) {
  return `<div class="surf ${cls}">${[96, 48, 32, 24, 16].map(z => `<svg style="width:${z}px;height:${z}px" viewBox="0 0 24 24"><use href="#${z < 32 ? 's' : 'c'}${id}"/></svg>`).join('')}</div>`;
}
const tileSvg = (id, bg, fg, z) => `<svg style="width:${z}px;height:${z}px" viewBox="0 0 24 24"><path fill="${bg}" d="M0 0H17.28L24 6.72V24H0Z"/><g transform="translate(4.8 4.8) scale(.6)" fill="${fg}"><use href="#c${id}"/></g></svg>`;

function details(id) {
  const c = CARDS.find(x => x.id === id);
  $('#detTitle').textContent = `${c.id} ${c.name} · ${c.en}`;
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path fill="currentColor" fill-rule="evenodd" d="${c.d}"/></svg>`;
  $('#detBody').innerHTML = `<div class="det"><div>${ladder(c.id, 'dk')}${ladder(c.id, 'lt')}
    <div class="tiles">${tileSvg(c.id, '#0B0B0C', '#FB9800', 96)}${tileSvg(c.id, '#F7F6F3', '#1D1D1D', 96)}<span class="osm" style="width:96px;height:96px"><svg viewBox="0 0 24 24"><rect width="24" height="24" fill="#161618"/><g transform="translate(4.8 4.8) scale(.6)" fill="#FB9800"><use href="#c${c.id}"/></g></svg></span>${tileSvg(c.id, '#0B0B0C', '#FB9800', 32)}</div></div>
    <div><dl><dt>Metaphor</dt><dd>${c.meta}</dd><dt>Why</dt><dd>${c.why}</dd><dt>Geometry</dt><dd>${c.prov}</dd>
    <dt>Parts</dt><dd>${c.m.pieces}</dd><dt>Min gap</dt><dd>${c.ms.min_gap}u, ${px16(c.ms.min_gap)} px at 16 px</dd><dt>Min feature</dt><dd>${c.m.min_feature}u, ${px16(c.m.min_feature)} px at 16 px</dd>
    <dt>Ink cover</dt><dd>${Math.round(c.m.ink * 100)}% of the live area</dd><dt>File</dt><dd><code>${c.file}</code></dd></dl>
    <p style="margin-top:16px"><button class="btn ghost" type="button" id="copySvg">Copy SVG</button> <span id="copyMsg" class="label" role="status"></span></p><pre>${svg.replace(/</g, '&lt;')}</pre></div></div>`;
  $('#copySvg').onclick = () => navigator.clipboard.writeText(svg).then(() => $('#copyMsg').textContent = 'Copied', () => $('#copyMsg').textContent = 'Copy blocked here; select the code below');
  $('#det').showModal();
}

function compare() {
  $('#cmpBody').innerHTML = state.cmp.map(id => { const c = CARDS.find(x => x.id === id);
    return `<div class="cmpcol"><h3>${c.id} ${c.name}</h3>${ladder(id, 'dk')}${ladder(id, 'lt')}<div class="tiles" style="display:flex;gap:10px">${tileSvg(id, '#0B0B0C', '#FB9800', 64)}${tileSvg(id, '#F7F6F3', '#1D1D1D', 64)}</div></div>`; }).join('');
  $('#cmp').showModal();
}

function play(id) {
  const wrap = document.getElementById(id), s = wrap.querySelector('.asm');
  s.removeAttribute('data-step'); s.classList.remove('go', 'done'); void s.getBoundingClientRect();
  if (document.body.classList.contains('rm') || matchMedia('(prefers-reduced-motion: reduce)').matches) { s.classList.add('done'); return; }
  s.classList.add('go');
  s.addEventListener('animationend', function f(e) { if (e.target.closest('.pk') && e.animationName === 'keyCol') { s.classList.remove('go'); s.classList.add('done'); s.removeEventListener('animationend', f); } });
}

$('#filters').innerHTML = META.map(f => `<button class="chip" type="button" data-f="${f}">${f === 'Recommended' ? 'Round-2 shortlist' : f}</button>`).join('');
$('#way').innerHTML = WAYS.map(w => `<option value="${w.k}">${w.n}</option>`).join('');
$('#way').value = state.way; $('#gridOn').checked = state.grid; $('#smallOn').checked = state.small;
$('#filters').addEventListener('click', e => { const b = e.target.closest('.chip'); if (!b) return; state.filter = b.dataset.f; store.set('filter', state.filter); render(); });
$('#way').addEventListener('change', e => { state.way = e.target.value; store.set('way', state.way); render(); });
$('#gridOn').addEventListener('change', e => { state.grid = e.target.checked; store.set('grid', state.grid); render(); });
$('#smallOn').addEventListener('change', e => { state.small = e.target.checked; store.set('small', state.small); render(); });
$('#cards').addEventListener('click', e => { const d = e.target.closest('[data-det]'); if (d) details(d.dataset.det); });
$('#cards').addEventListener('change', e => { const c = e.target.closest('[data-cmp]'); if (!c) return;
  const id = c.dataset.cmp; state.cmp = c.checked ? [...new Set([...state.cmp, id])].slice(0, 3) : state.cmp.filter(x => x !== id); store.set('cmp', state.cmp); render(); });
$('#trayOpen').addEventListener('click', compare);
$('#trayClear').addEventListener('click', () => { state.cmp = []; store.set('cmp', []); render(); });
$$('dialog [data-close]').forEach(b => b.addEventListener('click', () => b.closest('dialog').close()));
$$('dialog').forEach(d => d.addEventListener('click', e => { if (e.target === d) d.close(); }));
$$('[data-play]').forEach(b => b.addEventListener('click', () => play(b.dataset.play)));
$$('[data-step]').forEach(b => b.addEventListener('click', () => { const s = $('#motAsm .asm'); s.classList.remove('go', 'done'); s.dataset.step = b.dataset.step;
  $$('[data-step]').forEach(x => x.setAttribute('aria-pressed', x === b)); }));
$('#rmOn').addEventListener('change', e => document.body.classList.toggle('rm', e.target.checked));
const io = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { play(en.target.id); io.unobserve(en.target); } }), {threshold: .5});
['heroAsm', 'motAsm'].forEach(id => io.observe(document.getElementById(id)));
new MutationObserver(() => { for (const c of document.querySelectorAll('.stack td:not([data-l])')) { let i = 0, p = c; while (p = p.previousElementSibling) i += p.colSpan; c.dataset.l = c.closest('table').rows[0].cells[i]?.textContent || ''; } }).observe(document.body, {childList: true, subtree: true});
for (const c of document.querySelectorAll('.stack td:not([data-l])')) { let i = 0, p = c; while (p = p.previousElementSibling) i += p.colSpan; c.dataset.l = c.closest('table').rows[0].cells[i]?.textContent || ''; }
render();
}
