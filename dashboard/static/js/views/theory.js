// Theory notes (markdown files in output_files/Theory MDs): edit + generate flashcards / MCQs.
import { $, $$, esc, pill, toast, openSheet, closeSheet, selectOptions, toolbar } from '../ui.js';
import { get, put, post, del, enc } from '../api.js';
import { store, loadSubtopics, subtopicsFor, markDirty, pushAll, SYSTEMS } from '../store.js';
import { mountList, bulkDelete } from '../list.js';

const COVER = ['No flashcards', 'No MCQs', 'No flashcards or MCQs', 'Has flashcards', 'Has MCQs'];
const coverMatch = (r, v) => ({
  'No flashcards': !r.fc_count, 'No MCQs': !r.mcq_count, 'No flashcards or MCQs': !r.fc_count && !r.mcq_count,
  'Has flashcards': r.fc_count > 0, 'Has MCQs': r.mcq_count > 0,
}[v]);
const bundleChip = (r) => r.bundle_uid ? `<span class="pill info" title="Edit in Console → Bundles">bundle ${esc(r.bundle_uid)}</span>` : '';
const covChips = (r) => `${bundleChip(r)}${r.fc_count ? `<span class="pill published">▤ ${r.fc_count}</span>` : '<span class="pill draft">no cards</span>'}${r.mcq_count ? `<span class="pill published">✓ ${r.mcq_count}</span>` : '<span class="pill draft">no MCQs</span>'}`;
const val = (root, id) => { const el = $('#' + id, root); return el ? el.value : undefined; };

export function theory(el) {
  loadSubtopics();
  mountList(el, {
    kind: 'theory', title: 'Theory', sub: 'Notes in output_files/Theory MDs — edit, then generate flashcards / MCQs',
    grid: '1fr 380px', headers: ['Note', 'System · subtopic · generated'],
    main: r => `<div class="t">${esc(r.title)}</div><div class="s">${r.words} words · edited ${esc(r.updated)}</div>`,
    meta: r => `<span class="tag">${esc(r.system)}</span><span class="s">${esc(r.subtopic)}</span>${covChips(r)}`,
    search: r => [r.title, r.id, r.subtopic].join(' '),
    filters: [{ key: 'system', label: 'All systems', get: r => r.system },
      { key: 'cover', label: 'Any coverage', values: COVER, match: coverMatch }],
    bulk: [
      { label: 'Generate…', cls: 'primary', fn: async ids => { openGenerate(ids); throw new Error('Choose options in the panel'); } },
      { label: 'Delete', cls: 'bad', fn: ids => bulkDelete('theory', ids, 'theory notes') },
    ],
    open: (r, reload) => openNote(r, reload),
  });
}

async function openNote(row, reload) {
  const sh = openSheet({ title: row.title, body: '<p class="muted">Loading…</p>' });
  let n;
  try { n = await get('/theory/' + enc(row.id)); } catch (e) { sh.body.innerHTML = `<p style="color:var(--bad)">${esc(e.message)}</p>`; return; }
  await loadSubtopics();
  sh.body.innerHTML = `
    <div class="meta" style="margin-bottom:12px">${covChips(n)}<span class="small muted">subtopic deck: ${n.fc_subtopic} cards · ${n.mcq_subtopic} MCQs</span></div>
    ${n.bundle_uid ? `<div class="card" style="margin-bottom:14px"><b>This note now lives in bundle <code>${esc(n.bundle_uid)}</code>.</b><p class="small muted" style="margin:6px 0 10px">The file note is retired: edit its topic, flashcards, MCQs and pearls in Bundles. Editing, deleting and generating are switched off here.</p><button class="btn primary" id="n_open_b">Open in Bundles</button></div>`
    : `<button class="btn primary" id="n_gen" style="width:100%;margin-bottom:14px">Generate flashcards / MCQs from this note…</button>`}
    <label class="f"><span>Title</span><input type="text" id="f_title" value="${esc(n.title)}"></label>
    <div class="row2"><label class="f"><span>System</span><select id="f_system">${selectOptions(SYSTEMS, n.system)}</select></label>
    <label class="f"><span>Subtopic (changing moves the file)</span><select id="f_subtopic">${selectOptions(subtopicsFor(n.system), n.subtopic, '—')}</select></label></div>
    <div class="seg" id="n_tabs"><button type="button" data-t="edit" class="on">Edit</button><button type="button" data-t="preview">Preview</button></div>
    <div id="n_edit">${toolbar('f_md')}<textarea id="f_md" rows="22" spellcheck="false" style="font-family:var(--mono);font-size:13px">${esc(n.md)}</textarea></div>
    <div id="n_prev" class="hide card" style="line-height:1.65"></div>
    <p class="small muted">File: <code>${esc(n.id)}</code> · ${n.words} words</p>`;
  sh.foot.innerHTML = n.bundle_uid ? '' : `<button class="btn" data-act="save">Save</button><button class="btn primary" data-act="savepush">Save &amp; push</button><span class="spacer"></span><button class="btn bad" data-act="delete">Delete</button>`;
  const sysEl = $('#f_system', sh.body), subEl = $('#f_subtopic', sh.body);
  sysEl.addEventListener('change', () => { subEl.innerHTML = selectOptions(subtopicsFor(sysEl.value), '', '—'); });
  if (n.bundle_uid) $$('input, select, textarea', sh.body).forEach(x => { x.disabled = true; });
  if (n.bundle_uid) { $('#n_open_b', sh.body).onclick = () => { closeSheet(); location.hash = '#/bundles'; toast('Search for ' + n.bundle_uid + ' in Bundles.'); }; }
  else $('#n_gen', sh.body).onclick = () => openGenerate([n.id]);
  $('#n_tabs', sh.body).onclick = async (e) => {
    const t = e.target.dataset.t; if (!t) return;
    $$('#n_tabs button', sh.body).forEach(b => b.classList.toggle('on', b === e.target));
    $('#n_edit', sh.body).classList.toggle('hide', t !== 'edit');
    const pv = $('#n_prev', sh.body); pv.classList.toggle('hide', t !== 'preview');
    if (t === 'preview') {
      const md = $('#f_md', sh.body).value;
      try { const { marked } = await import('https://cdn.jsdelivr.net/npm/marked@12/lib/marked.esm.js'); pv.innerHTML = marked.parse(md); }
      catch (_) { pv.innerHTML = `<pre style="white-space:pre-wrap">${esc(md)}</pre>`; }
    }
  };
  sh.foot.onclick = async (e) => {
    const act = e.target.dataset.act; if (!act) return;
    try {
      if (act === 'delete') {
        if (!confirm('Delete this note? The file is removed from Theory MDs (any generated cards/MCQs stay).')) return;
        const r = await del('/theory/' + enc(n.id)); markDirty('theory', n.id, r.affected_paths);
        toast('Deleted.'); closeSheet(); reload(true); return;
      }
      const f = {};
      const md = val(sh.body, 'f_md'); if (md !== undefined && md !== n.md) f.md = md;
      const t = val(sh.body, 'f_title'); if (t && t !== n.title) f.title = t;
      const s = val(sh.body, 'f_system'), u = val(sh.body, 'f_subtopic');
      if (s !== n.system || (u && u !== n.subtopic)) { f.system = s; f.subtopic = u || n.subtopic; }
      if (Object.keys(f).length) {
        const r = await put('/theory/' + enc(n.id), f);
        if (r.updated) { markDirty('theory', r.id, r.affected_paths); toast('Saved.'); } else toast('No changes.');
      } else toast('No changes.');
      if (act === 'savepush') await pushAll();
      closeSheet(); reload(true);
    } catch (err) { toast(err.message, true); }
  };
}

/** Generation panel for selected note ids — runs flashcard_engine.py / mcq_generator.py as a background job. */
function openGenerate(ids) {
  const sh = openSheet({
    title: `Generate from ${ids.length} note${ids.length > 1 ? 's' : ''}`,
    body: `<p class="muted small">Runs the same generators as the command line, one note at a time. This can take a few minutes per note — keep this tab open.</p>
      <label class="feat on" style="margin:0 8px 8px 0"><input type="checkbox" id="g_fc" checked hidden>Flashcards</label>
      <label class="feat on" style="margin:0 8px 8px 0"><input type="checkbox" id="g_mcq" checked hidden>MCQs</label>
      <div class="row2" style="margin-top:8px"><label class="f"><span>MCQs per note</span><input type="number" id="g_per" value="8" min="1" max="20"></label>
      <label class="f"><span>Model</span><select id="g_llm"><option value="">OpenRouter (default)</option><option value="gemini">Gemini</option></select></label></div>
      <label class="f"><span><input type="checkbox" id="g_re"> Regenerate even if already generated</span></label>
      <div id="g_prog" class="hide"></div>`,
    footer: '<button class="btn primary" id="g_go">Start</button>',
  });
  sh.body.addEventListener('click', e => { const l = e.target.closest('label.feat'); if (l) setTimeout(() => l.classList.toggle('on', l.querySelector('input').checked)); });
  $('#g_go', sh.foot).onclick = async (e) => {
    const what = [$('#g_fc', sh.body).checked && 'flashcards', $('#g_mcq', sh.body).checked && 'mcqs'].filter(Boolean);
    if (!what.length) { toast('Pick flashcards and/or MCQs.', true); return; }
    e.target.disabled = true;
    try {
      const job = await post('/theory/generate', { ids, what, per_source: +$('#g_per', sh.body).value, regenerate: $('#g_re', sh.body).checked, gemini: $('#g_llm', sh.body).value === 'gemini' });
      const box = $('#g_prog', sh.body); box.classList.remove('hide');
      const paint = (j) => {
        box.innerHTML = `<div class="progress"><i style="width:${(j.done / j.total) * 100}%"></i></div><div class="small muted">${j.done} / ${j.total} tasks · ${esc(j.status)}</div>` +
          j.tasks.map(t => `<div class="li" style="grid-template-columns:1fr auto;cursor:default;padding:8px 0"><span class="s">${esc(t.what)} — ${esc(t.id.split('/').pop())}</span>${pill(t.status)}</div>`).join('') +
          (j.status !== 'running' ? `<pre class="log">${esc(j.tasks.map(t => `[${t.what}] ${t.log.split('\n').slice(-6).join('\n')}`).join('\n---\n'))}</pre>` : '');
      };
      paint(job);
      const timer = setInterval(async () => {
        try {
          const j = await get('/theory/generate/' + job.job_id); paint(j);
          if (j.status !== 'running') {
            clearInterval(timer); e.target.disabled = false; toast('Generation ' + j.status, j.status !== 'done');
            ['theory', 'flashcards', 'mcqs'].forEach(k => { store.loaded[k] = false; });
          }
        } catch (_) { clearInterval(timer); e.target.disabled = false; }
      }, 3000);
    } catch (err) { toast(err.message, true); e.target.disabled = false; }
  };
}
