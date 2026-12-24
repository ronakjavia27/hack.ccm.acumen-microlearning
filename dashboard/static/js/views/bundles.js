// Note bundles (note_bundles/<uid>/ = Theory, practical_bundles/<uid>/ = Practical, guideline_bundles/<uid>/ = Guidelines): edit topic.md + items.json, check, preview, re-project, export.
// Saving goes through the same validation + projection as the drop-folder ingester; owned flashcards / MCQs / pearls
// are never edited directly in their own views.
import { $, $$, esc, pill, toast, openSheet, closeSheet } from '../ui.js';
import { get, put, post, enc } from '../api.js';
import { markDirty, pushAll } from '../store.js';
import { mountList } from '../list.js';

const val = (root, id) => { const el = $('#' + id, root); return el ? el.value : ''; };
const countChips = r => `<span class="pill published">▤ ${r.cards}</span><span class="pill published">✓ ${r.mcqs}</span><span class="pill info">◆ ${r.pearls}</span>`;

export function bundles(el) {
  mountList(el, {
    kind: 'bundles', title: 'Bundles', sub: 'Notes stored as bundles — one topic + its flashcards, MCQs and pearls (Theory in note_bundles/, Practical in practical_bundles/, Guidelines in guideline_bundles/)',
    grid: '1fr 380px', headers: ['Note', 'System · rev · items'],
    main: r => `<div class="t">${esc(r.title)}</div><div class="s">${esc(r.slug)} · <code>${esc(r.uid)}</code>${r.seed ? ' · migrated' : ''}</div>`,
    meta: r => `${r.kind && r.kind !== 'theory' ? `<span class="pill info">${esc(r.kind)}</span>` : ''}<span class="tag">${esc(r.system)}</span><span class="s">${esc(r.subtopic)}</span><span class="pill">rev ${r.rev}</span>${countChips(r)}`,
    search: r => [r.title, r.slug, r.uid, r.subtopic, r.legacy_id].join(' '),
    filters: [{ key: 'kind', label: 'All kinds', get: r => r.kind }, { key: 'system', label: 'All systems / tiles', get: r => r.system }],
    open: (r, reload) => openBundle(r, reload),
  });
}

function reportHtml(rep) {
  if (!rep) return '<p class="muted small">Not checked yet.</p>';
  const list = (items, cls) => items.length ? `<div class="small" style="margin:8px 0 4px"><b>${cls === 'bad' ? 'Errors' : 'Warnings'} (${items.length})</b></div>` +
    items.slice(0, 60).map(i => `<div class="small" style="padding:3px 0;color:var(--${cls === 'bad' ? 'bad' : 'warn'})"><code>${esc(i.code)}</code> ${esc(i.msg || i.message || '')}${i.file ? ` <span class="muted">(${esc(i.file)}${i.line ? ' line ' + i.line : ''})</span>` : ''}</div>`).join('') : '';
  return `<p>${rep.ok ? '<span class="pill published">valid</span>' : '<span class="pill rejected">not valid</span>'}</p>${list(rep.errors || [], 'bad')}${list(rep.warnings || [], 'warn')}`;
}

function planHtml(p) {
  if (!p) return '';
  const rows = Object.entries(p.counts || {}).map(([k, ops]) => `<div class="small"><b>${esc(k)}</b>: ${Object.entries(ops).map(([o, n]) => `${n} ${esc(o)}`).join(', ')}</div>`).join('');
  const conf = (p.conflicts || []).map(c => `<div class="small" style="color:var(--warn)">held: ${esc(typeof c === 'string' ? c : JSON.stringify(c))}</div>`).join('');
  return (p.refused ? `<p style="color:var(--bad)">${esc(p.refused)}</p>` : '') +
    (rows || (p.refused ? '' : '<p class="muted small">The stores already match this bundle.</p>')) + conf;
}

function download(name, text) {
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([text], { type: 'text/plain;charset=utf-8' }));
  a.download = name; document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 2000);
}

async function openBundle(row, reload) {
  document.getElementById('sheet').classList.add('wide');
  const sh = openSheet({ title: row.title, body: '<p class="muted">Loading…</p>', onclose: () => document.getElementById('sheet').classList.remove('wide') });
  let n;
  try { n = await get('/bundles/' + enc(row.uid)); } catch (e) { sh.body.innerHTML = `<p style="color:var(--bad)">${esc(e.message)}</p>`; return; }
  let rev = n.meta.rev, topic0 = n.topic, items0 = n.items, lastReport = null;
  const m = n.meta;
  sh.body.innerHTML = `
    <div class="meta" style="margin-bottom:10px"><span class="tag">${esc(m.system)}</span><span class="s">${esc(m.subtopic)}</span>
      <span class="pill" id="b_rev">rev ${rev}</span>${countChips({ cards: (m.counts || {}).cards || 0, mcqs: (m.counts || {}).mcqs || 0, pearls: (m.counts || {}).pearls || 0 })}
      ${m.seed ? '<span class="pill draft" title="Migrated from an old note: item-quality findings are warnings">migrated</span>' : ''}</div>
    <p class="small muted">uid <code>${esc(m.uid)}</code> · slug <code>${esc(m.slug)}</code>${m.legacy && m.legacy.rel ? ` · replaces <code>${esc(m.legacy.rel)}</code>` : ''}. Saving validates, writes the bundle and re-projects its items into the flashcard / MCQ / pearl stores.</p>
    <div class="seg" id="b_tabs" style="overflow-x:auto"><button type="button" data-t="topic" class="on">Topic</button><button type="button" data-t="items">Items</button><button type="button" data-t="check">Check</button><button type="button" data-t="preview">Preview</button><button type="button" data-t="store">Stores</button><button type="button" data-t="hist">History</button></div>
    <div data-p="topic"><textarea id="b_topic" rows="26" spellcheck="false" style="width:100%;font-family:var(--mono);font-size:12.5px">${esc(n.topic)}</textarea>
      <p class="small muted">Line 1 (the bundle header) is managed for you. Dialect: docs/NOTE_BUNDLE_SPEC.md.</p></div>
    <div data-p="items" class="hide"><textarea id="b_items" rows="26" spellcheck="false" style="width:100%;font-family:var(--mono);font-size:12.5px">${esc(n.items)}</textarea>
      <p class="small muted">cards, mcqs, pearls with evidence from the topic. Keep each item's <code>id</code> and <code>key</code>: they tie it to user progress and reports.</p></div>
    <div data-p="check" class="hide"><button class="btn" id="b_check">Validate now</button><div id="b_rep" style="margin-top:10px">${reportHtml(null)}</div></div>
    <div data-p="preview" class="hide"><button class="btn" id="b_prev">Render preview</button><div id="b_pv" style="margin-top:10px"></div></div>
    <div data-p="store" class="hide"><div id="b_plan">${planHtml(n.projection)}</div>
      <div class="toolbar" style="margin-top:10px"><button class="btn" id="b_dry">Dry run</button><button class="btn" id="b_proj">Re-project into stores</button></div>
      <p class="small muted">Until the portal flag is on and the bundle is projected, "update" lines are the pending stamps and note-ref rewrites, not content changes.</p></div>
    <div data-p="hist" class="hide">${(n.history || []).map(h => `<div class="li" style="grid-template-columns:150px 1fr;cursor:default;padding:8px 0"><span class="s">${esc((h.ts || '').replace('T', ' ').slice(0, 16))}</span><span class="s">rev ${h.rev} · ${esc(h.action)}${h.note ? ' · ' + esc(h.note) : ''}</span></div>`).join('') || '<p class="muted">No history.</p>'}</div>`;
  sh.foot.innerHTML = `<button class="btn" data-act="save">Save</button><button class="btn primary" data-act="savepush">Save &amp; push</button><span class="spacer"></span><button class="btn" data-act="export">Export files</button>`;

  const draft = () => { const f = {}; const t = val(sh.body, 'b_topic'), i = val(sh.body, 'b_items'); if (t !== topic0) f.topic = t; if (i !== items0) f.items = i; return f; };
  const itemsOk = () => { try { JSON.parse(val(sh.body, 'b_items')); return true; } catch (e) { toast('items.json is not valid JSON: ' + e.message, true); return false; } };
  const show = (t) => {
    $$('#b_tabs button', sh.body).forEach(b => b.classList.toggle('on', b.dataset.t === t));
    $$('[data-p]', sh.body).forEach(p => p.classList.toggle('hide', p.dataset.p !== t));
  };
  $('#b_tabs', sh.body).onclick = e => { const t = e.target.dataset.t; if (t) show(t); };

  async function check() {
    const f = draft();
    if (f.items !== undefined && !itemsOk()) return null;
    const r = await post('/bundles/' + enc(n.uid) + '/preview', f, 120000);
    lastReport = r.report; $('#b_rep', sh.body).innerHTML = reportHtml(r.report); return r;
  }
  $('#b_check', sh.body).onclick = async () => { try { await check(); } catch (e) { toast(e.message, true); } };
  $('#b_prev', sh.body).onclick = async () => {
    try {
      const r = await check(); if (!r) return;
      $('#b_pv', sh.body).innerHTML = r.html
        ? `<iframe id="b_frame" style="width:100%;height:70vh;border:1px solid var(--line);border-radius:var(--r-sm);background:#fff"></iframe>`
        : `<p style="color:var(--bad)">${esc(r.render_error || 'The draft does not render yet. See Check.')}</p>`;
      if (r.html) $('#b_frame', sh.body).srcdoc = r.html;
    } catch (e) { toast(e.message, true); }
  };
  const runProject = async (dry) => {
    try {
      if (!dry && !confirm('Write this bundle\'s items into the flashcard, MCQ and pearl stores now?')) return;
      const r = await post('/bundles/' + enc(n.uid) + '/project', { dry_run: dry }, 120000);
      $('#b_plan', sh.body).innerHTML = planHtml(r.plan);
      if (!dry) { if (r.affected_paths.length) markDirty('bundles', n.uid, r.affected_paths); toast(r.written.length ? `Projected: ${r.written.length} store file(s) written.` : 'Stores already match.'); }
    } catch (e) { toast(e.message, true); }
  };
  $('#b_dry', sh.body).onclick = () => runProject(true);
  $('#b_proj', sh.body).onclick = () => runProject(false);

  sh.foot.onclick = async (e) => {
    const act = e.target.dataset.act; if (!act) return;
    try {
      if (act === 'export') {
        const r = await get('/bundles/' + enc(n.uid) + '/export');
        r.files.forEach(f => download(f.name, f.text));
        toast('Exported the pair at rev ' + r.rev + ': edit, then drop both files in the drop folder.'); return;
      }
      const f = draft();
      if (!Object.keys(f).length) { toast('No changes.'); return; }
      if (f.items !== undefined && !itemsOk()) return;
      let r;
      try { r = await put('/bundles/' + enc(n.uid), { ...f, rev }); }
      catch (err) {
        if (/E-CHURN/.test(err.message) && confirm('This removes a large share of the existing items. Save anyway?')) r = await put('/bundles/' + enc(n.uid), { ...f, rev, allow_churn: true });
        else { lastReport = null; $('#b_rep', sh.body).innerHTML = `<pre class="log">${esc(err.message)}</pre>`; show('check'); throw err; }
      }
      rev = r.rev; $('#b_rev', sh.body).textContent = 'rev ' + rev;
      // the server rewrites the header lines and assigns item ids: show what was actually stored
      const fresh = await get('/bundles/' + enc(n.uid));
      topic0 = fresh.topic; items0 = fresh.items;
      $('#b_topic', sh.body).value = fresh.topic; $('#b_items', sh.body).value = fresh.items;
      if (r.updated) markDirty('bundles', n.uid, r.affected_paths);
      $('#b_plan', sh.body).innerHTML = planHtml(r.plan);
      if (r.warnings && r.warnings.length) { $('#b_rep', sh.body).innerHTML = reportHtml({ ok: true, errors: [], warnings: r.warnings }); }
      toast(r.updated ? `Saved as rev ${r.rev} (${r.action}).` : 'No changes.');
      if (act === 'savepush') await pushAll();
      reload(true);
    } catch (err) { toast(err.message, true); }
  };
}
