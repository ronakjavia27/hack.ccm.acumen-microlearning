/* g1 = guideline pages. Runs after script1-3 on the page render.py writes for `kind: "guideline"` and builds the reader:
   page head, key numbers, collapsible sections, contents, search and filters, Recommendations | Why swipe, card deck.
   Everything is read from the page itself; recommendation wording is never changed (only the verb is set bold). */
(function(){
'use strict';
var D=document,$=function(s,r){return (r||D).querySelector(s)},A=function(s,r){return [].slice.call((r||D).querySelectorAll(s))};
function el(t,c,h){var e=D.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e}
var main=$('main'),nums=$('#bottom .figs'),CFG={ex:main.dataset.ex||'',figs:nums?A('a',nums).map(function(a){return [$('b',a).innerHTML,$('span',a).innerHTML,$('em',a).textContent]}):[]},hero=$('header.hero'),secs=A('main>section');if(nums)nums.remove();
var NAMES={strong:'Strong',conditional:'Conditional',bp:'Best practice',ungraded:'Ungraded'};

/* ---- recommendation cards ---- */
var recs=A('.trial').map(function(t){
  var tags=A('.tag',t),lab=tags[0].textContent.trim(),against=/against/i.test(lab),cert=tags[1]?tags[1].textContent.trim():'';
  var kind=/^strong/i.test(lab)?'strong':/^(cond|weak|mod)/i.test(lab)?'conditional':/^best/i.test(lab)?'bp':'ungraded';
  var st=$('.t',t),meta=$('.meta',t),hd=el('div','hd');
  hd.appendChild(el('span','no',meta?meta.textContent:''));
  tags[0].textContent=lab.replace(/,\s*against/i,'');tags[0].className='tag '+{strong:'benefit',conditional:'mixed',bp:'bp',ungraded:'neutral'}[kind];hd.appendChild(tags[0]);
  if(against)hd.appendChild(el('span','tag against','Against'));
  if(cert){var base=cert.replace(/ certainty$/i,''),n={'very low':1,low:2,moderate:3,high:4}[base.toLowerCase()];
    if(/^insufficient/i.test(base))cert=base;
    var c=el('span','cert');if(n){var m=el('span','m');m.setAttribute('aria-hidden','true');for(var i=0;i<4;i++)m.appendChild(el('i',i<n?'f':''));c.appendChild(m)}
    c.appendChild(D.createTextNode(cert));hd.appendChild(c);tags[1].remove()}
  if(meta){t.id=meta.textContent.trim().toLowerCase().replace(/[^a-z0-9]+/g,'-');meta.remove()}
  t.insertBefore(hd,t.firstChild);
  /* the wording is untouched; only the verb is set bold */
  var w=D.createTreeWalker(st,NodeFilter.SHOW_TEXT),nd;
  while((nd=w.nextNode())){var k=/\bwe (?:strongly )?(?:recommend|suggest)(?: against)?\b/i.exec(nd.nodeValue);if(k){var r=D.createRange();r.setStart(nd,k.index);r.setEnd(nd,k.index+k[0].length);var v=el('span','v'+(/against/.test(k[0])?' no':''));r.surroundContents(v);break}}
  return {el:t,kind:kind,against:against,sec:t.closest('section'),lab:tags[0].textContent}
});
/* a guideline that says "Weak" keeps its own word */
var cl=recs.filter(function(r){return r.kind==='conditional'});if(cl.length&&cl.every(function(r){return /^weak/i.test(r.lab)}))NAMES.conditional='Weak';
var counts={strong:0,conditional:0,bp:0,ungraded:0,against:0};recs.forEach(function(r){counts[r.kind]++;if(r.against)counts.against++});
var kinds=['strong','conditional','bp','ungraded'].filter(function(k){return counts[k]});

/* ---- hero ---- */
var top=el('div','top'),tin=el('div','in');top.appendChild(tin);hero.parentNode.insertBefore(top,hero);
tin.appendChild($('.hc-theme-toggle'));tin.appendChild($('h1',hero));var sb=$('p',hero);sb.className='sub';tin.appendChild(sb);hero.remove();
var call=$('#bottom .call');if(call){var lb=$('b',call);if(lb)lb.remove();var bl=el('p','bl');while(call.firstChild)bl.appendChild(call.firstChild);tin.appendChild(bl);call.remove();var bw=D.createTreeWalker(bl,NodeFilter.SHOW_TEXT),bn;while((bn=bw.nextNode()))bn.nodeValue=bn.nodeValue.replace(/(\d|mm) (?=mL|mm|mg|hour|Hg)/g,'$1\u00a0')}
var mix=el('div','mix');
if(kinds.length>1){
  mix.innerHTML='<div class="seg" aria-hidden="true">'+kinds.map(function(k){return '<i class="'+k+'" style="flex:'+counts[k]+'"></i>'}).join('')+'</div><div class="keys">'+kinds.map(function(k){return '<button type="button" data-f="'+k+'"><span class="dot '+k+'"></span>'+counts[k]+' '+NAMES[k].toLowerCase()+'</button>'}).join('')+'</div>';
}else mix.innerHTML='<div class="keys"><span class="one"><span class="dot '+kinds[0]+'"></span>'+counts[kinds[0]]+' '+(kinds[0]==='bp'?'best practice statements':NAMES[kinds[0]].toLowerCase())+'</span></div>';
tin.appendChild(mix);

/* ---- first section: key figures, key points, about ---- */
var bot=$('#bottom'),dist=$('.dist',bot);if(dist){dist.previousElementSibling.remove();dist.remove()}
var kv=$('.kv',bot),ab=el('details','about','<summary>About this guideline</summary>'),dl=el('dl');
if(kv){A('span',kv).forEach(function(s){var b=$('b',s),k=b.textContent.replace(/:\s*$/,'');b.remove();var dt=el('dt');dt.textContent=k==='About'?'Scope':k;var dd=el('dd');dd.textContent=s.textContent.trim();dl.appendChild(dt);dl.appendChild(dd)});ab.appendChild(dl);kv.remove()}
var figs=el('div','figs');CFG.figs.forEach(function(f){var b=el('button','','<b></b><span></span><em></em>');b.type='button';$('b',b).innerHTML=f[0];$('span',b).innerHTML=f[1];$('em',b).textContent=f[2];b.addEventListener('click',function(){goRec(f[2].toLowerCase().replace(/[^a-z0-9]+/g,'-'))});figs.appendChild(b)});
if(CFG.figs.length){var h3=$('h3',bot),fh=el('h3','','Numbers to know');fh.style.marginTop='4px';bot.insertBefore(fh,h3);bot.insertBefore(figs,h3)}
var kp=$('ul',bot);if(kp){kp.className='kp';var li=A('li',kp);if(li.length>7){li.slice(6).forEach(function(x){x.hidden=true});var mb=el('button','more','Show '+(li.length-6)+' more key points');mb.type='button';mb.setAttribute('aria-expanded','false');
  mb.addEventListener('click',function(){var o=mb.getAttribute('aria-expanded')==='true';li.slice(6).forEach(function(x){x.hidden=o});mb.setAttribute('aria-expanded',String(!o));mb.textContent=o?'Show '+(li.length-6)+' more key points':'Show fewer'});kp.after(mb)}}
bot.appendChild(ab);

/* ---- sections: collapsible, with counts ---- */
function set(s,open){if(s===bot)open=true;s.classList.toggle('shut',!open);var h=$('h2',s);h.setAttribute('aria-expanded',String(open))}
var S=secs.map(function(s){
  var h=$('h2',s),num=$('.num',h);if(num)num.remove();var t=el('span','ttl');t.textContent=h.textContent.trim();h.textContent='';h.appendChild(t);
  var rs=recs.filter(function(r){return r.sec===s}),ct=null;
  if(rs.length){ct=el('span','ct','<span class="cn">'+rs.length+(rs.length===1?' rec':' recs')+'</span>');
    if(kinds.length>1)ct.appendChild(el('span','mini',kinds.map(function(k){var n=rs.filter(function(r){return r.kind===k}).length;return n?'<i class="dot '+k+'" style="flex:'+n+';width:auto;height:5px;border-radius:2px"></i>':''}).join('')));h.appendChild(ct)}
  h.setAttribute('role','button');h.tabIndex=0;set(s,s===bot);
  function tog(){set(s,s.classList.contains('shut'))}
  h.addEventListener('click',tog);h.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();tog()}});
  var short=s===bot?'Bottom line':t.textContent;
  return {el:s,h:h,title:short,n:rs.length,ct:ct}});
S.forEach(function(x,i){var n=S[i+1];if(!n)return;var b=el('button','next','<span></span><span aria-hidden="true">\u2192</span>');b.type='button';b.firstChild.textContent='Next: '+n.title;b.addEventListener('click',function(){goSec(n.el)});x.el.appendChild(b)});

/* ---- navigation ---- */
var ic={menu:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h10"/></svg>',find:'<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg>',x:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>'};
var side=el('div','side'),wrap=el('div','glwrap');
side.innerHTML='<div class="navrow"><button type="button" class="here" aria-haspopup="dialog" aria-label="Contents">'+ic.menu+'<span></span></button><button type="button" class="find" aria-expanded="false" aria-controls="gl-tools">'+ic.find+'Find</button></div>'+
 '<div class="tools" id="gl-tools" hidden><input type="search" id="gl-q" autocomplete="off" enterkeyhint="search" placeholder="Search '+(CFG.ex?'e.g. '+CFG.ex:'')+'" aria-label="Search this guideline"><div class="chipsrow" role="group" aria-label="Filter recommendations"></div></div>';
main.parentNode.insertBefore(wrap,main);wrap.appendChild(side);wrap.appendChild(main);
var tools=$('.tools',side),q=$('#gl-q'),row=$('.chipsrow',side),here=$('.here span',side),findB=$('.find',side);
var fk=kinds.length>1?['all'].concat(kinds):['all'];if(counts.against)fk.push('against');
if(fk.length>1)row.innerHTML=fk.map(function(k){return '<button type="button" data-f="'+k+'" aria-pressed="'+(k==='all')+'">'+(k==='all'?'All':'<span class="dot '+k+'"></span>'+(NAMES[k]||'Against'))+' <b>'+(k==='all'?recs.length:counts[k])+'</b></button>'}).join('');else row.remove();
function list(){var o=el('nav','toclist'),g='';o.setAttribute('aria-label','Contents');
  S.forEach(function(x){var id=x.el.id,gr=x.el===bot?'Start here':x.n?'Recommendations':/^(protocol|drugs)$/.test(id)?'At the bedside':'Study and source';
    if(gr!==g){g=gr;var p=el('div','g');p.textContent=gr;o.appendChild(p)}
    var a=el('a','','<span></span>');a.href='#'+id;a.dataset.s=id;a.firstChild.textContent=x.title;if(x.n){var e=el('em');e.textContent=x.n;a.appendChild(e)}o.appendChild(a)});return o}
function both(){var b=el('div','both','<button type="button" data-all="1">Expand all</button><button type="button" data-all="0">Collapse all</button>');b.addEventListener('click',function(e){var t=e.target.closest('button');if(!t)return;S.forEach(function(x){set(x.el,t.dataset.all==='1')});if(sheet.open)sheet.close();spy()});return b}
var sheet=el('dialog','sheet'),box=el('div','box','<div class="hd">Contents<button type="button" aria-label="Close contents">'+ic.x+'</button></div>');
box.appendChild(list());box.appendChild(both());sheet.appendChild(box);D.body.appendChild(sheet);side.appendChild(list());side.appendChild(both());
$('.here',side).addEventListener('click',function(){sheet.showModal();var c=$('a.on',sheet);if(c)c.scrollIntoView({block:'center',behavior:'instant'})});
sheet.addEventListener('click',function(e){if(e.target===sheet||e.target.closest('.hd button'))sheet.close()});
function wide(){return matchMedia('(min-width:1040px)').matches}
function openTools(o){tools.hidden=!o;side.classList.toggle('open',o);findB.setAttribute('aria-expanded',String(o))}
findB.addEventListener('click',function(){var o=tools.hidden;openTools(o);if(o)q.focus({preventScroll:true});else clear()});
function barH(){return wide()?0:side.offsetHeight}
function toY(e,off,smooth){scrollTo({top:Math.max(0,e.getBoundingClientRect().top+scrollY-off),behavior:smooth&&!matchMedia('(prefers-reduced-motion:reduce)').matches?'smooth':'instant'})}
function goSec(s){if(state.f!=='all'||state.q)clear();set(s,true);if(sheet.open)sheet.close();toY(s===bot?top:s,s===bot?0:barH()+6);spy();$('h2',s).focus({preventScroll:true})}
function goRec(id){var t=D.getElementById(id);if(!t)return;if(state.f!=='all'||state.q)clear();var s=t.closest('section');set(s,true);var b=$('[data-tab="recs"]',s);if(b)raw(b);toY(t,barH()+72);t.classList.remove('flash');void t.offsetWidth;t.classList.add('flash');spy()}
D.addEventListener('click',function(e){var a=e.target.closest('a[href^="#"]');if(!a)return;var t=D.getElementById(a.getAttribute('href').slice(1));if(!t)return;e.preventDefault();var s=t.closest('main>section');if(!s)return;goSec(s);if(t!==s)toY(t,barH()+16)});
var cur='';
function spy(){var y=barH()+90,c=S[0];S.forEach(function(x){if(!x.el.hidden&&x.el.getBoundingClientRect().top<=y)c=x});
  if(innerHeight+scrollY>=D.documentElement.scrollHeight-4&&!S[S.length-1].el.classList.contains('shut'))c=S[S.length-1];
  if(c.el.id===cur)return;cur=c.el.id;here.textContent=c.title;A('.toclist a').forEach(function(a){var on=a.dataset.s===cur;a.classList.toggle('on',on);if(on)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current')})}
var tick=0;addEventListener('scroll',function(){if(!tick)tick=requestAnimationFrame(function(){tick=0;spy()})},{passive:true});addEventListener('resize',spy);

/* ---- Recommendations | Why: tap or swipe; each side keeps its own place ---- */
var quiet=false;function raw(b){quiet=true;b.click();quiet=false}
function sideways(n,z){for(;n&&n!==z;n=n.parentElement)if(n.scrollWidth>n.clientWidth+2){var o=getComputedStyle(n).overflowX;if(o==='auto'||o==='scroll')return true}return false}
A('[data-tabs]').forEach(function(g){
  var id=g.dataset.tabs,btns=A('button',g),panels=btns.map(function(b){return $('[data-panel="'+id+':'+b.dataset.tab+'"]')});if(btns.length<2||panels.indexOf(null)>-1)return;
  var zone=el('div','swipezone'),last=0,pos={};panels[0].parentNode.insertBefore(zone,panels[0]);panels.forEach(function(p){zone.appendChild(p)});
  btns.forEach(function(b,i){b.type='button';b.dataset.label=b.textContent;b.setAttribute('aria-pressed',String(i===0));
    b.addEventListener('click',function(){btns.forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});if(i===last)return;
      var line=barH()+g.offsetHeight+6,p=panels[i];
      if(!quiet){p.classList.remove('in-l','in-r');void p.offsetWidth;p.classList.add(i>last?'in-r':'in-l')}
      last=i;if(quiet)return;
      var zt=zone.getBoundingClientRect().top;if(pos.y!=null&&line-pos.zt>0){scrollBy({top:zt-line+(pos[i]||0),behavior:'instant'})}})
    /* capture runs before the panels change, so the place being left can be kept */
  });
  g.addEventListener('click',function(e){if(!e.target.closest('button'))return;var line=barH()+g.offsetHeight+6;pos.zt=zone.getBoundingClientRect().top;pos.y=scrollY;pos[last]=Math.max(0,line-pos.zt)},true);
  var sx=0,sy=0,lock=null,skip=false;
  zone.addEventListener('touchstart',function(e){if(e.touches.length!==1){lock='v';return}var t=e.touches[0];sx=t.clientX;sy=t.clientY;lock=null;skip=sideways(e.target,zone)},{passive:true});
  zone.addEventListener('touchmove',function(e){if(lock||skip||e.touches.length!==1)return;var t=e.touches[0],dx=t.clientX-sx,dy=t.clientY-sy;if(Math.abs(dx)<10&&Math.abs(dy)<10)return;lock=Math.abs(dx)>Math.abs(dy)*1.5?'h':'v'},{passive:true});
  zone.addEventListener('touchend',function(e){if(lock!=='h'||skip)return;var t=e.changedTouches[0],dx=t.clientX-sx,dy=t.clientY-sy;lock=null;if(Math.abs(dx)>=60&&Math.abs(dx)>Math.abs(dy)*1.5){var n=btns[last+(dx<0?1:-1)];if(n)n.click()}},{passive:true});
  zone.addEventListener('touchcancel',function(){lock=null},{passive:true});
});

/* ---- protocol and drugs ---- */
A('.steps .s>b:first-child').forEach(function(b){b.textContent=b.textContent.replace(/^\s*\d+\s*·\s*/,'')});
A('#drugs table').forEach(function(t){t.setAttribute('data-noexpand','');var hs=[].map.call(t.rows[0].cells,function(c){return c.textContent});[].slice.call(t.rows,1).forEach(function(r){[].forEach.call(r.cells,function(c,i){if(i){c.dataset.l=hs[i];if(/^\s*[-–]\s*$/.test(c.textContent)){c.classList.add('nil');c.textContent='Not stated'}}else c.innerHTML='<span class="dn">'+c.innerHTML+'</span>'})})});

/* ---- flashcards: one at a time, or the full list ---- */
var grid=$('#fcgrid'),fb=$('.fcbar');
if(grid&&$('details.fc',grid)){var cards=A('details.fc',grid).map(function(d){return {q:$('summary',d).innerHTML,a:$('.a',d).innerHTML}}),order=cards.map(function(_,i){return i}),at=0,shown=false,deck=el('div','deck','<div class="st"><span class="n" aria-live="polite"></span></div><div class="pg"><i></i></div><button type="button" class="face"><span class="q"></span><span class="an"></span><span class="hint">Tap to see the answer</span></button><div class="ct"><button type="button" data-d="-1">Back</button><button type="button" class="go">Show answer</button><button type="button" data-d="1">Skip</button></div>');
  function draw(){var c=cards[order[at]];$('.n',deck).textContent='Card '+(at+1)+' of '+cards.length;$('.pg i',deck).style.width=(at+1)/cards.length*100+'%';$('.q',deck).innerHTML=c.q;$('.an',deck).innerHTML=c.a;$('.an',deck).hidden=!shown;$('.hint',deck).hidden=shown;$('.go',deck).textContent=shown?(at===cards.length-1?'Start again':'Next card'):'Show answer';$('[data-d="-1"]',deck).disabled=at===0;$('[data-d="-1"]',deck).style.opacity=at===0?.45:1}
  function step(d){at=(at+d+cards.length)%cards.length;shown=false;draw()}
  $('.face',deck).addEventListener('click',function(){shown=!shown;draw()});$('.go',deck).addEventListener('click',function(){if(shown)step(1);else{shown=true;draw()}});
  A('[data-d]',deck).forEach(function(b){b.addEventListener('click',function(){step(+b.dataset.d)})});
  fb.innerHTML='<button type="button" class="btn" data-x="shuffle">Shuffle</button><button type="button" class="btn" data-x="list">Show all as a list</button>';fb.before(deck);grid.hidden=true;
  fb.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;if(b.dataset.x==='shuffle'){for(var i=order.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=order[i];order[i]=order[j];order[j]=t}at=0;shown=false;draw();if(!grid.hidden)shuffleCards()}else{grid.hidden=!grid.hidden;deck.hidden=!grid.hidden;b.textContent=grid.hidden?'Show all as a list':'One card at a time'}});draw()}

/* ---- find and filter ---- */
var state={f:'all',q:''},saved=null,found=el('div','found');found.hidden=true;found.innerHTML='<span role="status"></span><button type="button">Clear</button>';main.insertBefore(found,main.firstChild);$('button',found).addEventListener('click',function(){clear();q.focus({preventScroll:true})});
var items=[];S.forEach(function(x){if(x.el===bot||/^(refs|cards|strengths)$/.test(x.el.id))return;A('.trial,.panel li,.steps .s,table tr:not(:first-child)',x.el).forEach(function(e){items.push({e:e,s:x,p:e.closest('.panel'),r:recs.filter(function(r){return r.el===e})[0],t:norm(e.textContent)})})});
function norm(s){return s.toLowerCase().replace(/[\u2010-\u2015]/g,'-').replace(/\s+/g,' ')}
function mark(w){if(!(window.CSS&&CSS.highlights&&window.Highlight))return;CSS.highlights.delete('find');if(!w.length)return;var rs=[];items.forEach(function(it){if(it.e.hidden||it.s.el.hidden)return;var k=D.createTreeWalker(it.e,NodeFilter.SHOW_TEXT),n;while((n=k.nextNode())){var s=n.nodeValue.toLowerCase();w.forEach(function(x){var i=-1;while((i=s.indexOf(x,i+1))>-1){var r=D.createRange();r.setStart(n,i);r.setEnd(n,i+x.length);rs.push(r)}})}});CSS.highlights.set('find',new (Function.prototype.bind.apply(Highlight,[null].concat(rs.slice(0,1500))))())}
function apply(){
  var on=state.f!=='all'||state.q,w=norm(state.q).trim().split(' ').filter(Boolean);
  if(on&&!saved)saved={o:S.map(function(x){return !x.el.classList.contains('shut')}),t:A('.tabs').map(function(g){return A('button',g).findIndex(function(b){return b.classList.contains('on')})}),y:scrollY};
  var no=/^(?:rec|bpa|gps|cq|statement|item)?\s*(\d[\da-z.-]*)$/.exec(norm(state.q).trim()),nr=0,no2=0;
  items.forEach(function(it){var ok=!on||((state.f==='all'||(it.r&&(state.f==='against'?it.r.against:it.r.kind===state.f)))&&(!w.length||(no&&it.r&&new RegExp('^[a-z]+-0*'+no[1].replace(/[^a-z0-9]+/g,'-')+'$').test(it.e.id))||(!(no&&/[a-z]/.test(state.q))&&w.every(function(x){return it.t.indexOf(x)>-1}))));
    it.e.hidden=!ok;it.ok=ok;if(on&&ok){if(it.r)nr++;else no2++}});
  S.forEach(function(x){var mine=items.filter(function(i){return i.s===x}),hit=mine.filter(function(i){return i.ok});x.el.hidden=!!on&&!hit.length;if(on&&hit.length)set(x.el,true);
    if(x.ct){var h=hit.filter(function(i){return i.r}).length;$('.cn',x.ct).textContent=on?h+' of '+x.n:x.n+(x.n===1?' rec':' recs')}
    var g=$('.tabs',x.el);if(g)A('button',g).forEach(function(b){var c=hit.filter(function(i){return i.p&&i.p.dataset.panel.split(':')[1]===b.dataset.tab}).length;b.textContent=on?(b.dataset.tab==='why'?'Why':'Recommendations')+' ('+c+')':b.dataset.label;b._c=c});
    if(g&&on&&hit.length){var bs=A('button',g);raw(bs[0]._c?bs[0]:bs[1])}
    A('.next',x.el).forEach(function(b){b.hidden=!!on});
    A('.toclist a').forEach(function(a){if(a.dataset.s===x.el.id)a.classList.toggle('off',x.el.hidden)})});
  A('[data-f]').forEach(function(b){if(b.closest('.chipsrow'))b.setAttribute('aria-pressed',String(b.dataset.f===state.f))});
  found.hidden=!on;if(on){var nm=state.f==='all'?'':(state.f==='against'?'against ':NAMES[state.f].toLowerCase()+' ');
    $('span',found).textContent=nr+no2?nr+' '+(state.f==='against'?'recommendation'+(nr===1?'':'s')+' against':nm+'recommendation'+(nr===1?'':'s'))+(no2?', '+no2+' other mention'+(no2===1?'':'s'):''):'Nothing matches. Try a drug, a number or a shorter word.'}
  else if(saved){S.forEach(function(x,i){set(x.el,saved.o[i])});A('.tabs').forEach(function(g,i){var b=A('button',g)[saved.t[i]];if(b)raw(b)});saved=null}
  mark(on?w.filter(function(x){return x.length>1}):[]);cur='';spy();
  if(on)toY(main,barH())}
function clear(){state.f='all';state.q='';q.value='';apply();if(!wide())openTools(false)}
var dl2;q.addEventListener('input',function(){clearTimeout(dl2);dl2=setTimeout(function(){state.q=q.value.trim();apply()},140)});
q.addEventListener('keydown',function(e){if(e.key==='Escape')clear();else if(e.key==='Enter')q.blur()});
D.addEventListener('click',function(e){var b=e.target.closest('[data-f]');if(!b)return;state.f=b.dataset.f===state.f&&b.closest('.chipsrow')?'all':b.dataset.f;if(!wide())openTools(true);apply()});
/* ---- inside the portal's side panel ---- */
A('a[href^="http"]').forEach(function(a){a.target='_blank';a.rel='noopener noreferrer'});
D.addEventListener('keydown',function(e){if(e.key==='Escape'&&!sheet.open&&e.target!==q&&window.parent!==window)parent.postMessage({glEsc:1},'*')});
spy();
})();
