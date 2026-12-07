// MCQ triage: questions are auto-published; learners can report them.
// Reported questions come first. Actions: keep (dismiss reports), reject (hide), edit, restore.
import { $, $$, esc, pill, toast, openSheet, closeSheet, selectOptions } from '../ui.js';
import { get, put, post, enc } from '../api.js';
import { load, markDirty } from '../store.js';

const DIFFS = ['easy', 'medium', 'hard'];

export function mcqs(el) {
  const st = { rows: [], queue: [], i: 0, filter: 'reported', system: '', q: '', mode: 'review', cur: null };

  el.innerHTML = `
    <div class="head"><div><h1>MCQ Review</h1><p id="msub">Learner-reported questions come first</p></div></div>
    <div class="seg" id="mmode"><button data-m="review" class="on">Triage queue</button><button data-m="browse">Browse all</button></div>
    <div class="toolbar">
      <select id="mfilter"><option value="reported">Reported</option><option value="published">Published</option><option value="rejected">Rejected</option><option value="">All</option></select>
      <button class="btn filters-toggle" id="mft">Filters</button>
      <div class="filters" id="mfilters"><select id="msystem"><option value="">All systems</option></select>
        <input type="search" id="mq" placeholder="Search stem / subtopic / source…" class="grow"></div>
    </div>
    <div id="mbody"></div>`;

  async function refresh(force) {
    try {
      st.rows = await load('mcqs', !!force);
      const systems = [...new Set(st.rows.map(r => r.system).filter(Boolean))].sort();
      $('#msystem', el).innerHTML = '<option value="">All systems</option>' + systems.map(s => `<option ${s === st.system ? 'selected' : ''}>${esc(s)}</option>`).join('');
      const nRep = st.rows.filter(r => r.reports > 0).length;
      if (!nRep && st.filter === 'reported' && !st.userPicked) { st.filter = ''; $('#mfilter', el).value = ''; }
      apply(true);
    } catch (e) { $('#mbody', el).innerHTML = `<div class="empty">Load failed: ${esc(e.message)}</div>`; }
  }

  function apply(reset) {
    const q = st.q.toLowerCase();
    st.queue = st.rows.filter(r =>
      (st.filter === 'reported' ? r.reports > 0 : !st.filter || r.status === st.filter) &&
      (!st.system || r.system === st.system) &&
      (!q || (r.stem + ' ' + r.subtopic + ' ' + r.source).toLowerCase().includes(q)));
    if (reset) st.i = 0;
    if (st.i >= st.queue.length) st.i = Math.max(0, st.queue.length - 1);
    st.mode === 'review' ? drawReview() : drawBrowse();
    const nRep = st.rows.filter(r => r.reports > 0).length;
    $('#msub', el).textContent = `${nRep} reported · ${st.rows.filter(r => r.status === 'rejected').length} rejected · ${st.rows.length} total`;
    badge(st.rows);
  }

  const reasons = (r) => (r.report_reasons || []).map(x => `<span class="pill rejected">${esc(x)}</span>`).join('');

  /* ---------- triage card ---------- */
  async function drawReview() {
    const body = $('#mbody', el);
    if (!st.queue.length) { body.innerHTML = `<div class="empty">🎉 Nothing here.<br><span class="small">Change the filter to browse other questions.</span></div>`; return; }
    const row = st.queue[st.i];
    body.innerHTML = `<div class="review"><div class="small muted">${st.i + 1} of ${st.queue.length}</div>
      <div class="progress"><i style="width:${((st.i + 1) / st.queue.length) * 100}%"></i></div>
      <div class="qcard"><p class="muted">Loading…</p></div></div>`;
    let q;
    try { q = await get('/mcqs/' + enc(row.id)); } catch (e) { toast(e.message, true); return; }
    if (st.queue[st.i] !== row) return; // user moved on while loading
    st.cur = q;
    const reps = q.reports || [];
    $('.qcard', el).innerHTML = `<div class="meta"><span class="tag">${esc(q.system)}</span><span class="small muted">${esc(q.subtopic)}</span>${pill(q.status || 'published')}${pill(q.difficulty || 'medium', 'info')}</div>
      <div class="stem">${esc(q.stem)}</div>
      ${(q.options || []).map(o => `<div class="opt ${o.key === q.answer ? 'correct' : ''}"><span class="k">${esc(o.key)}</span><span>${esc(o.text)}</span></div>`).join('')}
      <div class="expl"><b>Explanation.</b> ${esc(q.explanation)}</div>
      ${q.pearl ? `<div class="expl"><b>Pearl.</b> ${esc(q.pearl)}</div>` : ''}
      ${reps.length ? `<div class="expl" style="background:var(--bad-soft)"><b>${reps.length} open report(s)</b><ul style="margin:6px 0 0;padding-left:18px">${reps.map(r => `<li><b>${esc(r.reason)}</b>${r.note ? ': ' + esc(r.note) : ''} <span class="small muted">${esc(r.at || '')}</span></li>`).join('')}</ul></div>` : ''}
      <div class="small muted" style="margin-top:10px">${q.source ? 'Source: ' + esc((q.source.title || q.source.ref || '')) : ''}</div>`;
    const rejected = q.status === 'rejected';
    $('.review', el).insertAdjacentHTML('beforeend', `
      <div class="review-actions">
        ${rejected ? `<button class="btn ok" data-a="restore">Restore</button>` : `<button class="btn bad" data-a="reject">✕ Reject</button>`}
        <button class="btn" data-a="edit">✎ Edit</button>
        <button class="btn ok" data-a="keep">${reps.length ? '✓ Dismiss reports' : '✓ Looks good'}</button></div>
      <div class="toolbar" style="margin-top:12px;justify-content:space-between">
        <button class="btn sm" data-a="prev" ${st.i === 0 ? 'disabled' : ''}>‹ Prev</button>
        <button class="btn sm" data-a="next" ${st.i >= st.queue.length - 1 ? 'disabled' : ''}>Skip ›</button></div>`);
  }

  /* ---------- actions ---------- */
  async function setStatus(status) {
    const q = st.cur; if (!q) return;
    try {
      const r = await put('/mcqs/' + enc(q.id), { status });
      markDirty('mcqs', q.id, r.affected_paths);
      if ((q.reports || []).length && status === 'rejected') await post(`/mcqs/${enc(q.id)}/resolve-reports`, { note: 'rejected' });
      toast(status === 'rejected' ? 'Rejected (hidden from learners after push).' : 'Restored.');
      await refresh(true);
    } catch (e) { toast(e.message, true); }
  }

  async function keep() {
    const q = st.cur; if (!q) return;
    try {
      if ((q.reports || []).length) await post(`/mcqs/${enc(q.id)}/resolve-reports`, { note: 'dismissed' });
      toast('Done.');
      await refresh(true);
    } catch (e) { toast(e.message, true); }
  }

  function openEdit(q) {
    const sh = openSheet({
      title: 'Edit question',
      body: `<label class="f"><span>Stem</span><textarea id="e_stem" rows="5">${esc(q.stem)}</textarea></label>
        <div class="section-title" style="margin-top:0">Options (read-only) — choose the correct one</div>
        ${(q.options || []).map(o => `<label style="display:flex;gap:10px;align-items:center;margin-bottom:8px"><input type="radio" name="e_ans" value="${esc(o.key)}" ${q.answer === o.key ? 'checked' : ''} style="width:22px;height:22px;flex:none"><b>${esc(o.key)}</b><span>${esc(o.text)}</span></label>`).join('')}
        <label class="f"><span>Explanation</span><textarea id="e_expl" rows="5">${esc(q.explanation)}</textarea></label>
        <label class="f"><span>Pearl</span><textarea id="e_pearl" rows="2">${esc(q.pearl || '')}</textarea></label>
        <label class="f"><span>Difficulty</span><select id="e_diff">${selectOptions(DIFFS, q.difficulty)}</select></label>`,
      footer: `<button class="btn primary" id="e_save">Save</button>`,
    });
    $('#e_save', sh.foot).onclick = async () => {
      const sel = $('input[name=e_ans]:checked', sh.body);
      try {
        const r = await put('/mcqs/' + enc(q.id), { stem: $('#e_stem', sh.body).value, explanation: $('#e_expl', sh.body).value, pearl: $('#e_pearl', sh.body).value, difficulty: $('#e_diff', sh.body).value, ...(sel ? { answer: sel.value } : {}) });
        if (r.updated) markDirty('mcqs', q.id, r.affected_paths);
        toast(r.updated ? 'Saved.' : 'No changes.');
        closeSheet(); await refresh(true);
      } catch (err) { toast(err.message, true); }
    };
  }

  /* ---------- browse ---------- */
  function drawBrowse() {
    const body = $('#mbody', el);
    if (!st.queue.length) { body.innerHTML = '<div class="empty">No questions match.</div>'; return; }
    body.innerHTML = `<div class="list">${st.queue.slice(0, 200).map(q => `<div class="li" data-id="${esc(q.id)}" style="grid-template-columns:1fr 220px">
        <div class="c-main"><div class="t" style="font-weight:600">${esc(q.stem.length > 160 ? q.stem.slice(0, 160) + '…' : q.stem)}</div><div class="s">${esc(q.subtopic)}</div></div>
        <div class="c-meta meta"><span class="tag">${esc(q.system)}</span>${pill(q.status || 'published')}${q.reports ? `<span class="pill rejected">⚑ ${q.reports}</span>` : ''}</div></div>`).join('')}</div>
      ${st.queue.length > 200 ? `<div class="pager">Showing 200 of ${st.queue.length} — narrow the filters.</div>` : ''}`;
  }

  /* ---------- events ---------- */
  el.addEventListener('click', async e => {
    const t = e.target;
    if (t.id === 'mft') return $('#mfilters', el).classList.toggle('open');
    if (t.dataset.m) { st.mode = t.dataset.m; $$('#mmode button', el).forEach(b => b.classList.toggle('on', b === t)); apply(false); return; }
    const a = t.closest('[data-a]')?.dataset.a;
    if (a === 'reject') setStatus('rejected');
    else if (a === 'restore') setStatus('published');
    else if (a === 'keep') keep();
    else if (a === 'edit') st.cur && openEdit(st.cur);
    else if (a === 'prev') { st.i = Math.max(0, st.i - 1); drawReview(); }
    else if (a === 'next') { st.i = Math.min(st.queue.length - 1, st.i + 1); drawReview(); }
    const li = t.closest('.li[data-id]');
    if (li && st.mode === 'browse') {
      try { openEdit(await get('/mcqs/' + enc(li.dataset.id))); } catch (err) { toast(err.message, true); }
    }
  });
  el.addEventListener('change', e => {
    if (e.target.id === 'mfilter') { st.filter = e.target.value; st.userPicked = true; }
    else if (e.target.id === 'msystem') st.system = e.target.value;
    else return;
    apply(true);
  });
  el.addEventListener('input', e => { if (e.target.id === 'mq') { st.q = e.target.value; apply(true); } });

  const keyHandler = (e) => {
    if (!el.isConnected) { document.removeEventListener('keydown', keyHandler); return; }
    if (st.mode !== 'review' || /input|textarea|select/i.test(e.target.tagName) || $('#sheet.show')) return;
    const k = e.key.toLowerCase();
    if (k === 'r') setStatus('rejected'); else if (k === 'k') keep();
    else if (k === 'e') st.cur && openEdit(st.cur);
    else if (k === 'arrowright') { st.i = Math.min(st.queue.length - 1, st.i + 1); drawReview(); }
    else if (k === 'arrowleft') { st.i = Math.max(0, st.i - 1); drawReview(); }
  };
  document.addEventListener('keydown', keyHandler);

  $('#mbody', el).innerHTML = '<div class="empty">Loading…</div>';
  refresh(false);
}

export function badge(rows) {
  const n = (rows || []).filter(r => r.reports > 0).length;
  const b = document.querySelector('[data-nav="mcqs"] .count');
  if (b) { b.textContent = n; b.classList.toggle('alert', n > 0); }
}
