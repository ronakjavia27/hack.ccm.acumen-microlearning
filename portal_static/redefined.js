(function(){
"use strict";
/* =========================================================== core */
var D=null, BM={items:{},folders:{}}, PR={cards:{},mcq:{},notes:{},activity:{},last:{}};
var S={view:'today', params:{}, topics:{spec:'',q:''}, topic:null, cards:{session:null}, mcq:{run:null, cfg:{spec:'',topic:'',n:10,mode:'tutor',filter:'all'}},
       pearls:{mode:'grid',q:'',system:'',subtopic:'',page:1,items:[],total:0,pages:1,qf:null},
       trials:{q:'',spec:'',res:'',sort:'new',limit:40}};
var $=function(s,r){return (r||document).querySelector(s)}, $$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var esc=function(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})};
var ic=function(id,st){return '<svg class="i" aria-hidden="true"'+(st?' style="'+st+'"':'')+'><use href="#'+id+'"/></svg>'};
function hashColor(s){var h=0;for(var i=0;i<s.length;i++)h=(h*31+s.charCodeAt(i))>>>0;return 'hsl('+(h%360)+' 42% 45%)'}
var color=function(s){return (D&&D.colors&&D.colors[s])||hashColor(s||'')};
function md(src){return window.marked?marked.parse(String(src||'')):'<pre style="white-space:pre-wrap">'+esc(src)+'</pre>'}
function mdi(src){return window.marked?marked.parseInline(esc(src)):esc(src)}
function mathify(el){if(window.renderMathInElement&&el){try{renderMathInElement(el,{delimiters:[{left:'$$',right:'$$',display:true},{left:'\\(',right:'\\)',display:false}],throwOnError:false})}catch(e){}}}
function api(url,opts){return fetch(url,Object.assign({credentials:'same-origin'},opts||{})).then(function(r){if(r.status===401){signedOut();return new Promise(function(){})}return r.json()})}
function signedOut(){Promise.race([forget(),new Promise(function(r){setTimeout(r,800)})]).then(function(){location.reload()})}
function trunc(s,n){s=String(s||'');return s.length>n?s.slice(0,n-1)+'…':s}
function count(arr,key){var m={};arr.forEach(function(x){var k=x[key]||'Other';m[k]=(m[k]||0)+1});return m}
function keysBy(m){return Object.keys(m).sort(function(a,b){return m[b]-m[a]||a.localeCompare(b)})}
function ymd(d){return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
function today(){return ymd(new Date())}
function addDays(n){var d=new Date();d.setDate(d.getDate()+n);return ymd(d)}
function pill(s,extra){var t=esc(s)+(extra?' · '+esc(extra):'');return '<span class="pill" title="'+t+'"><span class="dot" style="--c:'+color(s)+'"></span><span class="pl">'+t+'</span></span>'}
function toast(t){var el=$('#toast');el.textContent=t;el.classList.add('on');clearTimeout(toast._t);toast._t=setTimeout(function(){el.classList.remove('on')},1800)}
function shuffle(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t}return a}
var isGuideline=function(a){return (a.type||'').toLowerCase()==='guideline'};
/* Notes, guidelines and trials already fetched this visit (last 16, 10 min): reopening one is instant, and warm() starts the
   fetch when a finger lands on a row or the mouse rests on it. Failures are not kept. */
var GC={},GO=[];
function grab(u){var c=GC[u];if(c&&Date.now()-c.at<6e5)return c.p;var drop=function(){delete GC[u]};
  c=GC[u]={at:Date.now(),p:api(u).then(function(d){if(!d||d.error||d.detail)drop();return d},function(e){drop();throw e})};
  GO=GO.filter(function(x){return x!==u});GO.push(u);while(GO.length>16)delete GC[GO.shift()];return c.p}
/* scripts only some visits need (Antibiotics, calculators); addresses come from <meta name="js-…"> */
var JSP={};
function loadJs(n){return JSP[n]||(JSP[n]=new Promise(function(ok,no){var s=document.createElement('script');s.src=$('meta[name="js-'+n+'"]').content;s.onload=ok;
  s.onerror=function(){delete JSP[n];s.remove();no(new Error('script '+n))};document.head.appendChild(s)}))}
var calm=function(){return matchMedia('(prefers-reduced-motion: reduce)').matches};
function norm(s){return String(s||'').toLowerCase().replace(/[^a-z0-9]+/g,' ').trim()}

/* =========================================================== progress */
var pending={cards:{},mcq:{},notes:{},activity_inc:0,act_d:'',hist:[],last:null}, flushT=null, HIS={};
/* LOC: what was done on this page before the server's progress arrived (the screen may have started from the device copy) */
var LOC={cards:{},mcq:{},notes:{},act:{},last:{}};
function mergeProgress(pr){var L=LOC||{cards:{},mcq:{},notes:{},act:{},last:{}},o={};LOC=null;if(!pr)return;
  ['cards','mcq','notes'].forEach(function(k){o[k]=Object.assign({},pr[k],L[k])});
  o.activity=Object.assign({},pr.activity);Object.keys(L.act).forEach(function(d){o.activity[d]=Math.max(o.activity[d]||0,PR.activity[d]||0)});o.last=Object.assign({},pr.last,L.last);
  PR=Object.assign({},PR,pr,o)}
function queue(kind,id,val){pending[kind][id]=val;PR[kind][id]=val;if(LOC)LOC[kind][id]=val;later()}
function hhmm(){var d=new Date();return ('0'+d.getHours()).slice(-2)+':'+('0'+d.getMinutes()).slice(-2)}
/* history event {k:note|cards|mcq|pearls|read, key, t, n, c}: what was done today (the count alone lives in PR.activity) */
function hist(ev){var d=today(),h=pending.hist,e=null;for(var i=0;i<h.length;i++)if(h[i].d===d&&h[i].key===ev.key){e=h[i];break}
  if(e){e.n+=ev.n||1;e.c=(e.c||0)+(ev.c||0);e.at=hhmm()}else h.push({d:d,k:ev.k,key:ev.key,t:String(ev.t||'').slice(0,80),n:ev.n||1,c:ev.c||0,at:hhmm()});
  delete HIS[d];if(h.length>=50)flush();else later()}
function bump(n,ev){var t=today();if(pending.activity_inc&&pending.act_d&&pending.act_d!==t)flush();pending.activity_inc+=n||1;pending.act_d=t;PR.activity[t]=(PR.activity[t]||0)+(n||1);if(LOC)LOC.act[t]=1;if(ev)hist(ev);later();renderStreak()}
function setLast(o){pending.last=Object.assign(pending.last||{},o);PR.last=Object.assign(PR.last||{},o);if(LOC)Object.assign(LOC.last,o);later()}
function later(){clearTimeout(flushT);flushT=setTimeout(flush,1200)}
function flush(){
  var body={},any=false;
  ['cards','mcq','notes'].forEach(function(k){if(Object.keys(pending[k]).length){body[k]=pending[k];any=true}});
  if(pending.activity_inc){body.activity_inc=pending.activity_inc;body.activity_date=pending.act_d||today();any=true}
  if(pending.hist.length){body.history_add=pending.hist;any=true}
  if(pending.last){body.last=pending.last;any=true}
  if(!any)return Promise.resolve();
  keepProgress();
  pending={cards:{},mcq:{},notes:{},activity_inc:0,act_d:'',hist:[],last:null};
  return fetch('/api/redefined/progress',{method:'PATCH',credentials:'same-origin',keepalive:true,headers:{'Content-Type':'application/json'},body:JSON.stringify(body)}).catch(function(){});
}
window.addEventListener('pagehide',flush);
document.addEventListener('visibilitychange',function(){if(document.visibilityState==='hidden')flush()});
function streak(){var n=0,d=new Date();if(!(PR.activity[today()]>0))d.setDate(d.getDate()-1);
  for(var g=0;g<400;g++){var k=ymd(d);if(PR.activity[k]>0){n++;d.setDate(d.getDate()-1)}else break}return n}
function streakRow(){var n=streak();return ic('i-flame')+'<span>'+(n?n+' day streak':'Start a streak today')+'</span>'}
function renderStreak(){var el=$('#acctStreak');if(el){var n=streak();el.innerHTML=streakRow();el.classList.toggle('zero',!n)}}

/* SM-2 lite. card state {e:ease, i:interval days, d:due, r:reps, l:lapses} */
function sm2(st,q){
  st=Object.assign({e:2.5,i:0,r:0,l:0},st||{});
  if(q===1){st.r=0;st.l++;st.i=0;st.e=Math.max(1.3,st.e-0.2);st.d=today();return st}
  st.r++;
  if(st.r===1)st.i=q===4?3:1;
  else if(st.r===2)st.i=q===2?3:q===3?4:6;
  else st.i=Math.max(st.i+1,Math.round(st.i*st.e*(q===2?0.8:q===4?1.3:1)));
  st.e=Math.max(1.3,st.e+(q===2?-0.15:q===4?0.15:0));
  st.d=addDays(st.i);return st}
function previewIv(st,q){var s=sm2(JSON.parse(JSON.stringify(st||{})),q);return q===1?'<10m':s.i<30?s.i+'d':Math.round(s.i/30)+'mo'}
function cardState(id){return PR.cards[id]}
function isDue(id){var s=PR.cards[id];return !!(s&&s.d&&s.d<=today())}
function deckStats(d){var due=0,neu=0,learned=0,mast=0;d.cards.forEach(function(c){var s=PR.cards[c.id];if(!s)neu++;else{learned++;if(s.d<=today())due++;if(s.i>=21)mast++}});return {due:due,neu:neu,learned:learned,mast:mast,total:d.cards.length}}
function totalDue(){var n=0;D.decks.forEach(function(d){n+=deckStats(d).due});return n}
function totalNew(){return D.decks.reduce(function(a,d){return a+deckStats(d).neu},0)}

/* =========================================================== nav */
var NAV=[{sep:'Study'},{id:'today',label:'Today',icon:'i-home'},{id:'topics',label:'Topics',icon:'i-book',feat:['theory','guidelines']},
  {id:'cards',label:'Flashcards',icon:'i-cards',feat:'theory'},{id:'mcq',label:'MCQs',icon:'i-quiz',feat:'theory'},
  {id:'pearls',label:'Pearls',icon:'i-pearl',feat:'pearls'},{sep:'Reference'},
  {id:'saved',label:'Saved',icon:'i-bm',feat:'bookmarks'},
  {id:'trials',label:'Trials',icon:'i-trial',feat:'trials'}];
var TABS=['today','topics','cards','mcq','pearls'];
/* `feat` is one flag or a list of which any is enough */
function navOn(n){return !n.feat||[].concat(n.feat).some(function(f){return D.features[f]})}
function navMeta(id){
  if(id==='topics')return '<span class="count">'+(D.features.theory?D.notes:guidelines()).length+'</span>';
  if(id==='cards'){var n=totalDue();return n?'<span class="due" title="cards due">'+n+'</span>':'<span class="count">'+D.decks.reduce(function(a,d){return a+d.cards.length},0)+'</span>'}
  if(id==='mcq')return '<span class="count">'+D.mcqs.length+'</span>';
  if(id==='pearls')return '<span class="count">'+D.pearl_count+'</span>';
  if(id==='trials')return '<span class="count">'+D.trials.length+'</span>';
  if(id==='saved'){var k=Object.keys(BM.items||{}).length;return k?'<span class="count">'+k+'</span>':''}
  return ''}
function curNav(){return S.view==='topic'?'topics':S.view==='digest'?'today':S.view==='pending'?'cards':S.view==='abx'?'today':S.view}
function renderNav(){
  var h='',t='';
  NAV.forEach(function(n){
    if(n.sep){h+='<div class="rail-label">'+n.sep+'</div>';return}
    if(!navOn(n))return;
    var cur=curNav()===n.id?' aria-current="page"':'';
    h+='<button class="nav-btn" data-go="'+n.id+'"'+cur+'>'+ic(n.icon)+'<span>'+n.label+'</span>'+navMeta(n.id)+'</button>';
    if(TABS.indexOf(n.id)>-1)t+='<button data-go="'+n.id+'"'+cur+'>'+ic(n.icon)+'<span>'+(n.id==='cards'?'Cards':n.label)+'</span></button>';
  });
  var bars=[$('#nav'),$('#tabbar')],marks=marksAt(bars,'aria-current');
  $('#nav').removeAttribute('aria-busy');$('#nav').innerHTML=h;$('#drawerNav').innerHTML=h;$('#tabbar').innerHTML=t;marksSlide(marks,bars,'aria-current')}
function pageURL(view,params){var u=new URL(location);u.search='';u.searchParams.set('v',view);
  if(params)Object.keys(params).forEach(function(k){if(params[k]!=null&&params[k]!=='')u.searchParams.set(k,params[k])});return u.href}
function setURL(view,params){hpage(pageURL(view,params));
  if(view==='cards'&&S.cards.session)HELD[H.p]={k:'cards',s:S.cards.session};if(view==='mcq'&&S.mcq.run)HELD[H.p]={k:'mcq',s:S.mcq.run}}
function go(view,params){
  var same=S.view===view&&!H.c.rd&&!H.going&&pageURL(view,params)===location.href;   /* tapping the page you are on adds no history entry */
  if(S.view==='topic'&&view!=='topic')saveReading();
  S.view=view;S.params=params||{};if(!same)setURL(view,params);renderNav();render();window.scrollTo(0,0);$('#view').focus({preventScroll:true});enter()}

/* ---------------- Back button ----------------
   history.state = {p:page id, i:position, rd?:{k,v,n} item open in the reader (n = how many readers deep), t?:temporary layers on top,
   ax?/axp?: Antibiotics screen and the one before it}.
   - Pages and reader items are real entries: Back returns to them, Forward and reload too.
   - Drawer, search, sheets, account menu, calculators and full-screen views are temporary layers (T): Back closes them, and moving on
     from one replaces its entry. Closing with X, Esc or a tap outside takes the entry away again (settle), one task later so a page
     opened in the same tap can reuse it. history.go() is asynchronous: hrun() holds new entries until it has landed. */
var H={c:{},p:'',going:0,back:0,t:0,gt:0,q:[],sync:0,ax1:0},T=[],RD=null,HELD={},YS={},PEND=null,PIDN=0,PIDB=Date.now().toString(36);
function pid(){return PIDB+(++PIDN)}
function hset(st,url,rep){st.i=(H.c.i||0)+(rep?0:1);H.c=st;try{history[rep?'replaceState':'pushState'](st,'',url||location.href)}catch(e){}}
function hrun(fn){if(H.going)H.q.push(fn);else fn()}
function hdrain(){var q=H.q;H.q=[];q.forEach(function(f){f()});hsoon()}
function hsoon(){if(!H.t)H.t=setTimeout(settle,0)}
function hback(){H.back=1;hsoon()}
function settle(){H.t=0;if(H.going)return;var c=H.c,n=Math.max(0,(c.t||0)-T.length);if(!T.length&&!RD&&c.rd)n+=c.rd.n;if(!T.length)n+=H.back;H.back=0;if(!n)return;
  H.going=1;clearTimeout(H.gt);H.gt=setTimeout(function(){if(!H.going)return;H.going=0;hset(hbase(H.c),null,true);renderNav();render();hdrain()},700);   /* nothing to go back to: carry on from here */
  history.go(-n)}
function hbase(c){var o={p:c.p};if(c.ax){o.ax=c.ax;o.axp=c.axp}return o}
function layersOff(){while(T.length)T.pop().off()}
function hpage(url){var p=pid();if(H.p)YS[H.p]=scrollY;PEND=null;layersOff();if(RD)readerOff();H.p=p;hrun(function(){hset({p:p},url,!!H.c.t)})}
/* a guideline, trial, pearl or user opened in the reader; opening one from another keeps the first in history */
function hread(k,v){var same=RD&&RD.k===k&&RD.v===v;RD={k:k,v:v};if(same||H.sync)return;
  hrun(function(){var c=H.c,o=hbase(c);if(c.rd&&c.rd.k===k&&c.rd.v===v&&!c.t)return;o.rd={k:k,v:v,n:(c.rd?c.rd.n:0)+1};hset(o,null,!!c.t)})}
function layerOn(k,off){if(T.some(function(x){return x.k===k}))return;T.push({k:k,off:off});
  hrun(function(){if((H.c.t||0)>=T.length)return;var o=hbase(H.c);if(H.c.rd)o.rd=H.c.rd;o.t=(H.c.t||0)+1;hset(o)})}
function layerOff(k){var n=T.length;T=T.filter(function(x){return x.k!==k});if(T.length!==n)hsoon()}
function openItem(r){if(r.k==='trial')openTrial(r.v);else if(r.k==='pearl')openPearl(r.v,BM.items['pearl:'+r.v]);else if(r.k==='user'&&D.user.is_admin)openUser(r.v);
  else if(r.k==='guideline'){var a=D.articles.find(function(x){return x.id===r.v});if(a)openGuideline(a)}}
function syncReader(st){var r=st.rd;if(!r){if(RD)closeReader();return}if(RD&&RD.k===r.k&&RD.v===r.v)return;H.sync=1;try{openItem(r)}finally{H.sync=0}}
/* a card or question set belongs to the page entry it was started on, so Back leaves it and Forward returns to it */
function syncSession(){var h=HELD[H.p];
  if(S.view==='cards')S.cards.session=h&&h.k==='cards'?h.s:null;
  if(S.view==='mcq'){var r=h&&h.k==='mcq'?h.s:null,old=S.mcq.run;if(!r&&old&&!old.done){old.paused=Date.now();S.mcq.paused=old}S.mcq.run=r;if(r)mcqOn(r)}}
function showPage(st,still){if(S.view==='topic')saveReading();H.p=st.p;readURL();syncSession();renderNav();PEND=null;render();var y=YS[st.p];if(y!=null){PEND=y;applyPend()}enter(still)}
/* pages that fill in late (topics) get their scroll position back once they are tall enough */
function applyPend(){if(PEND==null||document.documentElement.scrollHeight-innerHeight<PEND-2)return;scrollTo(0,PEND);if(S.view!=='topic'||HF.el||PEND===0)PEND=null}
['wheel','touchstart','keydown'].forEach(function(n){window.addEventListener(n,function(){PEND=null},{passive:true,capture:true})});
window.addEventListener('popstate',function(e){if(!D)return;var st=e.state,prog=H.going;H.going=0;clearTimeout(H.gt);
  if(!st||!st.p){st={p:pid(),i:(H.c.i||0)+1};try{history.replaceState(st,'')}catch(x){}}
  H.c=st;var other=st.p!==H.p;
  if(!prog||other){while(T.length>(other?0:st.t||0))T.pop().off();
    if(other){if(RD)readerOff();showPage(st,e.hasUAVisualTransition)}
    else if(window.ABX&&S.view==='abx'&&!st.rd&&!RD)abxSync(st);
    syncReader(st)}
  hdrain()});
/* the end of a set: back to the page it was started from when that is where the button leads, otherwise in place */
function startedFrom(kind,prev){if(HELD[H.p]&&HELD[H.p].k===kind&&S.view===kind){var o=HELD[H.p].s;HELD[H.p].s=prev;prev.from=o.from;return true}prev.from=S.view;return false}
function endSet(s,view){delete HELD[H.p];if(s&&s.from===view&&!H.c.t)hback();else if(S.view!==view)go(view);else{renderNav();render();enter()}}
function readURL(){var u=new URL(location);S.view=u.searchParams.get('v')||'today';S.params={};u.searchParams.forEach(function(v,k){if(k!=='v')S.params[k]=v});
  /* old addresses: Guidelines is a Topics tab, Papers was removed (2026-12-25) */
  if(S.view==='guidelines'){S.view='topics';u.search='?v=topics&kind=guidelines'}else if(S.view==='papers'){S.view='today';u.search='?v=today'}else return;
  S.params={};history.replaceState(H.c,'',u)}

document.addEventListener('click',function(e){
  if(acctOpen&&!e.target.closest('#acctMenu')&&!e.target.closest('#avatar'))closeAcct();
  var g=e.target.closest('[data-go]');if(g){e.preventDefault();var p={};Object.keys(g.dataset).forEach(function(k){if(/^p[a-z]/.test(k))p[k.slice(1).toLowerCase()]=g.dataset[k]});closeReader();closeDrawer();closeAcct();go(g.dataset.go,p);return}
  var a=e.target.closest('[data-act]');if(a&&ACT[a.dataset.act]){e.preventDefault();if(['menu','closeDrawer','theme'].indexOf(a.dataset.act)<0){closeDrawer();closeAcct()}ACT[a.dataset.act](a);return}
  var b=e.target.closest('[data-bm]');if(b){var ref=b.dataset.bm,icon=b.classList.contains('save');toggleBM(ref,JSON.parse(b.dataset.meta)).then(function(){var on=!!BM.items[ref];b.classList.toggle(icon?'on':'saved',on);b.innerHTML=ic(on?'i-bmf':'i-bm')+(icon?'':(on?'Saved':'Save'));renderNav()});return}
  var o;
  if((o=e.target.closest('[data-guideline]'))){openGuideline(D.articles.find(function(x){return x.id===o.dataset.guideline}));return}
  if((o=e.target.closest('[data-trial]'))){openTrial(o.dataset.trial);return}
  if((o=e.target.closest('[data-ref]'))){openRef(o.dataset.ref);return}
  if((o=e.target.closest('[data-unsave]'))){toggleBM(o.dataset.unsave,{}).then(function(){renderNav();if(S.view==='saved')render()});return}
  if((o=e.target.closest('[data-dg]'))){openDigest(o.dataset.dg);return}
});
function noteURL(id){return '/api/redefined/note?id='+encodeURIComponent(id)}
function guideURL(a){return '/api/redefined/guideline?file_name='+encodeURIComponent(a.file_name)+'&system='+encodeURIComponent(a.system)+'&type='+encodeURIComponent(a.type)}
function trialURL(k){return '/api/trial/'+encodeURIComponent(k)}
function warm(el){var d=el.dataset,quiet=function(){},g,i,k,v,n;
  if(d.act==='calc'||d.act==='palette'){loadJs('calc').catch(quiet);return}
  if(d.go==='abx'){loadJs('abx').catch(quiet);grab(ABX_URL).catch(quiet);return}
  var u='';if(d.go==='topic'&&d.pid)u=noteURL(d.pid);else if(d.trial)u=trialURL(d.trial);else if(d.guideline){g=D.articles.find(function(x){return x.id===d.guideline});if(g)u=guideURL(g)}
  else if(d.dg==='trial'||d.dg==='guideline'){v=digestState()[d.dg];if(v)u=d.dg==='trial'?trialURL(trKey(v)):guideURL(v)}
  else if(d.ref){i=d.ref.indexOf(':');k=d.ref.slice(0,i);v=d.ref.slice(i+1);
    if(k==='trial')u=trialURL(v);else if(k==='guideline'||k==='paper'){g=D.articles.find(function(x){return x.file_name===v});if(g)u=guideURL(g)}
    else if(k==='note'||k==='theory'){n=noteById(v);if(n)u=noteURL(n.id)}}
  if(u)grab(u).catch(quiet)}
(function(){var t=0,on=null,sel='[data-go=topic],[data-go=abx],[data-guideline],[data-trial],[data-ref],[data-dg],[data-act=calc],[data-act=palette]';
  function arm(e,ms){if(!D)return;var el=e.target.closest&&e.target.closest(sel);if(el===on)return;clearTimeout(t);on=el;if(el)t=setTimeout(function(){warm(el)},ms)}
  function off(){clearTimeout(t);on=null}
  document.addEventListener('pointerover',function(e){if(e.pointerType==='mouse'&&!(navigator.connection&&navigator.connection.saveData))arm(e,80)},{passive:true});
  document.addEventListener('pointerdown',function(e){on=null;arm(e,e.pointerType==='mouse'?0:40)},{passive:true});   /* 40 ms: a scroll cancels it first */
  document.addEventListener('pointercancel',off,{passive:true})})();
var ACT={
  about:function(){modal(md(D.disclaimer),[['Close','']])},
  feedback:function(){window.open(D.links.feedback,'_blank','noopener')},
  logout:function(){var sent=flush();Promise.race([Promise.all([sent,forget()]),new Promise(function(r){setTimeout(r,2000)})]).then(function(){return fetch('/api/logout',{method:'POST',credentials:'same-origin'})}).then(function(){location.href='/'})},
  palette:function(){openPalette()},
  again:function(){render()},
  closeReader:function(){closeReader()}
};

/* =========================================================== render */
var VIEWS={}, AFTER={};
function render(){S.pm=Object.assign({},S.params);   /* some views use up their params while drawing; placeOf() still needs them */
  var v=VIEWS[S.view]?S.view:'today',marks=marksAt($$('#view .seg'),'aria-pressed');if(window.ABX)ABX.unmount();S.html=VIEWS[v]();$('#view').innerHTML=S.html;if(AFTER[v])AFTER[v]();$('#readbar').style.transform='scaleX(0)';
  marksSlide(marks,$$('#view .seg'),'aria-pressed');ringsFill()}

/* ---------------- Screen motion ----------------
   Everything here is decoration on a page that is already drawn and usable; calm() (reduced motion) skips all of it. */
var EASE='cubic-bezier(.22,1,.36,1)';
function move(el,frames,ms,o){if(!el||!el.animate||calm())return null;return el.animate(frames,Object.assign({duration:ms,easing:EASE},o||{}))}
/* where a screen sits: menu position, Topics tab, depth. Moving to a later tab or deeper comes from the right, back or earlier from the left */
function placeOf(){var c=curNav(),p=S.pm||{},ses=(S.view==='cards'&&S.cards.session)||(S.view==='mcq'&&S.mcq.run);
  return {n:NAV.map(function(x){return x.id||''}).indexOf(c),k:S.view==='topics'?['theory','practical','guidelines'].indexOf(p.kind||'theory'):-1,d:S.view==='topic'||ses?2:S.view!==c||p.spec?1:0}}
var VA=null;
function enter(still){var a=S.at||placeOf(),b=S.at=placeOf(),d=a.n!==b.n?b.n-a.n:a.d!==b.d?b.d-a.d:a.k>-1&&b.k>-1?b.k-a.k:0;if(VA)VA.cancel();VA=null;if(still||RD)return;
  VA=move($('#view'),[{opacity:.3,transform:'translateX('+(d>0?20:d<0?-20:0)+'px)'},{opacity:1,transform:'none'}],220)}
/* the highlight of a tab bar or segmented control glides from the old choice to the new one (it is the button's ::before) */
function marksAt(groups,attr){return groups.map(function(g){var b=$('['+attr+']:not(['+attr+'=false])',g);if(!b)return null;var r=b.getBoundingClientRect(),q=g.getBoundingClientRect();
  return {k:g.id||g.getAttribute('aria-label')||g.getAttribute('aria-labelledby'),i:$$('button',g).indexOf(b),x:r.left-q.left,y:r.top-q.top,w:r.width}}).filter(Boolean)}
function marksSlide(old,groups,attr){if(!old.length||calm())return;marksAt(groups,attr).forEach(function(m,j){var o=old.filter(function(x){return x.k===m.k})[0];if(!o||o.i===m.i||!m.w||!o.w)return;
  var g=groups.filter(function(x){return (x.id||x.getAttribute('aria-label')||x.getAttribute('aria-labelledby'))===m.k})[0],b=$$('button',g)[m.i],tab=g.id==='tabbar';
  try{b.animate(tab?[{transform:'translateX('+(o.x+o.w/2-m.x-m.w/2)+'px)'},{transform:'none'}]:[{transform:'translate('+(o.x-m.x)+'px,'+(o.y-m.y)+'px)',width:o.w+'px'},{transform:'none',width:m.w+'px'}],{duration:260,easing:EASE,pseudoElement:'::before'})}catch(e){}})}
/* numbers count up and rings fill once, when there is something new to show */
function tween(ms,fn){if(calm()){fn(1);return}var t0=0;function f(t){if(!t0)t0=t;var k=Math.min(1,(t-t0)/ms);fn(1-Math.pow(1-k,3));if(k<1)requestAnimationFrame(f)}fn(0);requestAnimationFrame(f)}
var RINGS={};
function ringsFill(){$$('#view [data-ring]').forEach(function(r){var id=r.dataset.ring,to=+r.dataset.v,was=RINGS[id];RINGS[id]=to;if(was==null||to<=was||calm())return;
  if(to>=100)move(r,[{transform:'scale(.5)'},{transform:'scale(1.15)',offset:.6},{transform:'none'}],420);
  else tween(500,function(k){r.style.setProperty('--p',was+(to-was)*k)})})}
/* touch: pull a sheet the way it leaves; letting go early puts it back. o = {zone, panel(), axis:'x'|'y', sign, close, ok(e)} */
function pullClose(o){var s=null,z=o.zone;
  z.addEventListener('pointerdown',function(e){if(s||e.pointerType==='mouse'||!e.isPrimary||!matchMedia('(max-width:860px)').matches||!o.ok(e))return;s={id:e.pointerId,x:e.clientX,y:e.clientY,d:0,v:0,l:0,t:e.timeStamp,on:false,p:o.panel()}});
  z.addEventListener('pointermove',function(e){if(!s||e.pointerId!==s.id)return;var dx=e.clientX-s.x,dy=e.clientY-s.y,a=(o.axis==='x'?dx:dy)*o.sign,c=Math.abs(o.axis==='x'?dy:dx);
    if(!s.on){if(c>10&&c>a){s=null;return}if(a<8)return;s.on=true;s.off=a;s.p.style.transition='none';try{z.setPointerCapture(s.id)}catch(x){}}
    a=Math.max(0,a-s.off);var dt=e.timeStamp-s.t;if(dt>0){s.v=(a-s.l)/dt;s.l=a;s.t=e.timeStamp}s.d=a;s.p.style.transform=tr(a)});
  function tr(a){return o.axis==='x'?'translateX('+a*o.sign+'px)':'translateY('+a*o.sign+'px)'}
  function up(e){if(!s||e.pointerId!==s.id)return;var g=s;s=null;if(!g.on)return;z._sw=Date.now();var p=g.p,size=o.axis==='x'?p.offsetWidth:p.offsetHeight,out=e.type==='pointerup'&&(g.d>Math.min(140,size*.3)||(g.d>30&&g.v>.5));
    var reset=function(){p.style.transform='';void p.offsetWidth;p.style.transition=''},done=function(){if(!out){reset();return}p.style.transform=tr(size+40);o.close();setTimeout(reset,240)},an=move(p,[{transform:tr(g.d)},{transform:out?tr(size+40):'none'}],220,{fill:'forwards'});
    if(!an){done();return}var once=false,fin=function(){if(once)return;once=true;done();an.cancel()};an.onfinish=fin;setTimeout(fin,300)}
  z.addEventListener('pointerup',up);z.addEventListener('pointercancel',up);
  z.addEventListener('click',function(e){if(z._sw&&Date.now()-z._sw<350){e.stopPropagation();e.preventDefault()}},true)}
pullClose({zone:$('#readerTop'),panel:function(){return $('#reader')},axis:'y',sign:1,close:function(){closeReader()},ok:function(){return !!RD}});
pullClose({zone:$('#calcBox'),panel:function(){return $('#calcBox')},axis:'y',sign:1,close:function(){calcClose()},ok:function(e){return !!e.target.closest('.calc-h')}});
pullClose({zone:$('#modal .card'),panel:function(){return $('#modal .card')},axis:'y',sign:1,close:function(){closeModal()},ok:function(e){return $('#modal').classList.contains('fits')&&!e.target.closest('input,select,textarea')}});
new MutationObserver(function(){var b=$('#modalBody');$('#modal').classList.toggle('fits',b.scrollHeight<=b.clientHeight+2)}).observe($('#modalBody'),{childList:true,subtree:true});   /* a sheet that scrolls keeps its scrolling */
pullClose({zone:$('#drawer'),panel:function(){return $('#drawer')},axis:'x',sign:-1,close:function(){closeDrawer()},ok:function(){return $('#drawer').classList.contains('on')}});

/* Study activity drawn as a monitor trace: one QRS-style spike per day, height = items done.
   The strip scrolls back through every stored day (7 visible); each day is a button that opens what was done that day. */
var TR={sl:null,end:null},TRSTEP=36,DOW=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'],MONS=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],HIST_SINCE='2026-12-07';
function traceSpan(){var first='';for(var k in PR.activity)if((PR.activity[k]||0)>0&&(!first||k<first))first=k;var fit=Math.ceil((($('#view')||{}).clientWidth||360)/TRSTEP)+1;if(!first)return fit;
  return Math.max(fit,Math.min(400,Math.round((new Date(today()+'T00:00:00')-new Date(first+'T00:00:00'))/864e5)+8))}
function weekTraceHTML(){var N=traceSpan(),STEP=TRSTEP,W=N*STEP,H=126,BASE=98,HALF=18,past='M0 '+BASE,now='',lab='',btn='';
  for(var i=N-1;i>=0;i--){var idx=N-1-i,cx=idx*STEP+HALF,dd=new Date();dd.setDate(dd.getDate()-i);var k=ymd(dd),n=PR.activity[k]||0,h=n?Math.round(16+Math.min(n,40)*1.7):0,seg;
    if(n)seg='L'+(cx-14)+' '+BASE+'Q'+(cx-10)+' '+(BASE-8)+' '+(cx-6)+' '+BASE+'L'+(cx-4)+' '+BASE+'L'+(cx-2)+' '+(BASE+6)+'L'+cx+' '+(BASE-h)+'L'+(cx+2)+' '+(BASE+12)+'L'+(cx+4)+' '+BASE+'Q'+(cx+10)+' '+(BASE-14)+' '+(cx+16)+' '+BASE;
    else seg='L'+(cx+16)+' '+BASE;
    if(i===0)now='M'+(idx*STEP)+' '+BASE+seg+'L'+W+' '+BASE;else past+=seg+'L'+((idx+1)*STEP)+' '+BASE;
    lab+='<span'+(i===0?' class="today"':'')+'><i>'+DOW[dd.getDay()].charAt(0)+'</i><em>'+(dd.getDate()===1?MONS[dd.getMonth()]:dd.getDate())+'</em></span>';
    btn+='<button type="button" class="md" tabindex="'+(i===0?0:-1)+'" data-act="traceDay" data-day="'+k+'" aria-label="'+DOW[dd.getDay()]+' '+dd.getDate()+' '+MONS[dd.getMonth()]+', '+n+' item'+(n===1?'':'s')+(i===0?' (today)':'')+'"></button>'}
  return '<div class="monitor"><div class="mhead"><span class="mrange mono" id="mRange" aria-hidden="true"></span><span class="mctl"><button type="button" class="mtoday" id="mToday" data-act="traceToday" hidden>Today</button>'+
    '<button type="button" class="mbtn" data-act="traceBack" aria-label="Earlier days">'+ic('i-arrow')+'</button><button type="button" class="mbtn fwd" data-act="traceFwd" aria-label="Later days">'+ic('i-arrow')+'</button></span></div>'+
    '<div class="mscroll" id="mScroll" data-n="'+N+'" role="group" aria-label="Study activity by day. Scroll sideways for earlier days; choose a day to see what was done."><div class="mtrack" style="width:'+W+'px">'+
    '<svg width="'+W+'" height="'+H+'" viewBox="0 0 '+W+' '+H+'" aria-hidden="true" focusable="false"><path class="tr" d="'+past+'"/><path class="tr now" d="'+now+'"/><circle class="cur" cx="'+(W-2)+'" cy="'+BASE+'" r="3"/></svg>'+
    '<div class="wl" aria-hidden="true">'+lab+'</div><div class="mdays" id="mDays">'+btn+'</div></div></div></div>'}
/* today's part of the strip is drawn like a monitor writing it, on the first look and whenever today's count has grown */
function spike(s){var n=PR.activity[today()]||0,p=$('.tr.now',s),c=$('.cur',s),now=Date.now(),key=today()+':'+n;if(!n||calm()||!p||!p.getTotalLength||(TR.key===key&&now-(TR.at||0)>600))return;if(TR.key!==key)TR.at=now;TR.key=key;
  var L=Math.ceil(p.getTotalLength());move(p,[{strokeDasharray:L+' '+L,strokeDashoffset:L},{strokeDasharray:L+' '+L,strokeDashoffset:0}],700,{easing:'ease-in-out'});move(c,[{opacity:0},{opacity:0,offset:.85},{opacity:1}],700,{easing:'linear'})}
function traceInit(){var s=$('#mScroll');if(!s)return;var N=+s.dataset.n,raf=0,fmt=function(i){var d=new Date();d.setDate(d.getDate()-(N-1-i));return d.toLocaleDateString(undefined,{day:'numeric',month:'short'})};
  var sync=function(){raf=0;var end=s.scrollLeft>=s.scrollWidth-s.clientWidth-TRSTEP/2;TR.sl=s.scrollLeft;TR.end=end;var t=$('#mToday');if(t)t.hidden=end;
    var f=Math.max(0,Math.round(s.scrollLeft/TRSTEP)),l=end?N-1:Math.min(N-1,Math.max(f,Math.round((s.scrollLeft+s.clientWidth)/TRSTEP)-1)),r=$('#mRange');if(r)r.textContent=fmt(f)+' – '+fmt(l)};
  s.scrollLeft=(TR.end===false&&TR.sl!=null)?TR.sl:s.scrollWidth;sync();spike(s);
  s.addEventListener('scroll',function(){if(!raf)raf=requestAnimationFrame(sync)},{passive:true});
  var drag=false,moved=false,sx=0,s0=0;
  s.addEventListener('pointerdown',function(e){if(e.pointerType!=='mouse'||e.button!==0)return;drag=true;moved=false;sx=e.clientX;s0=s.scrollLeft});
  s.addEventListener('pointermove',function(e){if(!drag)return;var d=e.clientX-sx;if(Math.abs(d)>4)moved=true;if(moved){s.classList.add('drag');s.scrollLeft=s0-d}});
  var stop=function(){drag=false;s.classList.remove('drag');setTimeout(function(){moved=false},0)};
  s.addEventListener('pointerup',stop);s.addEventListener('pointerleave',stop);s.addEventListener('pointercancel',stop);
  s.addEventListener('click',function(e){if(moved){e.stopPropagation();e.preventDefault()}},true);
  var dy=$('#mDays');dy.addEventListener('keydown',function(e){var k=e.key,b=document.activeElement;if(!b||b.className!=='md')return;var to=k==='ArrowLeft'?b.previousElementSibling:k==='ArrowRight'?b.nextElementSibling:k==='Home'?dy.firstElementChild:k==='End'?dy.lastElementChild:null;
    if(!to)return;e.preventDefault();b.tabIndex=-1;to.tabIndex=0;to.focus()})}
function traceScroll(dx){var s=$('#mScroll');if(!s)return;var rm=matchMedia('(prefers-reduced-motion: reduce)').matches;s.scrollTo({left:dx==null?s.scrollWidth:s.scrollLeft+dx,behavior:rm?'auto':'smooth'})}
ACT.traceBack=function(){traceScroll(-7*TRSTEP)};
ACT.traceFwd=function(){traceScroll(7*TRSTEP)};
ACT.traceToday=function(){traceScroll(null)};
var HKIND={note:'Topics read',cards:'Flashcards',mcq:'MCQs',pearls:'Pearls',read:'Guidelines and trials'};
function daySheet(d,n,items,err){var dt=new Date(d+'T00:00:00'),h='<div class="dsh"><h2 class="serif" style="margin:0 0 4px">'+esc(dt.toLocaleDateString(undefined,{weekday:'long',day:'numeric',month:'long'}))+'</h2><p class="muted" style="margin:0 0 12px">'+(n?n+' item'+(n===1?'':'s')+' done':'Nothing logged')+'</p>';
  if(err)return h+'<p class="muted">The details could not be loaded.</p></div>';
  if(!items)return h+'<p class="muted">Loading…</p></div>';
  if(!items.length)return h+(n?'<p class="muted">'+(d<HIST_SINCE?'What was done is recorded from 7 Dec 2026 onwards; earlier days keep only the count.':'No details were recorded for this day.')+'</p></div>':'</div>');
  ['note','cards','mcq','pearls','read'].forEach(function(k){var rows=items.filter(function(x){return x.k===k});if(!rows.length)return;
    h+='<span class="eyebrow" style="display:block;margin:16px 0 2px">'+HKIND[k]+'</span><div class="plist">'+rows.map(function(x){var id=String(x.key||'').replace(/^[a-z]+:/,''),meta=k==='note'?(x.at||''):k==='mcq'?(x.c||0)+' of '+x.n+' correct':k==='cards'?x.n+' card'+(x.n===1?'':'s'):k==='pearls'?x.n+' pearl'+(x.n===1?'':'s'):x.n;
      var inner='<span>'+esc(x.t||id)+'</span><span class="mono muted">'+esc(String(meta))+'</span>';
      if(k==='note'&&noteById(id))return '<button class="prow" data-go="topic" data-pid="'+esc(id)+'">'+inner+'</button>';
      if(k==='cards'&&D.decks.some(function(z){return z.id===id}))return '<button class="prow" data-act="studyDeck" data-deck="'+esc(id)+'">'+inner+'</button>';
      return '<div class="prow">'+inner+'</div>'}).join('')+'</div>'});
  return h+'</div>'}
ACT.traceDay=function(b){var d=b.dataset.day,n=PR.activity[d]||0,live=function(){return $('#modal').classList.contains('on')&&TR.day===d};TR.day=d;
  modal(daySheet(d,n,null),[['Close']]);
  flush().then(function(){return api('/api/redefined/history?day='+encodeURIComponent(d))}).then(function(r){if(!live())return;if(!r||!r.items)throw 0;HIS[d]=r.items;$('#modalBody').innerHTML=daySheet(d,n,r.items)}).catch(function(){if(live())$('#modalBody').innerHTML=daySheet(d,n,null,true)})};
AFTER.today=function(){traceInit()};

/* ---------------- Today ---------------- */
VIEWS.today=function(){
  var hr=new Date().getHours(), greet=hr<12?'Good morning':hr<17?'Good afternoon':'Good evening';
  var th=D.features.theory, due=th?totalDue():0, neu=th?totalNew():0;
  var last=PR.last&&PR.last.note&&noteById(PR.last.note), pick=last||suggestNote(), sk=streak();
  var h='<section class="hello"><div class="hello-h"><div><span class="eyebrow">'+esc(new Date().toLocaleDateString(undefined,{weekday:'long',day:'numeric',month:'long'}))+'</span>'+
    '<h1>Today</h1></div><p class="muted">'+(sk?sk+'-day study streak':'No study logged yet today')+'</p></div>'+
    weekTraceHTML()+'</section>';
  h+=digestCardHTML()+abxCardHTML()+ecmoCardHTML();
  if(th){
    h+='<section class="actions">';
    if(pick){var p=PR.notes[pick.id]||{};
      h+='<button class="card act feature" data-go="topic" data-pid="'+esc(pick.id)+'"><span class="eyebrow">'+(last?'Continue reading':'Suggested topic')+'</span>'+pill(pick.system,pick.subtopic)+
        '<h3 class="serif" style="font-size:24px">'+esc(pick.title)+'</h3>'+barHTML(p.p||0,'','max-width:320px')+
        '<div class="foot"><span>'+(p.p?Math.round(p.p)+'% read':readMins(pick)+' min read')+'</span><span class="go">'+(last?'Resume':'Start')+ic('i-arrow')+'</span></div></button>'}
    h+='<button class="card act" data-act="reviewAll"><span class="eyebrow">Flashcards</span><span class="big">'+due+'</span>'+
        '<div class="muted">'+(due?'cards due for review':'nothing due')+(neu?' · '+neu+' new':'')+'</div><div class="foot"><span>Spaced repetition</span><span class="go">'+(due?'Review':'Learn new')+ic('i-arrow')+'</span></div></button>';
    h+='<button class="card act" data-act="daily"><span class="eyebrow">Daily 10 MCQs</span><span class="big">'+Math.min(10,D.mcqs.length)+'</span>'+
        '<div class="muted">'+(D.mcqs.length?mcqAccuracyText():'No MCQs generated yet')+'</div><div class="foot"><span>Tutor mode</span><span class="go">'+(D.mcqs.length?'Start':'Set up')+ic('i-arrow')+'</span></div></button>';
    h+='</section>'}
  h+='<section class="twocol"><div>';
  if(th){h+='<h2 class="sec">Your topic map <a class="link" href="?v=topics" data-go="topics">All topics →</a></h2><div class="spec-map">';
    var sp=specSummary();keysBy(sp.notes).forEach(function(s){
      var read=D.notes.filter(function(n){return n.system===s&&PR.notes[n.id]&&PR.notes[n.id].r}).length;
      h+='<button class="spec" style="--c:'+color(s)+'" data-go="topics" data-pspec="'+esc(s)+'"><span class="hd"><span class="sw"></span>'+esc(s)+'</span><span class="cnt">'+sp.notes[s]+'</span>'+
        '<span class="nums"><span><b>'+sp.notes[s]+'</b> topic'+(sp.notes[s]===1?'':'s')+'</span>'+(sp.cards[s]?'<span><b>'+sp.cards[s]+'</b> cards</span>':'')+(sp.mcq[s]?'<span><b>'+sp.mcq[s]+'</b> MCQs</span>':'')+'</span>'+
        barHTML(read/sp.notes[s]*100,read+' of '+sp.notes[s]+' read')+'</button>'});
    h+='</div>'}
  else h+='<div class="card empty" style="margin-top:40px">Theory topics, flashcards and MCQs are not enabled for this account yet. Ask an admin to enable the <b>theory</b> feature.</div>';
  h+='</div><div>';
  var pod=D.pearl_of_day;
  if(pod)h+='<h2 class="sec">Pearl of the day</h2><div class="card pod">'+pill(pod.system,pod.subtopic&&pod.subtopic!==pod.system?trunc(pod.subtopic,28):'')+'<blockquote>“'+mdi(pod.pearl)+'”</blockquote>'+
      '<div class="muted" style="font-size:13.5px">'+esc(trunc(pod.source_paper,120))+'</div><div style="margin-top:14px"><button class="btn sm" data-go="pearls" data-pmode="quick">'+ic('i-bolt')+'Quick-fire pearls</button></div></div>';
  var gls=D.articles.filter(isGuideline).sort(function(a,b){return (b.date_added||'').localeCompare(a.date_added||'')}).slice(0,5);
  if(gls.length&&D.features.guidelines)h+='<h2 class="sec">Latest guidelines <a class="link" href="?v=topics&kind=guidelines" data-go="topics" data-pkind="guidelines">All →</a></h2><div class="card list">'+gls.map(guidelineRow).join('')+'</div>';
  h+='</div></section>';
  return h};
/* a progress bar is only drawn once there is progress: an empty one reads as a divider */
function barHTML(pct,title,css){return pct>0?'<span class="bar"'+(title?' title="'+esc(title)+'"':'')+(css?' style="'+css+'"':'')+'><i class="b1" style="width:'+pct+'%"></i></span>':''}
function readMins(n){return Math.max(1,Math.round((n.words||800)/220))}
function noteById(id){return D.notes.find(function(n){return n.id===id||n.rel===id})||D.pnotes.find(function(n){return n.id===id})}
function suggestNote(){var un=D.notes.filter(function(n){return !(PR.notes[n.id]&&PR.notes[n.id].r)});var a=un.length?un:D.notes;return a.length?a[Math.floor(Date.now()/864e5)%a.length]:null}
function specSummary(){var o={notes:count(D.notes,'system'),cards:{},mcq:count(D.mcqs.map(function(q){return {system:q.s}}),'system')};D.decks.forEach(function(d){o.cards[d.specialty]=(o.cards[d.specialty]||0)+d.cards.length});return o}
function mcqTotals(){var n=0,c=0;Object.keys(PR.mcq).forEach(function(k){n+=PR.mcq[k].n||0;c+=PR.mcq[k].c||0});return {n:n,c:c}}
function mcqAccuracyText(){var t=mcqTotals();return t.n?Math.round(t.c/t.n*100)+'% correct over '+t.n+' answers':'Mixed questions across your topics'}
ACT.daily=function(){if(!D.mcqs.length){go('mcq');return}startMcq(pickMcqs({spec:'',topic:'',n:10,filter:'unseen'}),'tutor')};

/* ---------------- Topics ---------------- */
/* the part of a long note title before its " — " or ": " subtitle, for tight places */
function shortTitle(t){var x=String(t||'').split(/ — |: /)[0];return x.length>5?x:t}
var TILE_MAX=6;
function sysTile(s,specs,sp){var n=specs[s],ns=D.notes.filter(function(x){return x.system===s}).sort(TSORT.sub),more=ns.length-TILE_MAX;if(more<2)more=0;
  return '<button class="sys names" style="--c:'+color(s)+'" data-go="topics" data-pspec="'+esc(s)+'" aria-label="'+esc(s)+', '+n+' topic'+(n===1?'':'s')+'"><span class="hd"><span class="sw"></span>'+esc(s)+'</span>'+
   '<span class="tnames">'+ns.slice(0,more?TILE_MAX:ns.length).map(function(x){return '<span class="tn">'+ringHTML(x,true)+'<span>'+esc(shortTitle(x.title))+'</span></span>'}).join('')+(more?'<span class="tn more">'+more+' more</span>':'')+'</span>'+
   '<span class="nums">'+(sp.cards[s]?'<span><b>'+sp.cards[s]+'</b> cards</span>':'')+(sp.mcq[s]?'<span><b>'+sp.mcq[s]+'</b> MCQs</span>':'')+'</span></button>'}
function kindSwitch(kind,spec){
  var F=D.features,b=[['theory','Theory',F.theory],['practical','Practical',F.theory],['guidelines','Guidelines',F.guidelines]].filter(function(k){return k[2]}).map(function(k){
    return '<button data-go="topics"'+(k[0]!=='theory'?' data-pkind="'+k[0]+'"':(spec?' data-pspec="'+esc(spec)+'"':''))+' aria-pressed="'+(kind===k[0])+'">'+k[1]+'</button>'}).join('');
  return '<div class="seg kindsw" role="group" aria-label="Topic type">'+b+'</div>'}
/* which Topics tab the address asks for, kept to what the account may open */
function tKind(){var u=new URL(location),k=u.searchParams.get('v')==='topics'?u.searchParams.get('kind'):'',F=D.features;
  if(F.guidelines&&(k==='guidelines'||!F.theory))return 'guidelines';
  return k==='practical'?'practical':'theory'}
/* Practical topics: tile = bundle system, sub-tile = one bundle page (portal/practical.py). Content only: no cards/MCQs/pearls. */
function pTiles(){return (D.practical&&D.practical.tiles)||[]}
function pRead(t){return t.topics.filter(function(x){return PR.notes[x.id]&&PR.notes[x.id].r}).length}
function pTile(){var u=new URL(location),n=u.searchParams.get('spec')||'';return pTiles().filter(function(t){return t.title===n})[0]||null}
function pRowHTML(n){return '<button class="trow pr" data-go="topic" data-pid="'+esc(n.id)+'">'+ringHTML(n,true)+'<span class="tbody"><span class="tt" title="'+esc(n.title)+'">'+esc(n.title)+'</span></span><span class="n">'+readMins(n)+' min</span></button>'}
/* instrument drawing for a tile (portal_static/practical-art.js); unknown titles get the neutral tray */
function artHTML(t){var A=window.PRACTICAL_ART||{},d=Object.prototype.hasOwnProperty.call(A,t)?A[t]:A._;return d?'<span class="art" aria-hidden="true"><svg viewBox="0 0 120 90" focusable="false">'+d+'</svg></span>':''}
function pLanding(){
  var ts=pTiles();
  return kindSwitch('practical')+(ts.length?'<div class="toolbar"><label class="input">'+ic('i-search')+'<input id="tq" placeholder="Search practical topics" value="'+esc(S.topics.q)+'" aria-label="Search practical topics"></label></div>'+
   '<div class="sysgrid draw" id="tsys"'+(norm(S.topics.q)?' hidden':'')+'>'+ts.map(function(t){var n=t.topics.length,read=pRead(t);
     return '<button class="sys" style="--c:'+color(t.title)+'" data-go="topics" data-pkind="practical" data-pspec="'+esc(t.title)+'">'+artHTML(t.title)+'<span class="hd">'+esc(t.title)+'</span>'+
      '<span class="nums"><span><b>'+n+'</b> topic'+(n===1?'':'s')+'</span>'+(read?'<span><b>'+read+'</b> read</span>':'')+'</span>'+barHTML(read/n*100,read+' of '+n+' read')+'</button>'}).join('')+'</div><p class="count-line" id="tcount"></p><div id="tlist"></div>':
   '<div class="card empty kindempty">'+ic('i-clock')+'<h2>No practical topics yet</h2><p>Instruments and bedside skills will appear here.</p></div>')}
function pTilePage(t){
  var rows=t.topics.map(function(x){return noteById(x.id)}).filter(Boolean),read=pRead(t);
  return kindSwitch('practical')+'<div class="crumbs"><button data-go="topics" data-pkind="practical">Practical</button>›<span>'+esc(t.title)+'</span></div><h1 class="pt">'+esc(t.title)+'</h1><p class="psub">'+rows.length+' topic'+(rows.length===1?'':'s')+' · '+read+' read.</p>'+
   '<div class="card list">'+rows.map(pRowHTML).join('')+'</div>'}
function pList(){
  var q=norm(S.topics.q),el=$('#tlist'),ts=$('#tsys');if(!el)return;if(ts)ts.hidden=!!q;
  if(!q){el.innerHTML='';$('#tcount').textContent='';return}
  var rows=D.pnotes.filter(function(n){return q.split(' ').every(function(w){return norm(n.title+' '+n.system).indexOf(w)>-1})});
  $('#tcount').textContent=rows.length+' topic'+(rows.length===1?'':'s');
  el.innerHTML=rows.length?'<div class="card list">'+rows.map(function(n){return pRowHTML(n).replace('</span></span><span class="n">','</span><span class="mm"><span class="s">'+esc(n.system)+'</span></span></span><span class="n">')}).join('')+'</div>':'<div class="card empty">No topics match.</div>'}
VIEWS.topics=function(){
  var T=S.topics;S.params={};
  var kind=tKind();
  if(kind==='guidelines'){T.spec='';var gs=gSpec();return gs?gSpecPage(gs):gLanding()}
  if(kind==='practical'){T.spec='';var pt=pTile();return pt?pTilePage(pt):pLanding()}
  if(!T.view){try{T.view=localStorage.getItem('hc2-tview')}catch(e){}if(['list','outline','tiles'].indexOf(T.view)<0)T.view='list';T.status='all';T.sort='sub';T.open={}}
  var specs=count(D.notes,'system'),u=new URL(location);T.spec=u.searchParams.get('v')==='topics'?(u.searchParams.get('spec')||''):'';if(T.spec&&!specs[T.spec])T.spec='';
  if(!T.spec){var sp=specSummary();
    return kindSwitch(kind)+
     '<div class="toolbar"><label class="input">'+ic('i-search')+'<input id="tq" placeholder="Search all topics" value="'+esc(T.q)+'" aria-label="Search topics"></label></div>'+
     '<div class="sysgrid notes" id="tsys"'+(norm(T.q)?' hidden':'')+'>'+keysBy(specs).map(function(s){return sysTile(s,specs,sp)}).join('')+'</div><p class="count-line" id="tcount"></p><div id="tlist"></div>'}
  var base=D.notes.filter(function(n){return n.system===T.spec}),sc={all:base.length,new:0,prog:0,read:0};
  base.forEach(function(n){sc[tstat(n)]++});
  var views=[['list','i-list','List'],['outline','i-outline','Outline'],['tiles','i-grid','Tiles']],stats=[['all','All'],['new','Unread'],['prog','In progress'],['read','Read']];
  var extra=T.view==='list'?'<span class="push not-m"><label class="muted" for="tsort" style="font-size:13px">Sort</label><select class="sel" id="tsort"><option value="sub">Subtopic</option><option value="az">A–Z</option><option value="short">Shortest first</option><option value="long">Longest first</option></select></span>':
    T.view==='outline'?'<span class="push"><button class="btn sm" data-act="tExpand">Expand all</button><button class="btn sm" data-act="tCollapse">Collapse all</button></span>':'';
  return kindSwitch(kind,T.spec)+'<div class="crumbs"><button data-go="topics">Topics</button>›<span>'+esc(T.spec)+'</span></div><h1 class="pt">'+esc(T.spec)+'</h1><p class="psub not-m">'+base.length+' topic'+(base.length===1?'':'s')+' · '+sc.read+' read. Choose a layout and start reading.</p>'+
    '<div class="topics"><nav class="tree" aria-label="Specialties"><div class="rail-label" style="padding-top:0">Specialty</div>'+
    '<button data-go="topics" aria-pressed="false">‹ All specialties<span class="c">'+D.notes.length+'</span></button>'+
    keysBy(specs).map(function(s){return '<button data-go="topics" data-pspec="'+esc(s)+'" aria-pressed="'+(T.spec===s)+'"><span class="dot" style="--c:'+color(s)+'"></span>'+esc(s)+'<span class="c">'+specs[s]+'</span></button>'}).join('')+
    '</nav><div><div class="toolbar"><label class="input">'+ic('i-search')+'<input id="tq" placeholder="Search in '+esc(T.spec)+'" value="'+esc(T.q)+'" aria-label="Search topics"></label>'+
    '<div class="m2"><select class="sel" id="tspecm" aria-label="Specialty"><option value="">All specialties</option>'+keysBy(specs).map(function(s){return '<option value="'+esc(s)+'"'+(T.spec===s?' selected':'')+'>'+esc(s)+' ('+specs[s]+')</option>'}).join('')+'</select><select class="sel" id="tstm" aria-label="Reading status">'+stats.map(function(x){return '<option value="'+x[0]+'"'+(T.status===x[0]?' selected':'')+'>'+x[1]+' ('+sc[x[0]]+')</option>'}).join('')+'</select></div>'+
    '<div class="seg" role="group" aria-label="Layout">'+views.map(function(v){return '<button data-tvw="'+v[0]+'" aria-pressed="'+(T.view===v[0])+'">'+ic(v[1])+v[2]+'</button>'}).join('')+'</div></div>'+
    '<div class="tbar2"><div class="chips not-m" role="group" aria-label="Reading status">'+stats.map(function(x){return '<button class="chip" data-tst="'+x[0]+'" aria-pressed="'+(T.status===x[0])+'">'+x[1]+' <span class="mono" style="opacity:.6;font-size:12px">'+sc[x[0]]+'</span></button>'}).join('')+'</div>'+extra+'</div>'+
    '<p class="count-line" id="tcount"></p><div id="tlist"></div></div></div>'};
AFTER.topics=function(){var T=S.topics;
  var k=tKind();if(k!=='theory'){var list=k==='guidelines'?gList:pList,kq=$('#tq');if(kq){kq.addEventListener('input',function(e){T.q=e.target.value;list()});list()}return}
  var sm=$('#tspecm');if(sm)sm.onchange=function(){go('topics',sm.value?{spec:sm.value}:null)};
  var st=$('#tstm');if(st)st.onchange=function(){T.status=st.value;render()};
  $$('[data-tvw]').forEach(function(b){b.onclick=function(){T.view=b.dataset.tvw;try{localStorage.setItem('hc2-tview',T.view)}catch(e){}render()}});
  $$('[data-tst]').forEach(function(b){b.onclick=function(){T.status=b.dataset.tst;render()}});
  var so=$('#tsort');if(so){so.value=T.sort;so.onchange=function(){T.sort=so.value;tlist()}}
  var tq=$('#tq');if(!tq)return;tq.addEventListener('input',function(e){T.q=e.target.value;tlist()});tlist()};
ACT.tExpand=function(){$$('details.og').forEach(function(d){d.open=true})};
ACT.tCollapse=function(){$$('details.og').forEach(function(d){d.open=false})};
function tstat(n){var p=PR.notes[n.id]||{};return p.r?'read':(p.p>0?'prog':'new')}
function topicBadges(n){var b='',dk=decksFor(n),mq=mcqsFor(n);
  if(dk.length)b+='<span class="tag acc">'+dk.reduce(function(a,d){return a+d.cards.length},0)+' cards</span>';
  if(mq.length)b+='<span class="tag info">'+mq.length+' MCQs</span>';
  b+='<span class="tag neu">'+readMins(n)+' min</span>';return b}
function ringHTML(n,sm){var p=PR.notes[n.id]||{},c=sm?' sm':'',z=sm?12:16;
  if(p.r)return '<span class="ringwrap" title="Read" data-ring="'+esc(n.id)+'" data-v="100"><span class="ring done'+c+'"></span>'+ic('i-check','position:absolute;width:'+z+'px;height:'+z+'px;color:var(--accent-ink)')+'</span>';
  return '<span class="ring'+c+'" data-ring="'+esc(n.id)+'" data-v="'+Math.min(99,Math.round(p.p||0))+'" style="--p:'+Math.round(p.p||0)+'" title="'+Math.round(p.p||0)+'% read"></span>'}
var TSORT={sub:function(a,b){return a.system.localeCompare(b.system)||a.subtopic.localeCompare(b.subtopic)||a.title.localeCompare(b.title)},
  az:function(a,b){return a.title.localeCompare(b.title)},short:function(a,b){return (a.words||0)-(b.words||0)},long:function(a,b){return (b.words||0)-(a.words||0)}};
function trowHTML(n,sub,tip){var dk=decksFor(n),mq=mcqsFor(n),cards=dk.reduce(function(a,d){return a+d.cards.length},0);
  return '<button class="trow" data-go="topic" data-pid="'+esc(n.id)+'">'+ringHTML(n,true)+
    '<span class="tbody"><span class="tt" title="'+esc(n.title)+'">'+esc(n.title)+'</span><span class="mm">'+(sub?'<span class="s">'+esc(sub)+'</span>':'')+'<span class="c">'+(sub?' · ':'')+(cards?cards+' cards · ':'')+(mq.length?mq.length+' MCQs · ':'')+readMins(n)+' min</span></span></span>'+
    '<span class="sub"'+(tip?' title="'+esc(tip)+'"':'')+'>'+(sub?'<span class="dot" style="--c:'+color(n.system)+'"></span><span class="t">'+esc(sub)+'</span>':'')+'</span>'+
    '<span class="n">'+(cards?cards+' cards':'–')+'</span><span class="n">'+(mq.length?mq.length+' MCQs':'–')+'</span><span class="n">'+readMins(n)+' min</span></button>'}
function tlist(){
  var T=S.topics,q=norm(T.q),el=$('#tlist'),land=!T.spec;
  if(land){var ts=$('#tsys');if(ts)ts.hidden=!!q;if(!q){el.innerHTML='';$('#tcount').textContent='';return}}
  var view=land?'list':T.view,rows=D.notes.filter(function(n){return (!T.spec||n.system===T.spec)&&(land||T.status==='all'||tstat(n)===T.status)&&(!q||q.split(' ').every(function(w){return norm(n.title+' '+n.subtopic+' '+n.system).indexOf(w)>-1}))});
  $('#tcount').textContent=rows.length+' topic'+(rows.length===1?'':'s');
  if(!rows.length){el.innerHTML='<div class="card empty">No topics match.</div>';return}
  var html='';
  if(view==='list'){
    html='<div class="card list">'+rows.slice().sort(TSORT[T.sort]||TSORT.sub).map(function(n){return trowHTML(n,n.subtopic,n.system+' · '+n.subtopic)}).join('')+'</div>'}
  else if(view==='outline'){
    var by={};rows.forEach(function(n){var k=T.spec?n.subtopic:n.system;(by[k]=by[k]||[]).push(n)});
    var force=!!(T.spec||q),ln=PR.last&&PR.last.note;
    html=Object.keys(by).sort().map(function(k){var ns=by[k].sort(TSORT.az),def=force||ns.some(function(n){return n.id===ln}),open=T.open[k]!==undefined?T.open[k]:def,read=ns.filter(function(n){return tstat(n)==='read'}).length;
      return '<details class="og" data-og="'+esc(k)+'" data-def="'+(def?1:0)+'"'+(open?' open':'')+'><summary><svg class="i chev" aria-hidden="true"><use href="#i-right"/></svg>'+(T.spec?'':'<span class="dot" style="--c:'+color(k)+'"></span>')+esc(k)+'<span class="n">'+read+' / '+ns.length+' read</span></summary>'+
        ns.map(function(n){return trowHTML(n,'')}).join('')+'</details>'}).join('')}
  else{
    var groups={};rows.forEach(function(n){var k=(T.spec?'':n.system+' › ')+n.subtopic;(groups[k]=groups[k]||[]).push(n)});
    html=Object.keys(groups).sort().map(function(k){var ns=groups[k];
      return '<section class="tgroup"><h3>'+(T.spec?'':'<span class="dot" style="--c:'+color(ns[0].system)+'"></span>')+esc(k)+'<span class="ln"></span><span class="mono muted" style="font-size:12px">'+ns.length+'</span></h3><div class="tcards">'+
        ns.map(function(n){return '<button class="tcard" data-go="topic" data-pid="'+esc(n.id)+'">'+ringHTML(n)+'<span><span class="tt">'+esc(n.title)+'</span><span class="tm">'+topicBadges(n)+'</span></span></button>'}).join('')+'</div></section>'}).join('')}
  el.innerHTML=html;
  $$('details.og',el).forEach(function(d){d.addEventListener('toggle',function(){var k=d.dataset.og,def=d.dataset.def==='1';if(d.open===def)delete T.open[k];else T.open[k]=d.open})})}
function decksFor(n){if(n.kind==='practical')return [];var st=norm(n.subtopic),tt=norm(n.title);return D.decks.filter(function(d){if(d.specialty!==n.system)return false;var dt=norm(d.title);
  return dt===st||(st&&st.indexOf(dt)>-1)||(st&&dt.indexOf(st)>-1)||(d.subtopics||[]).some(function(s){return norm(s)===st})||tt.indexOf(dt)>-1})}
function mcqsFor(n){if(n.kind==='practical')return [];return D.mcqs.filter(function(q){return q.src===n.rel||(q.s===n.system&&q.t===n.subtopic)})}

/* ---------------- Interactive HTML topics: sandboxed auto-height frame ---------------- */
/* The topic's own HTML runs in <iframe sandbox="allow-scripts ..."> WITHOUT allow-same-origin, so its script cannot reach
   portal cookies, storage or the API. hcBridge is injected into its srcdoc and talks to the portal through postMessage only. */
function hcBridge(tok){
  var d=document,de=d.documentElement,last=0,sent='',P=parent;
  function post(m){m.hc=tok;try{P.postMessage(m,'*')}catch(e){}}
  function ids(){var hs=Array.prototype.slice.call(d.querySelectorAll('h2,h3'));hs.forEach(function(h,i){if(!h.id)h.id='hcs'+i});return hs}
  function measure(){var hs=ids(),h=Math.ceil(de.getBoundingClientRect().height),ys=hs.map(function(e){return Math.round(e.getBoundingClientRect().top+(window.pageYOffset||0))}),k=h+'|'+ys.join(',');
    if(k!==sent){sent=k;post({t:'h',h:h,ys:ys})}}
  function sendToc(){post({t:'toc',items:ids().map(function(e){return {id:e.id,l:e.tagName==='H2'?2:3,x:(e.textContent||'').replace(/\s+/g,' ').trim().slice(0,90)}})})}
  var xs=d.createElement('style');xs.textContent='.hc-xrow{display:flex;justify-content:flex-end;margin:4px 0 8px}.hc-xrow[hidden]{display:none}.hc-x{display:inline-flex;align-items:center;gap:6px;min-height:40px;padding:0 12px;border:1px solid var(--line,#ccd3da);border-radius:10px;background:var(--card,#fff);color:var(--teal,#0d6e6e);font:600 13px/1 inherit;font-family:inherit;cursor:pointer}.hc-x:hover{background:var(--teal-l,#e3f3f2)}.hc-x:focus-visible{outline:2px solid var(--teal,#0d6e6e);outline-offset:2px}.hc-x svg{width:16px;height:16px}@media print{.hc-xrow{display:none}}.fig .hc-xrow{margin:0 0 6px}.figsvg{cursor:zoom-in}';(d.head||de).appendChild(xs);
  var tbls=[];
  function wire(){tbls=Array.prototype.slice.call(d.querySelectorAll('table'));tbls.forEach(function(t,i){if(t.hasAttribute('data-noexpand')||t._hcx)return;var host=t.closest('.tw')||t,row=d.createElement('div');row.className='hc-xrow';row.hidden=true;
      row.innerHTML='<button type="button" class="hc-x" aria-label="Expand table to full screen"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/></svg>Expand</button>';
      row.firstChild.addEventListener('click',function(e){e.stopPropagation();post({t:'tbl',i:tbls.indexOf(t)})});host.insertAdjacentElement('afterend',row);t._hcx=row})}
  function wireFigs(){Array.prototype.slice.call(d.querySelectorAll('figure.fig')).forEach(function(f,i){if(f._hcf)return;f._hcf=1;var row=d.createElement('div');row.className='hc-xrow';
      row.innerHTML='<button type="button" class="hc-x" aria-label="View figure full screen"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/></svg>Full screen</button>';
      var open=function(e){e.stopPropagation();post({t:'fig',i:Array.prototype.indexOf.call(d.querySelectorAll('figure.fig'),f)})};
      row.firstChild.addEventListener('click',open);var sv=f.querySelector('.figsvg');if(sv)sv.addEventListener('click',open);f.insertBefore(row,f.firstChild)})}
  function showX(){tbls.forEach(function(t){var r=t._hcx;if(!r)return;var host=t.closest('.tw')||t,cols=0;Array.prototype.forEach.call(t.rows,function(tr){cols=Math.max(cols,tr.cells.length)});
      r.hidden=!(cols>=4||host.scrollWidth>host.clientWidth+2||t.scrollWidth>host.clientWidth+2)})}
  function fit(){showX();measure();last=Date.now()}
  d.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;var h=a.getAttribute('href')||'';
    if(h.charAt(0)==='#'){e.preventDefault();var t=h.length>1?d.getElementById(h.slice(1)):null;post({t:'a',y:t?Math.round(t.getBoundingClientRect().top+(window.pageYOffset||0)):0})}
    else if(/^https?:/i.test(h)){a.target='_blank';a.rel='noopener noreferrer'}});
  addEventListener('message',function(e){var m=e.data;if(m&&typeof m.hcNav==='boolean'){if(m.hcNav)de.removeAttribute('data-nonav');else de.setAttribute('data-nonav','');fit()}if(m&&(m.hcTheme==='dark'||m.hcTheme==='light')){de.setAttribute('data-theme',m.hcTheme);fit()}});
  function start(){wire();wireFigs();sendToc();fit();post({t:'ready'});if(window.ResizeObserver){var ro=new ResizeObserver(fit);ro.observe(de);ro.observe(d.body)}
    d.addEventListener('toggle',function(){setTimeout(fit,0)},true);d.addEventListener('click',function(){setTimeout(fit,60)});setInterval(function(){if(Date.now()-last>900)fit()},1200)}
  if(d.readyState==='complete')start();else addEventListener('load',start)}
var HF={tok:'',el:null,ys:[],items:[],html:'',attrs:''};
var NOTE_FONTS='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Next:wght@400;500;600&family=Atkinson+Hyperlegible+Mono:wght@400;500&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap">';
/* the portal's own section list is beside the note on wide screens; below that the note shows its chip row (data-nonav off) */
var TOCMQ=matchMedia('(min-width:1241px)');
function postFrameNav(){if(HF.el&&HF.attrs&&HF.el.contentWindow)try{HF.el.contentWindow.postMessage({hcNav:!TOCMQ.matches},'*')}catch(e){}}
if(TOCMQ.addEventListener)TOCMQ.addEventListener('change',postFrameNav);
/* subtitle and chips of the note's own header move into the portal header; only text and simple inline tags are kept */
function inlineSafe(el){var o='';Array.prototype.forEach.call(el.childNodes,function(c){if(c.nodeType===3)o+=esc(c.nodeValue);else if(c.nodeType===1){var t=c.tagName.toLowerCase(),x=inlineSafe(c);o+=/^(sub|sup|b|strong|em|i)$/.test(t)?'<'+t+'>'+x+'</'+t+'>':x}});return o}
function noteHero(html){var doc,box=$('#noteLede');if(!box)return;try{doc=new DOMParser().parseFromString(html,'text/html')}catch(e){return}
  var p=doc.querySelector('header.hero p'),cs=Array.prototype.slice.call(doc.querySelectorAll('header.hero .chips span'));
  box.innerHTML=(p&&p.textContent.trim()?'<p class="lede">'+inlineSafe(p)+'</p>':'')+(cs.length?'<p class="facts">'+cs.map(function(c){return '<span>'+inlineSafe(c)+'</span>'}).join('')+'</p>':'')}
function mountHtmlTopic(el,html,title){
  var th=document.documentElement.dataset.theme==='dark'?'dark':'light',tok='hc'+Math.random().toString(36).slice(2),
  doc=String(html||''),paged=doc.indexOf('/*hcm-page:3*/')>-1,attrs=paged?' data-portal=""':'',
  inject='<script>('+hcBridge.toString()+')('+JSON.stringify(tok)+')<\/script>'+(paged?NOTE_FONTS:'');
  doc=/<html[^>]*>/i.test(doc)?doc.replace(/<html([^>]*)>/i,function(m,a){return '<html'+a.replace(/\sdata-(theme|embedded)(=("[^"]*"|'[^']*'|\S+))?/gi,'')+' data-theme="'+th+'" data-embedded=""'+attrs+(paged&&TOCMQ.matches?' data-nonav=""':'')+'>'}):'<html data-theme="'+th+'" data-embedded=""><head></head><body>'+doc+'</body></html>';
  doc=/<head[^>]*>/i.test(doc)?doc.replace(/<head[^>]*>/i,function(m){return m+inject}):doc.replace(/<html[^>]*>/i,function(m){return m+'<head>'+inject+'</head>'});
  var f=document.createElement('iframe');f.className='htmlframe';f.id='htmlFrame';f.title=title||'Topic';f.setAttribute('sandbox','allow-scripts allow-popups allow-popups-to-escape-sandbox');f.setAttribute('referrerpolicy','no-referrer');
  f.style.height=Math.round(Math.max(420,innerHeight*.8))+'px';HF={tok:tok,el:f,ys:[],items:[],html:String(html||''),attrs:attrs};el.classList.toggle('paged',paged);if(paged)noteHero(HF.html);el.innerHTML='';el.appendChild(f);f.srcdoc=doc}
function frameTop(){return HF.el?HF.el.getBoundingClientRect().top:0}
function scrollToFrameY(y){scrollTo({top:Math.max(0,scrollY+frameTop()+y-84),behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'})}
function postFrameTheme(){if(HF.el&&HF.el.contentWindow)try{HF.el.contentWindow.postMessage({hcTheme:document.documentElement.dataset.theme==='dark'?'dark':'light'},'*')}catch(e){}}
function buildFrameToc(items){var toc=$('#toc');if(!toc)return;if(!items||items.length<3){toc.innerHTML='';return}
  toc.innerHTML='<div class="eyebrow" style="margin-bottom:10px">On this page</div>'+items.map(function(it,i){return '<a href="#'+esc(it.id)+'" class="h'+it.l+'" data-toc="'+esc(it.id)+'" data-i="'+i+'">'+esc(trunc(it.x,60))+'</a>'}).join('');
  $$('a',toc).forEach(function(a){a.onclick=function(e){e.preventDefault();var y=HF.ys[+a.dataset.i];if(y!=null)scrollToFrameY(y)}})}
window.addEventListener('message',function(e){var m=e.data;if(!HF.el||e.source!==HF.el.contentWindow||!m||m.hc!==HF.tok)return;
  if(m.t==='h'){var h=+m.h;if(h>=100&&h<=300000)HF.el.style.height=h+'px';HF.ys=Array.isArray(m.ys)?m.ys.map(Number):HF.ys;applyPend();onScrollRead()}
  else if(m.t==='toc'){HF.items=(Array.isArray(m.items)?m.items:[]).slice(0,200).map(function(i){return {id:String(i.id||'').slice(0,80),l:+i.l===3?3:2,x:String(i.x||'')}});buildFrameToc(HF.items)}
  else if(m.t==='a'){scrollToFrameY(+m.y||0)}
  else if(m.t==='ready'){postFrameTheme();postFrameNav()}
  else if(m.t==='tbl'&&Number.isInteger(m.i)&&m.i>=0&&m.i<2000){openTableView(m.i)}
  else if(m.t==='fig'&&Number.isInteger(m.i)&&m.i>=0&&m.i<64){openFigView(m.i)}});
/* Full-screen table viewer: drawn by the portal (the topic frame is page-tall). Table + page styles are re-parsed from the topic HTML
   (DOMParser, no scripts) and shown in <iframe sandbox="">. Landscape: orientation lock when allowed, else rotate the overlay 90deg. */
var TV={open:false,el:null,opener:null,rot:false,scroll:0,noRot:false};
function tvLayout(){if(!TV.el)return;var rot=!TV.noRot&&innerHeight>innerWidth&&innerWidth<900&&matchMedia('(pointer: coarse)').matches;TV.rot=rot;TV.el.classList.toggle('rot',rot)}
function tvCss(doc){return Array.prototype.map.call(doc.querySelectorAll('style'),function(x){return x.textContent}).join('\n').replace(/<\/style/gi,'<\\/style')}
function tvHead(css,extra){var th=document.documentElement.dataset.theme==='dark'?'dark':'light';
  return '<!DOCTYPE html><html data-theme="'+th+'" data-embedded=""'+HF.attrs+'><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'+(HF.attrs?NOTE_FONTS:'')+'<style>'+css+'</style><style>html,body{margin:0;height:100%}body{padding:10px;background:var(--bg,#fff);color:var(--ink,#111)}'+extra+'</style></head><body>'}
function openTableView(i){if(TV.open||!HF.html)return;var doc;try{doc=new DOMParser().parseFromString(HF.html,'text/html')}catch(e){return}
  var tb=doc.querySelectorAll('table')[i];if(!tb)return;var host=tb.closest('.tw')||tb;
  tvShow(tvHead(tvCss(doc),'.hc-v{overflow:auto;max-height:calc(100vh - 20px);border:1px solid var(--line,#ccc);border-radius:10px;background:var(--card,#fff)}.hc-v .tw{overflow:visible!important;border:0!important;margin:0!important;border-radius:0!important}.hc-v table{min-width:0!important;width:100%}')+'<div class="hc-v">'+host.outerHTML+'</div></body></html>','Table, full screen','Table','Close table view')}
/* Figures (::: figure): the same full-screen viewer; the svg fills the screen (meet) and the caption sits under it. */
function openFigView(i){if(TV.open||!HF.html)return;var doc;try{doc=new DOMParser().parseFromString(HF.html,'text/html')}catch(e){return}
  var fg=doc.querySelectorAll('figure.fig')[i];if(!fg)return;
  var vb=((fg.querySelector('svg')||{getAttribute:function(){return ''}}).getAttribute('viewBox')||'').split(/[ ,]+/).map(Number),wide=vb.length===4&&vb[2]/vb[3]>=1.2;
  tvShow(tvHead(tvCss(doc),'.hc-f{overflow:auto;max-height:calc(100vh - 20px)}.hc-f .fig{max-width:none;margin:0;border:0;padding:0;background:none}.hc-f .figsvg svg{width:100%;height:auto;max-height:calc(100vh - 84px)}.hc-f figcaption{font-size:14px}')+'<div class="hc-f">'+fg.outerHTML+'</div></body></html>','Figure, full screen','Figure','Close figure view',!wide)}
function tvShow(src,label,title,closeLabel,noRot){
  TV.noRot=!!noRot;TV.opener=document.activeElement;TV.scroll=scrollY;
  var ov=document.createElement('div');ov.className='tblv';ov.id='tblView';ov.setAttribute('role','dialog');ov.setAttribute('aria-modal','true');ov.setAttribute('aria-label',label);
  ov.innerHTML='<iframe class="tblf" sandbox="" title="'+title+'"></iframe><button class="tblx" type="button" aria-label="'+closeLabel+'">'+ic('i-x')+'</button>';
  document.body.appendChild(ov);ov.firstChild.srcdoc=src;TV.el=ov;TV.open=true;document.documentElement.style.overflow='hidden';tvLayout();
  ov.querySelector('.tblx').onclick=function(){closeTableView()};ov.querySelector('.tblx').focus();
  layerOn('table',closeTableView);
  if(!TV.noRot&&matchMedia('(pointer: coarse)').matches&&innerHeight>innerWidth){var go=function(){try{var p=screen.orientation&&screen.orientation.lock&&screen.orientation.lock('landscape');if(p&&p.catch)p.catch(function(){})}catch(e){}};
    try{var de=document.documentElement,r=de.requestFullscreen&&de.requestFullscreen();if(r&&r.then)r.then(go,go);else go()}catch(e){go()}}}
function closeTableView(){if(!TV.open)return;TV.open=false;if(TV.el){TV.el.remove();TV.el=null}document.documentElement.style.overflow='';
  try{if(screen.orientation&&screen.orientation.unlock)screen.orientation.unlock()}catch(e){}
  try{if(document.fullscreenElement&&document.exitFullscreen)document.exitFullscreen()}catch(e){}
  layerOff('table');
  scrollTo(0,TV.scroll);if(TV.opener&&TV.opener.focus)try{TV.opener.focus()}catch(e){}TV.opener=null}
window.addEventListener('resize',tvLayout);window.addEventListener('orientationchange',function(){setTimeout(tvLayout,60)});

/* ---------------- Topic hub ---------------- */
VIEWS.topic=function(){
  var n=noteById((S.params||{}).id);if(!n)return '<div class="card empty">Topic not found. <a href="?v=topics" data-go="topics">Back to topics</a></div>';
  S.topic={note:n,maxP:(PR.notes[n.id]||{}).p||0};setLast({note:n.id,at:new Date().toISOString()});
  var ref='note:'+n.id,on=!!BM.items[ref],dk=decksFor(n),mq=mcqsFor(n),done=(PR.notes[n.id]||{}).r;
  var prac=n.kind==='practical',tile=prac?pTiles().filter(function(t){return t.title===n.system})[0]:null;
  var crumbs=prac?'<div class="crumbs"><button data-go="topics" data-pkind="practical">Practical</button>›<button data-go="topics" data-pkind="practical" data-pspec="'+esc(n.system)+'">'+esc(n.system)+'</button></div>':
    '<div class="crumbs"><button data-go="topics">Topics</button>›<button data-go="topics" data-pspec="'+esc(n.system)+'">'+esc(n.system)+'</button>›<span>'+esc(n.subtopic)+'</span></div>';
  return crumbs+
   '<div class="hub"><nav class="toc" id="toc" aria-label="On this page"></nav><article><header class="hub-head"><h1>'+esc(n.title)+'</h1><div id="noteLede"></div>'+
   '<div class="hub-meta">'+pill(n.system,prac?'':n.subtopic)+'<span>'+ic('i-clock')+readMins(n)+' min read</span><span id="pctTxt">'+Math.round(S.topic.maxP)+'% read</span></div>'+
   '<div class="hub-actions"><button class="btn'+(done?' saved':' primary')+'" data-act="markRead">'+ic('i-check')+(done?'Read':'Mark as read')+'</button>'+
   '<button class="btn'+(on?' saved':'')+'" data-bm="'+esc(ref)+'" data-meta="'+esc(JSON.stringify({kind:'note',title:n.title,system:n.system,type:prac?'Practical':'Theory',locator:{note:n.id}}))+'">'+ic(on?'i-bmf':'i-bm')+(on?'Saved':'Save')+'</button>'+
   (n.fmt==='html'?'':'<button class="btn" data-act="fs" data-d="-1" aria-label="Smaller text">A−</button><button class="btn" data-act="fs" data-d="1" aria-label="Larger text">A+</button>')+
   (D.features.print_notes&&!prac?'<a class="btn" href="/export/print?kind=note&file_name='+encodeURIComponent(n.id)+'&title='+encodeURIComponent(n.title)+'" target="_blank" rel="noopener">'+ic('i-print')+'Print</a>':'')+
   (dk.length||mq.length?'<span class="study">'+dk.map(function(d){var st=deckStats(d);return '<button class="btn" data-act="studyDeck" data-deck="'+esc(d.id)+'" title="'+esc(d.title)+'">'+ic('i-cards')+(dk.length>1?esc(trunc(d.title,32))+' · ':'')+d.cards.length+' flashcard'+(d.cards.length===1?'':'s')+(st.due?' · '+st.due+' due':'')+'</button>'}).join('')+
   (mq.length?'<button class="btn" data-act="topicMcq">'+ic('i-quiz')+mq.length+' MCQ'+(mq.length===1?'':'s')+'</button>':'')+'</span>':'')+'</div></header>'+
   '<div class="prose'+(n.fmt==='html'?' htmlnote':'')+'" id="noteBody"><div class="empty">Loading…</div></div>'+
   (prac?'<section class="hub-after one" aria-label="More in this tile"><div><h2>More in '+esc(n.system)+'</h2><div class="card list">'+((tile&&tile.topics)||[]).map(function(x){var m=noteById(x.id);return m?pRowHTML(m).replace('class="trow pr"','class="trow pr'+(m.id===n.id?' on':'')+'"'):''}).join('')+'</div></div></section>':
   '<section class="hub-after" aria-label="Pearls and related content"><div id="tPearls"><h2>Pearls</h2><p class="muted">Loading…</p></div><div id="tRel"><h2>Related</h2><p class="muted">Loading…</p></div></section>')+'</article></div>'};
AFTER.topic=function(){
  if(!S.topic||!$('#noteBody'))return;var n=S.topic.note;
  grab(noteURL(n.id)).then(function(d){
    var el=$('#noteBody');if(!el||!S.topic||S.topic.note!==n)return;if(!d||d.error||d.detail)throw new Error('note');
    if(d.fmt==='html'&&d.html){mountHtmlTopic(el,d.html,n.title);return}
    HF.el=null;var body=String(d.md||'').replace(/^\s*(<img[^\n]*\n)?\s*#\s+.*\n/,'').replace(/\[\^[\w.-]+\](?!:)/g,'');el.innerHTML=md(body);mathify(el);buildToc(el);PEND!=null&&applyPend();onScrollRead()})
  .catch(function(){var el=$('#noteBody');if(el&&S.topic&&S.topic.note===n)el.innerHTML='<div class="card empty" role="alert">This page did not load. <button class="btn sm" data-act="again">Try again</button></div>'});
  if(n.kind==='practical')return;
  var pearlBox=function(rows,lbl){var el=$('#tPearls');if(!el)return;el.innerHTML='<h2>Pearls'+(lbl?' · '+esc(lbl):'')+'</h2>'+(rows.length?rows.map(function(p){return '<div class="mini-pearl">'+mdi(trunc(p.pearl,220))+'</div>'}).join('')+
      '<div style="margin-top:16px"><button class="btn sm" data-go="pearls" data-pmode="quick" data-psystem="'+esc(n.system)+'">'+ic('i-bolt')+'Quick-fire '+esc(n.system)+'</button></div>':'<p class="muted">No pearls yet.</p>')};
  if(D.features.pearls)grab('/api/redefined/pearls?system='+encodeURIComponent(n.system)+'&subtopic='+encodeURIComponent(n.subtopic)+'&limit=5').then(function(r){
    if((r.pearls||[]).length)pearlBox(r.pearls,'');else api('/api/redefined/pearls?system='+encodeURIComponent(n.system)+'&limit=4&shuffle='+(new Date().getDate()+1)).then(function(r2){pearlBox(r2.pearls||[],n.system)})});
  else{var tp=$('#tPearls');if(tp)tp.remove()}
  grab('/api/redefined/related?ref='+encodeURIComponent('theory:'+n.rel)+'&limit=8').then(function(r){var el=$('#tRel');if(!el)return;var it=r.items||[];
    var lbl={guideline:'Guideline',theory:'Topic',flashcard_deck:'Deck'};
    el.innerHTML='<h2>Related</h2>'+(it.length?it.map(function(x){return '<button class="rel" data-ref="'+esc(x.ref)+'">'+esc(trunc(x.title,90))+'<small>'+(lbl[x.kind]||x.kind)+' · '+esc(x.reason||'')+'</small></button>'}).join(''):'<p class="muted">No linked content yet.</p>')})};
function buildToc(el){var hs=$$('h2,h3',el),toc=$('#toc');if(!toc)return;if(hs.length<3){toc.innerHTML='';return}
  toc.innerHTML='<div class="eyebrow" style="margin-bottom:10px">On this page</div>'+hs.map(function(h,i){h.id='s'+i;return '<a href="#s'+i+'" class="'+h.tagName.toLowerCase()+'" data-toc="s'+i+'">'+esc(trunc(h.textContent.replace(/\*/g,''),60))+'</a>'}).join('');
  $$('a',toc).forEach(function(a){a.onclick=function(e){e.preventDefault();document.getElementById(a.dataset.toc).scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'})}})}
var readT=null;
function onScrollRead(){if(S.view!=='topic'||!S.topic)return;var el=$('#noteBody');if(!el)return;var r=el.getBoundingClientRect(),vh=innerHeight;if(r.height<200)return;
  var p=Math.max(0,Math.min(100,(vh-r.top)/r.height*100));$('#readbar').style.transform='scaleX('+(p/100)+')';
  if(p>S.topic.maxP+1){S.topic.maxP=p;var t=$('#pctTxt');if(t)t.textContent=Math.round(p)+'% read';clearTimeout(readT);readT=setTimeout(saveReading,1500)}
  var cur=null;if(HF.el&&HF.items.length){var ft=frameTop();HF.items.forEach(function(it,i){if(HF.ys[i]!=null&&ft+HF.ys[i]<120)cur=it.id})}else $$('#noteBody h2,#noteBody h3').forEach(function(h){if(h.getBoundingClientRect().top<120)cur=h.id});$$('#toc a').forEach(function(a){a.classList.toggle('on',a.dataset.toc===cur)})}
function saveReading(){if(!S.topic)return;if(RINGS[S.topic.note.id]==null)RINGS[S.topic.note.id]=ringOf(S.topic.note.id);var n=S.topic.note,old=PR.notes[n.id]||{},p=Math.round(S.topic.maxP);if(p<=(old.p||0)&&!(p>=92&&!old.r))return;
  var v={p:Math.max(p,old.p||0)};if(old.r)v.r=old.r;if(p>=92&&!old.r){v.r=today();bump(1,{k:'note',key:'note:'+n.id,t:n.title,n:1});toast('Topic marked as read')}queue('notes',n.id,v)}
window.addEventListener('scroll',function(){$('#topbar').classList.toggle('scrolled',scrollY>4);onScrollRead()},{passive:true});
function ringOf(id){var p=PR.notes[id]||{};return p.r?100:Math.min(99,Math.round(p.p||0))}
ACT.markRead=function(b){var n=S.topic.note,old=PR.notes[n.id]||{};if(old.r){queue('notes',n.id,{p:old.p||0});b.classList.remove('saved');b.classList.add('primary');b.innerHTML=ic('i-check')+'Mark as read';return}
  queue('notes',n.id,{p:100,r:today()});S.topic.maxP=100;bump(1,{k:'note',key:'note:'+n.id,t:n.title,n:1});b.classList.add('saved');b.classList.remove('primary');b.innerHTML=ic('i-check')+'Read';pop($('svg',b));toast('Topic marked as read')};
function pop(el){move(el,[{transform:'scale(.4)'},{transform:'scale(1.2)',offset:.6},{transform:'none'}],320)}
ACT.fs=function(b){var cur=parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--read-fs'))||18,n=Math.max(15,Math.min(23,cur+(+b.dataset.d)));document.documentElement.style.setProperty('--read-fs',n+'px');localStorage.setItem('hc2-fs',n)};
ACT.studyDeck=function(b){startCards([D.decks.find(function(d){return d.id===b.dataset.deck})],'review')};
ACT.topicMcq=function(){startMcq(shuffle(mcqsFor(S.topic.note)).slice(0,20).map(function(q){return q.id}),'tutor')};

/* ---------------- Flashcards ---------------- */
function cardsSpec(){var u=new URL(location);return u.searchParams.get('v')==='cards'?(u.searchParams.get('spec')||''):''}
function specDeckStats(decks){var o={due:0,neu:0,learned:0,mast:0,total:0,decks:decks.length};decks.forEach(function(d){var s=deckStats(d);o.due+=s.due;o.neu+=s.neu;o.learned+=s.learned;o.mast+=s.mast;o.total+=s.total});return o}
VIEWS.cards=function(){
  var C=S.cards;if(C.session)return C.session.done?cardSummary():cardStudy();
  var spec=cardsSpec(),decks=D.decks.filter(function(d){return !spec||d.specialty===spec});if(spec&&!decks.length){spec='';decks=D.decks}
  var st=specDeckStats(decks),due=st.due,neu=st.neu,
  head=spec?'<div class="crumbs"><button data-go="cards">Flashcards</button>›<span>'+esc(spec)+'</span></div><h1 class="pt">'+esc(spec)+'</h1><p class="psub">'+decks.length+' deck'+(decks.length===1?'':'s')+' · '+st.total+' cards. Pick a subtopic to study.</p>':
   '<span class="eyebrow">Study</span><h1 class="pt">Flashcards</h1><p class="psub">Spaced repetition: rate each card honestly and it returns just before you would forget it. Pick a specialty to see its decks.</p>',
  h=head+'<div class="card banner"><div><span class="eyebrow">Due today'+(spec?' · '+esc(spec):'')+'</span><div class="big">'+due+'</div></div><div class="muted" style="flex:1;min-width:200px">'+(due?'Cards scheduled for review '+(spec?'in this specialty.':'across all decks.'):'All caught up on reviews.')+(neu?' '+neu+' new cards waiting.':'')+'</div>'+
   '<button class="btn primary" data-act="reviewAll"'+(due+neu?'':' disabled')+'>'+ic('i-cards')+(due?'Review '+due+' due':'Learn 20 new cards')+'</button><button class="btn" data-act="sgCards" data-sys="'+esc(spec)+'">'+ic('i-shuffle')+'Serendipity</button></div>';
  if(!spec){var by={},cnt={};D.decks.forEach(function(d){(by[d.specialty]=by[d.specialty]||[]).push(d);cnt[d.specialty]=(cnt[d.specialty]||0)+d.cards.length});
    return h+'<div class="sysgrid">'+keysBy(cnt).map(function(s){var t=specDeckStats(by[s]);
      return '<button class="sys" style="--c:'+color(s)+'" data-go="cards" data-pspec="'+esc(s)+'">'+(t.due?'<span class="tag acc due-b">'+t.due+' due</span>':'')+'<span class="hd"><span class="sw"></span>'+esc(s)+'</span>'+
       '<span class="nums"><span><b>'+t.decks+'</b> deck'+(t.decks===1?'':'s')+'</span><span><b>'+t.total+'</b> cards</span><span><b>'+t.mast+'</b> mastered</span></span>'+
       '<span class="bar"'+(t.learned?'':' hidden')+' title="'+t.mast+' mastered, '+t.learned+' learned of '+t.total+'"><i class="b1" style="width:'+(t.mast/t.total*100)+'%"></i><i class="b2" style="width:'+((t.learned-t.mast)/t.total*100)+'%"></i></span></button>'}).join('')+'</div>'}
  h+='<div class="deckgrid">';
  decks.forEach(function(d){var s=deckStats(d);
    h+='<div class="card deck">'+(s.due?'<span class="tag acc due-b">'+s.due+' due</span>':'')+'<h3>'+esc(d.title)+'</h3>'+
     '<div class="stats"><span><b>'+s.total+'</b> cards</span><span><b>'+s.learned+'</b> learned</span><span><b>'+s.mast+'</b> mastered</span></div>'+
     '<div class="bar"'+(s.learned?'':' hidden')+' title="'+s.mast+' mastered, '+s.learned+' learned"><i class="b1" style="width:'+(s.mast/s.total*100)+'%"></i><i class="b2" style="width:'+((s.learned-s.mast)/s.total*100)+'%"></i></div>'+
     '<div class="btns"><button class="btn primary sm" data-act="studyDeck" data-deck="'+esc(d.id)+'">'+(s.due?'Review '+s.due:'Study')+'</button><button class="btn sm" data-act="browseDeck" data-deck="'+esc(d.id)+'">Browse all</button></div></div>'});
  return h+'</div>'};
function startCards(decks,mode){
  var q=[],newq=[];decks.forEach(function(d){if(!d)return;d.cards.forEach(function(c){var it={deck:d,card:c};if(mode==='browse')q.push(it);else if(isDue(c.id))q.push(it);else if(!cardState(c.id))newq.push(it)})});
  if(mode==='due')q=shuffle(q);else if(mode!=='browse')q=shuffle(q).concat(newq.slice(0,Math.max(0,20-Math.min(q.length,20))));
  if(!q.length){toast('Nothing due right now');return}
  var sp=cardsSpec();openSet({mode:mode,queue:q},sp)}
/* every card set starts here; another round replaces the finished one instead of piling up in history */
function openSet(s,sp){s=Object.assign({i:0,flipped:false,done:false,stats:{1:0,2:0,3:0,4:0},n:0},s);closeReader();if(S.view==='topic')saveReading();var again=startedFrom('cards',s);
  S.cards.session=s;S.view='cards';S.params=sp?{spec:sp}:{};if(!again)setURL('cards',sp?{spec:sp}:null);renderNav();render();window.scrollTo(0,0);enter()}
ACT.reviewAll=function(){var sp=cardsSpec();startCards(sp?D.decks.filter(function(d){return d.specialty===sp}):D.decks,'review')};
ACT.browseDeck=function(b){startCards([D.decks.find(function(d){return d.id===b.dataset.deck})],'browse')};
function cardStudy(){var Sx=S.cards.session,it=Sx.queue[Sx.i],c=it.card,d=it.deck,st=cardState(c.id),bm='flashcard:'+c.id,on=!!BM.items[bm];
  var left=Sx.queue.length-Sx.i-1,stk=left>=2?' s2':left===1?' s1':'';
  var h='<div class="study"><div class="study-head"><button class="btn sm" data-act="endCards">'+ic('i-left')+(Sx.digest?'Digest':'Decks')+'</button><div><span class="eyebrow">'+esc(d.specialty)+(Sx.sg?' · serendipity':Sx.mode==='browse'?' · browse':' · review')+'</span><div class="serif" style="font-size:20px;font-weight:600">'+esc(d.title)+'</div></div>'+
   '<span class="mono muted" style="margin-left:auto;white-space:nowrap">'+(Sx.i+1)+' / '+Sx.queue.length+'</span><button class="save'+(on?' on':'')+'" data-bm="'+esc(bm)+'" data-meta="'+esc(JSON.stringify({kind:'flashcard',title:c.front||d.title,system:d.specialty,type:'Flashcard',locator:{deck:d.id,card:c.id}}))+'" aria-label="Save card">'+ic(on?'i-bmf':'i-bm')+'</button></div>'+
   '<div class="progress" role="progressbar" aria-valuenow="'+Sx.i+'" aria-valuemax="'+Sx.queue.length+'"><i style="width:'+(Sx.i/Sx.queue.length*100)+'%"></i></div>'+
   '<div class="deckstack'+stk+'"><div class="flip'+(Sx.flipped?' on':'')+'" id="flip" role="button" tabindex="0" aria-label="Flip card"><div class="flip-in">'+
   '<div class="card face paper front" aria-hidden="'+!!Sx.flipped+'"><span class="eyebrow" style="margin-bottom:18px">'+esc(c.subtopic||'Question')+(st||Sx.mode==='browse'?'':' · new')+'</span><div class="q">'+esc(c.front||'Recall the key points')+'</div><span class="hint">tap or press space to reveal</span></div>'+
   '<div class="card face paper back" aria-hidden="'+!Sx.flipped+'"><span class="eyebrow" style="margin-bottom:4px">Answer</span><div class="prose">'+md(c.back)+'</div></div></div></div></div>';
  return h+'<div id="cardFoot">'+cardFoot(Sx,st)+'</div></div>'}
function cardFoot(Sx,st){var h='';
  if(Sx.mode==='browse')h+='<div class="reveal" style="gap:10px"><button class="btn" data-act="cprev"'+(Sx.i?'':' disabled')+'>'+ic('i-left')+'Previous</button><button class="btn primary" data-act="cnext">'+(Sx.i<Sx.queue.length-1?'Next':'Finish')+ic('i-right')+'</button></div>';
  else if(!Sx.flipped)h+='<div class="reveal"><button class="btn primary" data-act="flip" style="min-width:220px">Show answer</button></div>';
  else h+='<div class="rate" role="group" aria-label="How well did you recall it?">'+[[1,'again','Again'],[2,'hard','Hard'],[3,'good','Good'],[4,'easy','Easy']].map(function(r){return '<button class="'+r[1]+'" data-act="rate" data-q="'+r[0]+'">'+r[2]+'<small>'+r[0]+' · '+previewIv(st,r[0])+'</small></button>'}).join('')+'</div>'+swipeTip('Swipe left for Again, right for Good');
  return h}
function cardSummary(){var Sx=S.cards.session,s=Sx.stats,td=totalDue();
  return '<div class="study"><div class="card summary"><span class="eyebrow">Session complete</span><div class="big">'+Sx.n+'</div><div class="muted">cards '+(Sx.mode==='browse'?'browsed':'reviewed')+'</div>'+
   (Sx.mode==='browse'?'':'<div class="kgrid"><div><b style="color:var(--bad)">'+s[1]+'</b><span>Again</span></div><div><b style="color:var(--warn)">'+s[2]+'</b><span>Hard</span></div><div><b style="color:var(--ok)">'+s[3]+'</b><span>Good</span></div><div><b style="color:var(--info)">'+s[4]+'</b><span>Easy</span></div></div>')+
   '<div style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-top:18px">'+(Sx.sg?'<button class="btn" data-act="endCards">Back to decks</button><button class="btn primary" data-act="sgAgainC">'+ic('i-shuffle')+'Another round</button><button class="btn" data-act="sgChangeC">Change</button><button class="btn" data-act="sgResetNow" data-k="c" data-sys="'+esc(Sx.sg.system||'')+'">Reset seen</button>':Sx.digest?'<button class="btn primary" data-act="endCards">Back to digest</button>':'<button class="btn" data-act="endCards">Back to decks</button>'+(td?'<button class="btn primary" data-act="reviewAll">Review '+td+' more due</button>':'<button class="btn primary" data-go="mcq">Try some MCQs</button>'))+'</div></div></div>'}
AFTER.cards=function(){var f=$('#flip');if(!f)return;f.onclick=function(){ACT.flip()};mathify(f);
  swipeCard(f,function(dir){var C=S.cards.session;if(C.mode==='browse')return dir>0?(C.i?{t:'Previous',c:'',run:ACT.cprev}:null):{t:C.i<C.queue.length-1?'Next':'Finish',c:'',run:ACT.cnext};
    return !C.flipped?null:dir>0?{t:'Good',c:'ok',run:function(at){ACT.rate(3,at)}}:{t:'Again',c:'bad',run:function(at){ACT.rate(1,at)}}})};

/* ---------------- Card motion ---------------- */
/* a copy of the card leaves in the direction of the answer while the next one is already there and usable */
function fly(el,dir,at,wrap){if(!el||calm()||!el.animate)return;el.style.transform='';var hint=$('.swh',el);if(hint)hint.remove();
  var r=el.getBoundingClientRect(),g=el.cloneNode(true),b=document.createElement('div'),bk=$('.face.back',el),gb=$('.face.back',g);g.removeAttribute('id');
  b.className='fly '+(wrap||'');b.setAttribute('aria-hidden','true');b.inert=true;b.style.cssText='left:'+r.left+'px;top:'+r.top+'px;width:'+r.width+'px;height:'+r.height+'px';g.style.height=r.height+'px';
  b.appendChild(g);document.body.appendChild(b);if(gb&&bk)gb.scrollTop=bk.scrollTop;
  var end=function(){b.remove()};b.animate([{transform:at||'none',opacity:1},{transform:'translateX('+dir*Math.min(innerWidth,720)+'px) rotate('+dir*7+'deg)',opacity:0}],{duration:280,easing:'cubic-bezier(.22,1,.36,1)'}).onfinish=end;setTimeout(end,500)}
function arrive(el){if(el&&!calm()&&el.animate)el.animate([{transform:'translateY(7px) scale(.97)',opacity:.5},{transform:'none',opacity:1}],{duration:220,easing:'cubic-bezier(.22,1,.36,1)'})}
function swipeTip(t){try{if(!matchMedia('(pointer: coarse)').matches||localStorage.getItem('hc2-swiped'))return ''}catch(e){return ''}return '<p class="swt">'+t+'</p>'}
/* Touch only: the card follows the finger and names what letting go will do. what(dir) returns {t:label,c:tone,run(from)} or null
   (nothing that way). Up and down still scroll the card; edges are left to the phone's own Back swipe. */
function swipeCard(el,what){var s=null,hint=null;
  function place(x){el.style.transform=x?'translateX('+x+'px) rotate('+(x*.02)+'deg)':''}
  function clear(){if(hint){hint.remove();hint=null}el.classList.remove('drag')}
  el.addEventListener('pointerdown',function(e){if(s||e.pointerType==='mouse'||!e.isPrimary||e.clientX<24||e.clientX>innerWidth-24||e.target.closest('button,a'))return;
    for(var n=e.target;n&&n!==el;n=n.parentElement)if(n.scrollWidth>n.clientWidth+4&&/auto|scroll/.test(getComputedStyle(n).overflowX))return;
    s={id:e.pointerId,x:e.clientX,y:e.clientY,on:false,dx:0,v:0,lx:e.clientX,lt:e.timeStamp}});
  el.addEventListener('pointermove',function(e){if(!s||e.pointerId!==s.id)return;var dx=e.clientX-s.x,dy=e.clientY-s.y;
    if(!s.on){if(Math.abs(dy)>10&&Math.abs(dy)>Math.abs(dx)){s=null;return}if(Math.abs(dx)<12||Math.abs(dx)<Math.abs(dy)*1.3)return;s.on=true;s.x=e.clientX;dx=0;el.classList.add('drag');try{el.setPointerCapture(s.id)}catch(x){}}
    var dt=e.timeStamp-s.lt;if(dt>0){s.v=(e.clientX-s.lx)/dt;s.lx=e.clientX;s.lt=e.timeStamp}
    var a=dx?what(dx<0?-1:1):null;s.dx=dx;s.a=a;place(a?dx:dx*.15);
    if(!a||(hint&&hint.dataset.t!==a.t)){if(hint){hint.remove();hint=null}}
    if(a&&!hint){hint=document.createElement('div');hint.className='swh '+a.c+(dx<0?' l':'');hint.dataset.t=a.t;hint.setAttribute('aria-hidden','true');hint.innerHTML='<b>'+a.t+'</b>';el.appendChild(hint)}
    if(hint){var k=Math.min(1,Math.abs(dx)/90);hint.style.setProperty('--k',k);hint.classList.toggle('go',k===1)}});
  function up(e){if(!s||e.pointerId!==s.id)return;var g=s;s=null;if(!g.on)return;el._sw=Date.now();var at=el.style.transform,d=g.dx<0?-1:1;clear();
    if(e.type==='pointerup'&&g.a&&(Math.abs(g.dx)>=90||(Math.abs(g.dx)>36&&g.v*d>.4))){try{localStorage.setItem('hc2-swiped','1')}catch(x){}g.a.run(at);return}
    place(0);if(at&&!calm()&&el.animate)el.animate([{transform:at},{transform:'none'}],{duration:220,easing:'cubic-bezier(.22,1,.36,1)'})}
  el.addEventListener('pointerup',up);el.addEventListener('pointercancel',up);
  el.addEventListener('click',function(e){if(el._sw&&Date.now()-el._sw<350){e.stopPropagation();e.preventDefault()}},true)}
var fromAt=function(x){return typeof x==='string'?x:''};
ACT.flip=function(){var Sx=S.cards.session;if(!Sx||Sx.done)return;Sx.flipped=!Sx.flipped;var f=$('#flip'),foot=$('#cardFoot');
  f.classList.toggle('on',Sx.flipped);$('.face.front',f).setAttribute('aria-hidden',Sx.flipped);$('.face.back',f).setAttribute('aria-hidden',!Sx.flipped);
  if(Sx.mode==='browse')return;var had=foot.contains(document.activeElement);foot.innerHTML=cardFoot(Sx,cardState(Sx.queue[Sx.i].card.id));if(had)f.focus({preventScroll:true})};
ACT.rate=function(b,at){var Sx=S.cards.session,it=Sx.queue[Sx.i],q=typeof b==='number'?b:+b.dataset.q;fly($('#flip'),q===1?-1:1,at);queue('cards',it.card.id,sm2(cardState(it.card.id),q));Sx.stats[q]++;Sx.n++;bump(1,{k:'cards',key:'cards:'+it.deck.id,t:it.deck.title,n:1});
  if(q===1&&Sx.queue.filter(function(x){return x.card.id===it.card.id}).length<3)Sx.queue.push(it);
  Sx.i++;Sx.flipped=false;if(Sx.i>=Sx.queue.length){Sx.done=true;if(Sx.digest)markDigest('cards')}render();arrive($('#flip'));cardsUp()};
ACT.cnext=function(at){fly($('#flip'),-1,fromAt(at));var Sx=S.cards.session,cur=Sx.queue[Sx.i];if(Sx.sg)sgAdd('c',String(cur.card.id));hist({k:'cards',key:'cards:'+cur.deck.id,t:cur.deck.title,n:1});Sx.i++;Sx.n++;Sx.flipped=false;if(Sx.i>=Sx.queue.length){Sx.done=true;bump(Sx.n)}render();arrive($('#flip'));cardsUp()};
ACT.cprev=function(at){var Sx=S.cards.session;if(Sx.i>0){fly($('#flip'),1,fromAt(at));Sx.i--;Sx.n=Math.max(0,Sx.n-1);Sx.flipped=false;render();arrive($('#flip'))}};
ACT.endCards=function(){var s=S.cards.session;S.cards.session=null;endSet(s,s&&s.digest?'digest':'cards')};

/* ---------------- MCQ ---------------- */
VIEWS.mcq=function(){var M=S.mcq;if(M.run)return M.run.done?mcqResults():mcqQuestion();
  var h='<span class="eyebrow">Study</span><h1 class="pt">MCQ practice</h1><p class="psub">Single-best-answer questions written from your theory topics and guidelines. Tutor mode explains every answer; exam mode is timed and scored at the end.</p>';
  if(!D.mcqs.length)return h+'<div class="card empty"><b>No MCQs have been generated yet.</b><br>'+(D.user.is_admin?'Run <code class="mono">python mcq_generator.py</code> on the server to build them from theory notes and guidelines.':'They will appear here once your editors publish them.')+'</div>';
  var cfg=M.cfg,specs=count(D.mcqs.map(function(q){return {system:q.s}}),'system'),topics=cfg.spec?count(D.mcqs.filter(function(q){return q.s===cfg.spec}).map(function(q){return {t:q.t}}),'t'):{};
  var seen=D.mcqs.filter(function(q){return PR.mcq[q.id]}).length,wrong=D.mcqs.filter(function(q){var p=PR.mcq[q.id];return p&&p.a===0}).length,avail=pickMcqs(cfg,true).length,t=mcqTotals(),pa=M.paused;
  if(pa)h+='<div class="card banner"><div style="flex:1;min-width:200px"><b>You left a set at question '+(pa.i+1)+' of '+pa.qs.length+'</b><div class="muted">'+Object.keys(pa.ans).length+' answered'+(pa.mode==='exam'?' · the clock is stopped':'')+'</div></div><button class="btn primary" data-act="mResume">Resume</button></div>';
  h+='<div class="builder"><div class="card bpanel"><h3>Build a set</h3><p class="muted" style="margin:0">'+avail+' question'+(avail===1?'':'s')+' match these settings.</p>'+
   '<div class="field"><label class="lb" for="mSpec">Specialty</label><select class="sel" id="mSpec" style="width:100%"><option value="">All specialties</option>'+keysBy(specs).map(function(s){return '<option value="'+esc(s)+'"'+(cfg.spec===s?' selected':'')+'>'+esc(s)+' ('+specs[s]+')</option>'}).join('')+'</select></div>'+
   (cfg.spec?'<div class="field"><label class="lb" for="mTopic">Topic</label><select class="sel" id="mTopic" style="width:100%"><option value="">All topics</option>'+keysBy(topics).map(function(s){return '<option value="'+esc(s)+'"'+(cfg.topic===s?' selected':'')+'>'+esc(s)+' ('+topics[s]+')</option>'}).join('')+'</select></div>':'')+
   '<div class="field"><span class="lb" id="lbN">Questions</span><div class="seg" role="group" aria-labelledby="lbN">'+[5,10,20,40].map(function(n){return '<button data-mn="'+n+'" aria-pressed="'+(cfg.n===n)+'">'+n+'</button>'}).join('')+'</div></div>'+
   '<div class="field"><span class="lb" id="lbF">Include</span><div class="chips" role="group" aria-labelledby="lbF">'+[['all','All'],['unseen','Unseen'],['wrong','Previously wrong']].map(function(f){return '<button class="chip" data-mf="'+f[0]+'" aria-pressed="'+(cfg.filter===f[0])+'">'+f[1]+'</button>'}).join('')+'</div></div>'+
   '<div class="field"><span class="lb" id="lbM">Mode</span><div class="seg" role="group" aria-labelledby="lbM"><button data-mm="tutor" aria-pressed="'+(cfg.mode==='tutor')+'">Tutor</button><button data-mm="exam" aria-pressed="'+(cfg.mode==='exam')+'">Exam · 90 s/question</button></div></div>'+
   '<div class="field"><button class="btn primary" data-act="mStart" style="width:100%"'+(avail?'':' disabled')+'>'+ic('i-quiz')+'Start '+Math.min(cfg.n,avail)+' question'+(Math.min(cfg.n,avail)===1?'':'s')+'</button></div></div>'+
   '<div class="card bpanel"><h3>Your record</h3><div class="kgrid" style="grid-template-columns:1fr 1fr;margin:14px 0 0"><div><b>'+seen+'</b><span>Answered</span></div><div><b>'+D.mcqs.length+'</b><span>In bank</span></div><div><b>'+(t.n?Math.round(t.c/t.n*100)+'%':'—')+'</b><span>Accuracy</span></div><div><b style="color:var(--bad)">'+wrong+'</b><span>To revisit</span></div></div></div></div>';
  return h};
AFTER.mcq=function(){var cfg=S.mcq.cfg;
  var s=$('#mSpec');if(s)s.onchange=function(){cfg.spec=s.value;cfg.topic='';render()};
  var t=$('#mTopic');if(t)t.onchange=function(){cfg.topic=t.value;render()};
  $$('[data-mn]').forEach(function(b){b.onclick=function(){cfg.n=+b.dataset.mn;render()}});
  $$('[data-mf]').forEach(function(b){b.onclick=function(){cfg.filter=b.dataset.mf;render()}});
  $$('[data-mm]').forEach(function(b){b.onclick=function(){cfg.mode=b.dataset.mm;render()}});
  if(S.mcq.run&&!S.mcq.run.done)mathify($('.qcard'))};
function pickMcqs(cfg,all){var base=D.mcqs.filter(function(q){return (!cfg.spec||q.s===cfg.spec)&&(!cfg.topic||q.t===cfg.topic)});
  var a=base.filter(function(q){var p=PR.mcq[q.id];if(cfg.filter==='unseen'&&p)return false;if(cfg.filter==='wrong'&&!(p&&p.a===0))return false;return true});
  if(!a.length&&cfg.filter==='unseen'&&!all)a=base;
  return all?a:shuffle(a).slice(0,cfg.n).map(function(q){return q.id})}
ACT.mStart=function(){startMcq(pickMcqs(S.mcq.cfg),S.mcq.cfg.mode)};
function startMcq(ids,mode,digest){if(!ids.length){toast('No questions match');return}mode=mode||'tutor';
  api('/api/redefined/mcqs?ids='+encodeURIComponent(ids.join(','))).then(function(r){var qs=(r.questions||[]).map(function(q){return Object.assign({},q,{shown:shuffle(q.options||[])})});
    if(!qs.length){toast('Could not load questions');return}
    openRun({mode:mode,qs:qs,i:0,ans:{},flag:{},done:false,start:Date.now(),limit:mode==='exam'?qs.length*90:0,digest:!!digest})})}
function openRun(R){closeReader();if(S.view==='topic')saveReading();var again=startedFrom('mcq',R);S.mcq.run=R;S.mcq.paused=null;S.view='mcq';S.params={};if(!again)setURL('mcq');renderNav();render();window.scrollTo(0,0);enter();tick()}
/* a set left with Back is kept: its clock stops, and the MCQ page offers to resume it */
function mcqOn(R){if(R.paused){R.start+=Date.now()-R.paused;R.paused=0}if(S.mcq.paused===R)S.mcq.paused=null;tick()}
ACT.mResume=function(){var R=S.mcq.paused;if(!R)return;mcqOn(R);openRun(R)};
function tick(){clearInterval(tick._t);var R=S.mcq.run;if(!R||R.mode!=='exam')return;tick._t=setInterval(function(){var R2=S.mcq.run;if(!R2||R2.done){clearInterval(tick._t);return}
  var left=R2.limit-Math.floor((Date.now()-R2.start)/1000),el=$('#timer');if(el){el.textContent=fmtT(left);el.style.color=left<60?'var(--bad)':''}if(left<=0){clearInterval(tick._t);finishMcq()}},1000)}
function fmtT(s){s=Math.max(0,s);return Math.floor(s/60)+':'+('0'+s%60).slice(-2)}
function mcqQuestion(){var R=S.mcq.run,q=R.qs[R.i],a=R.ans[q.id],tutor=R.mode==='tutor',revealed=tutor&&a!=null,L='ABCDE';
  var h='<div class="qwrap"><div class="qhead"><button class="btn sm" data-act="mQuit">'+ic('i-x')+'End</button><span class="eyebrow">Question '+(R.i+1)+' of '+R.qs.length+' · '+(tutor?'tutor':'exam')+'</span>'+
   (R.mode==='exam'?'<span class="timer" id="timer" aria-label="Time left">'+fmtT(R.limit-Math.floor((Date.now()-R.start)/1000))+'</span>':'<span class="timer muted">'+Object.keys(R.ans).length+' answered</span>')+'</div>'+
   '<div class="progress"><i style="width:'+((R.i+1)/R.qs.length*100)+'%"></i></div>'+
   '<div class="card qcard"><div style="display:flex;gap:8px;flex-wrap:wrap">'+pill(q.system,trunc(q.subtopic,30))+'<span class="tag neu">'+esc((q.difficulty||'').replace(/^./,function(c){return c.toUpperCase()}))+'</span>'+'</div>'+
   '<div class="stem">'+mdi(q.stem)+'</div><div class="opts" role="radiogroup" aria-label="Answer options">';
  q.shown.forEach(function(o,i){var cls='',fb='';
    if(revealed){if(o.key===q.answer){cls=' right';fb='<span class="fb" style="color:var(--ok)">Correct</span>'}else if(o.key===a){cls=' wrong';fb='<span class="fb" style="color:var(--bad)">Your pick</span>'}}else if(o.key===a)cls=' sel';
    h+='<button class="opt'+cls+'" data-act="mPick" data-k="'+esc(o.key)+'" role="radio" aria-checked="'+(o.key===a)+'"'+(revealed?' disabled':'')+'><span class="k">'+L[i]+'</span><span>'+mdi(o.text)+'</span>'+fb+'</button>'});
  h+='</div>';
  if(revealed){var ok=a===q.answer,n=noteFromSrc(q),gs=guidelineFromSrc(q),ci=q.shown.findIndex(function(o){return o.key===q.answer});
    h+='<div class="explain '+(ok?'ok':'bad')+'" aria-live="polite"><div class="verdict">'+ic(ok?'i-check':'i-x')+(ok?'Correct':'Incorrect · answer '+L[ci])+'</div><p>'+mdi(q.explanation)+'</p>'+(q.pearl?'<p class="pearl-line" style="margin:10px 0 0"><b>Pearl:</b> '+mdi(q.pearl)+'</p>':'')+
    (n?'<div style="margin-top:12px"><button class="btn sm" data-go="topic" data-pid="'+esc(n.id)+'">'+ic('i-book')+'Read: '+esc(trunc(n.title,50))+'</button></div>':'')+(gs?'<div style="margin-top:12px"><button class="btn sm" data-guideline="'+esc(gs.id)+'">'+ic('i-guide')+'Read: '+esc(trunc(gs.title,50))+'</button></div>':'')+'</div>'}
  h+='</div><div class="qnav"><button class="btn" data-act="mPrev"'+(R.i?'':' disabled')+'>'+ic('i-left')+'Back</button>'+
   (R.mode==='exam'?'<button class="btn'+(R.flag[q.id]?' saved':'')+'" data-act="mFlag" aria-pressed="'+!!R.flag[q.id]+'">'+ic('i-flag')+(R.flag[q.id]?'Flagged':'Flag')+'</button>':'')+
   '<button class="btn" data-act="mReport" title="Report a problem with this question">'+ic('i-flag')+'Report</button>'+'<div class="right">'+(R.i<R.qs.length-1?'<button class="btn primary" data-act="mNext"'+(tutor&&a==null?' disabled':'')+'>Next'+ic('i-right')+'</button>':'<button class="btn primary" data-act="mFinish"'+(tutor&&a==null?' disabled':'')+'>Finish'+ic('i-check')+'</button>')+'</div></div>';
  if(R.mode==='exam')h+='<div class="qdots" aria-label="Jump to question">'+R.qs.map(function(x,i){return '<button data-act="mJump" data-i="'+i+'" class="'+(i===R.i?'cur ':'')+(R.ans[x.id]!=null?'ans ':'')+(R.flag[x.id]?'flag':'')+'" aria-label="Question '+(i+1)+'">'+(i+1)+'</button>'}).join('')+'</div>';
  return h+'<p class="keys"><span class="kbd">A</span>–<span class="kbd">E</span> answer · <span class="kbd">Enter</span> next</p></div>'}
function guidelineFromSrc(q){var s=q.source||{};if(s.kind!=='guideline'||!D.features.guidelines)return null;return D.articles.find(function(a){return isGuideline(a)&&stemOf(a.file_name)===stemOf(s.ref)})||null}
function noteFromSrc(q){var s=q.source||{};if(s.kind!=='theory')return null;return D.notes.find(function(n){return n.rel===s.ref})}
ACT.mPick=function(b){var R=S.mcq.run,q=R.qs[R.i];if(R.mode==='tutor'&&R.ans[q.id]!=null)return;R.ans[q.id]=b.dataset.k;if(R.mode==='tutor')record(q,b.dataset.k);render();
  if(R.mode==='tutor'){pop($('.opt.right .k'));if(b.dataset.k!==q.answer)move($('.opt.wrong'),[0,-5,4,-2,0].map(function(x){return {transform:'translateX('+x+'px)'}}),260,{easing:'ease-out'});
    move($('.explain'),[{opacity:0,transform:'translateY(8px)'},{opacity:1,transform:'none'}],240)}};
function nextQ(d){move($('.qcard'),[{opacity:.2,transform:'translateX('+d*24+'px)'},{opacity:1,transform:'none'}],220)}
function record(q,k){var p=PR.mcq[q.id]||{n:0,c:0},ok=k===q.answer;queue('mcq',q.id,{n:(p.n||0)+1,c:(p.c||0)+(ok?1:0),a:ok?1:0,t:today()});bump(1,{k:'mcq',key:'mcq:'+(q.system||'MCQs'),t:q.system||'MCQs',n:1,c:ok?1:0})}
ACT.mNext=function(){var R=S.mcq.run;if(R.i<R.qs.length-1){R.i++;render();window.scrollTo(0,0);nextQ(1)}};
ACT.mPrev=function(){var R=S.mcq.run;if(R.i>0){R.i--;render();nextQ(-1)}};
ACT.mJump=function(b){var R=S.mcq.run,d=+b.dataset.i-R.i;R.i+=d;render();if(d)nextQ(d>0?1:-1)};
ACT.mReport=function(){var R=S.mcq.run,q=R.qs[R.i];
  modal('<h3 style="margin-top:0">Report this question</h3><p class="muted">Editors are notified and will review it.</p>'+
   '<select id="rptReason" class="btn" style="width:100%;margin-bottom:10px"><option value="wrong_answer">Wrong answer / key</option><option value="unclear">Unclear or ambiguous</option><option value="outdated">Outdated</option><option value="typo">Typo / formatting</option><option value="other">Other</option></select>'+
   '<textarea id="rptNote" maxlength="500" rows="3" placeholder="Optional details" style="width:100%"></textarea>',
   [['Cancel',''],['Send report',function(){fetch('/api/redefined/mcqs/report',{method:'POST',credentials:'same-origin',headers:{'Content-Type':'application/json'},body:JSON.stringify({id:q.id,reason:$('#rptReason').value,note:$('#rptNote').value})}).then(function(r){toast(r.ok?'Thanks, report sent':'Could not send report')})}]])};
ACT.mFlag=function(){var R=S.mcq.run,q=R.qs[R.i];R.flag[q.id]=!R.flag[q.id];render()};
ACT.mFinish=function(){var R=S.mcq.run,un=R.qs.filter(function(q){return R.ans[q.id]==null}).length;
  if(R.mode==='exam'&&un)modal('<h3 style="margin-top:0">Submit with '+un+' unanswered?</h3><p>Unanswered questions count as incorrect.</p>',[['Keep going',''],['Submit',finishMcq]]);else finishMcq()};
ACT.mQuit=function(){var R=S.mcq.run;if(Object.keys(R.ans).length&&!R.done){modal('<h3 style="margin-top:0">End this set?</h3><p>'+(R.mode==='tutor'?'Answers so far are already saved to your record.':'Your answers will be scored now.')+'</p>',[['Cancel',''],['End set',finishMcq]])}else{clearInterval(tick._t);S.mcq.run=null;endSet(R,R.digest?'digest':'mcq')}};
function finishMcq(){var R=S.mcq.run;if(!R||R.done)return;clearInterval(tick._t);if(R.mode==='exam')R.qs.forEach(function(q){if(R.ans[q.id]!=null)record(q,R.ans[q.id])});R.done=true;R.secs=Math.floor((Date.now()-R.start)/1000);if(R.digest)markDigest('mcqs');render();window.scrollTo(0,0);scoreUp()}
/* the result counts up while the ring closes, then the topic bars grow */
function scoreUp(){var d=$('.donut'),b=d&&$('b',d);if(!d||calm())return;var to=parseInt(b.textContent,10)||0;tween(700,function(k){d.style.setProperty('--p',to*k);b.textContent=Math.round(to*k)+'%'});
  $$('.topicbars .bar i').forEach(function(i,n){move(i,[{transform:'scaleX(0)',transformOrigin:'0 50%'},{transform:'none',transformOrigin:'0 50%'}],420,{delay:Math.min(n,8)*40,fill:'backwards'})})}
function cardsUp(){var b=$('.summary .big');if(!b||!S.cards.session||!S.cards.session.done)return;var to=S.cards.session.n;tween(500,function(k){b.textContent=Math.round(to*k)})}
function mcqResults(){var R=S.mcq.run,ok=R.qs.filter(function(q){return R.ans[q.id]===q.answer}).length,pct=Math.round(ok/R.qs.length*100),by={};
  R.qs.forEach(function(q){var k=q.subtopic;by[k]=by[k]||{n:0,c:0};by[k].n++;if(R.ans[q.id]===q.answer)by[k].c++});
  return '<div class="qwrap"><span class="eyebrow">Set complete</span><h1 class="pt">'+(ok+' of '+R.qs.length+' correct')+'</h1>'+
   '<div class="card score"><div class="donut" style="--p:'+pct+'" role="img" aria-label="'+pct+' percent correct"><div><span><b>'+pct+'%</b><small>'+ok+' / '+R.qs.length+'</small></span></div></div><div style="width:100%"><div class="topicbars">'+
   Object.keys(by).map(function(k){var v=by[k];return '<div><span>'+esc(trunc(k,28))+'</span><span class="bar"><i style="width:'+(v.c/v.n*100)+'%;background:'+(v.c/v.n>=.6?'var(--ok)':'var(--bad)')+'"></i></span><span class="mono muted">'+v.c+'/'+v.n+'</span></div>'}).join('')+
   '</div><p class="muted" style="margin:16px 0 0;font-size:14px">'+fmtT(R.secs)+' total · '+R.mode+' mode</p></div></div>'+
   '<div style="display:flex;gap:10px;margin:18px 0;flex-wrap:wrap">'+(R.digest?'<button class="btn" data-act="mBackDigest">Back to digest</button>':'<button class="btn" data-act="mNew">New set</button>')+(ok<R.qs.length?'<button class="btn primary" data-act="mRetry">'+ic('i-shuffle')+'Retry the '+(R.qs.length-ok)+' missed</button>':'')+'</div><h2 class="sec">Review answers</h2><div class="card list">'+
   R.qs.map(function(q,i){var a=R.ans[q.id],good=a===q.answer,ans=(q.options||[]).find(function(o){return o.key===q.answer});
     return '<details class="qrev"><summary><span class="tag '+(good?'ok':'bad')+'">'+(i+1)+'</span><span style="flex:1">'+mdi(trunc(q.stem,170))+'</span>'+ic('i-right','color:var(--muted)')+'</summary>'+
      '<div style="margin:10px 0 0 40px"><p style="margin:0 0 6px"><b>Answer:</b> '+mdi(ans?ans.text:q.answer)+'</p><p class="serif" style="margin:0;color:var(--ink-2);line-height:1.6">'+mdi(q.explanation)+'</p>'+(q.pearl?'<p style="margin:8px 0 0"><b>Pearl:</b> '+mdi(q.pearl)+'</p>':'')+'</div></details>'}).join('')+'</div></div>'}
ACT.mNew=function(){var R=S.mcq.run;S.mcq.run=null;endSet(R,'mcq')};
ACT.mBackDigest=function(){var R=S.mcq.run;S.mcq.run=null;endSet(R,'digest')};
ACT.mRetry=function(){var R=S.mcq.run;startMcq(R.qs.filter(function(q){return R.ans[q.id]!==q.answer}).map(function(q){return q.id}),'tutor')};

/* ---------------- Pearl cache: whole set in IndexedDB (keyed by D.pearl_ver), filtered in the browser ---------------- */
var PEARLS=null,PEARLS_S=null,pearlsP=null;
function idb(){return new Promise(function(res,rej){try{var r=indexedDB.open('hc2',1);r.onupgradeneeded=function(){r.result.createObjectStore('kv')};r.onsuccess=function(){res(r.result)};r.onerror=function(){rej(r.error)}}catch(e){rej(e)}})}
function idbGet(k){return idb().then(function(db){return new Promise(function(res,rej){var q=db.transaction('kv').objectStore('kv').get(k);q.onsuccess=function(){res(q.result)};q.onerror=function(){rej(q.error)}})})}
function idbSet(k,v){return idb().then(function(db){return new Promise(function(res,rej){var t=db.transaction('kv','readwrite');t.objectStore('kv').put(v,k);t.oncomplete=function(){res()};t.onerror=function(){rej(t.error)}})})}
/* Device copy of the catalogue and progress (IndexedDB 'boot', 'prog'): the next visit draws from it at once and refreshes behind.
   Only used by the account (hc-user) and the script version that saved it; sign-out and an ended session delete it. */
var ME=($('meta[name="hc-user"]')||{}).content||'',BV=((document.currentScript||{}).src||'').split('v=')[1]||'',GONE=false;
function forget(){GONE=true;return Promise.all(['pearls','boot','prog'].map(function(k){return idbSet(k,null).catch(function(){})}))}
function keepProgress(){if(!GONE&&D)idbSet('prog',{u:ME,pr:PR}).catch(function(){})}
function pearlsUse(rows){PEARLS=rows;PEARLS_S=rows.map(function(p){return ((p.pearl||'')+' '+(p.source_paper||'')).toLowerCase()});return rows}
function pearlsReady(){if(PEARLS)return Promise.resolve(PEARLS);if(pearlsP)return pearlsP;
  if(!D.features.pearls||!D.pearl_ver)return Promise.resolve(null);
  pearlsP=idbGet('pearls').catch(function(){return null}).then(function(c){if(c&&c.ver===D.pearl_ver&&c.rows)return pearlsUse(c.rows);
    return api('/api/redefined/pearls/all').then(function(r){if(!r||!r.pearls)return null;pearlsUse(r.pearls);idbSet('pearls',{ver:r.ver,rows:r.pearls}).catch(function(){});return PEARLS})})
    .catch(function(){return null}).then(function(x){if(!x)pearlsP=null;return x});
  return pearlsP}
/* Same filters as GET /api/redefined/pearls; falls back to it when the cache is unavailable */
function pearlsApi(o){return pearlsReady().then(function(rows){
  if(!rows)return api('/api/redefined/pearls?'+Object.keys(o).map(function(k){return k+'='+encodeURIComponent(o[k])}).join('&'));
  var ql=String(o.q||'').toLowerCase().trim(),st=String(o.subtopic||'').toLowerCase().trim(),sys=o.system||'',want=null,out=[];
  if(o.ids){want={};String(o.ids).split(',').slice(0,50).forEach(function(i){if(i)want[i]=1})}
  for(var i=0;i<rows.length;i++){var p=rows[i];
    if(want&&!want[String(p.id)])continue;
    if(sys&&p.system!==sys)continue;
    if(st&&st!==String(p.subtopic||p.system||'').toLowerCase().trim())continue;
    if(ql&&PEARLS_S[i].indexOf(ql)<0)continue;
    out.push(p)}
  if(o.shuffle)out=seededShuffle(out,'pq'+o.shuffle);
  var lim=Math.max(1,Math.min(+o.limit||36,200)),pg=Math.max(1,+o.page||1);
  return {pearls:out.slice((pg-1)*lim,pg*lim),total:out.length,pages:Math.max(1,Math.ceil(out.length/lim))}})}

/* ---------------- Serendipity: random unseen pearls / cards; the seen list lives on this device ---------------- */
var SG={sets:{}},SGD={kind:'p',n:10,system:'',confirm:false};
function sgKey(k){return 'hc2-sg-'+k+'-'+hashStr(String((D.user&&D.user.email)||'').toLowerCase())}
function sgSeen(k){if(!SG.sets[k]){var s={};try{(JSON.parse(localStorage.getItem(sgKey(k))||'[]')||[]).forEach(function(i){s[i]=1})}catch(e){}SG.sets[k]=s}return SG.sets[k]}
function sgSave(k){try{localStorage.setItem(sgKey(k),JSON.stringify(Object.keys(sgSeen(k))))}catch(e){}}
function sgAdd(k,id){var s=sgSeen(k);if(!s[id]){s[id]=1;sgSave(k)}}
function sgReset(k,ids){if(!ids)SG.sets[k]={};else{var s=sgSeen(k);ids.forEach(function(i){delete s[i]})}sgSave(k)}
function sgPool(kind){var o=[];if(kind==='p')(PEARLS||[]).forEach(function(p){o.push({id:String(p.id),system:p.system||'Other'})});
  else D.decks.forEach(function(d){d.cards.forEach(function(c){o.push({id:String(c.id),system:d.specialty})})});return o}
function sgCounts(kind){var pool=sgPool(kind),seen=sgSeen(kind),by={},tot={n:0,u:0};pool.forEach(function(x){var b=by[x.system]||(by[x.system]={n:0,u:0});b.n++;tot.n++;if(!seen[x.id]){b.u++;tot.u++}});return {by:by,tot:tot,pool:pool}}
function sgScope(c){return SGD.system?(c.by[SGD.system]||{n:0,u:0}):c.tot}
function sgBody(){var G=SGD,unit=G.kind==='p'?'pearls':'cards';
  if(G.kind==='p'&&!PEARLS)return '<div class="sgd"><h3 class="sg-h">Serendipity</h3><p class="muted">Loading pearls…</p></div>';
  var c=sgCounts(G.kind),sel=sgScope(c),specs=Object.keys(c.by).sort(function(a,b){return c.by[b].n-c.by[a].n||a.localeCompare(b)});
  return '<div class="sgd"><h3 class="sg-h">Serendipity</h3><p class="muted" style="margin:0">A random handful of '+unit+' you have not seen yet. Whatever you see is remembered on this device, so the next round is fresh.</p>'+
   '<div class="sg-l">How many '+unit+'?</div><div class="sg-n" role="group" aria-label="Number of '+unit+'">'+[5,10,20,30].map(function(n){return '<button class="chip" data-sgn="'+n+'" aria-pressed="'+(G.n===n)+'">'+n+'</button>'}).join('')+
   '<input class="sg-in" id="sgN" type="number" min="1" max="50" inputmode="numeric" value="'+G.n+'" aria-label="Custom number"></div>'+
   '<label class="sg-l" for="sgSys" style="display:block">Which specialty?</label><select class="sel" id="sgSys" style="width:100%"><option value="">All specialties ('+c.tot.u+' unread)</option>'+
   specs.map(function(s){return '<option value="'+esc(s)+'"'+(G.system===s?' selected':'')+'>'+esc(s)+' ('+c.by[s].u+' unread)</option>'}).join('')+'</select>'+
   '<p class="sg-st"><b>'+sel.u+'</b> of '+sel.n+' '+unit+' unread'+(sel.n-sel.u?' · '+(sel.n-sel.u)+' seen':'')+'</p>'+
   (sel.u?'':'<p class="sg-warn">Everything here is seen. Reset to start over.</p>')+
   (sel.n-sel.u?'<button class="btn sm" id="sgReset"'+(G.confirm?' style="color:var(--bad)"':'')+'>'+(G.confirm?'Tap again to reset':'Reset seen'+(G.system?' in '+esc(G.system):''))+'</button>':'')+'</div>'}
function sgRefresh(){$('#modalBody').innerHTML=sgBody();sgBind()}
function sgBind(){var b=$('#modalBody');
  $$('[data-sgn]',b).forEach(function(x){x.onclick=function(){SGD.n=+x.dataset.sgn;SGD.confirm=false;sgRefresh()}});
  var n=$('#sgN');if(n){n.oninput=function(){var v=Math.max(1,Math.min(50,parseInt(n.value,10)||1));SGD.n=v;$$('[data-sgn]',b).forEach(function(x){x.setAttribute('aria-pressed',String(+x.dataset.sgn===v))})};n.onchange=function(){n.value=SGD.n}}
  var s=$('#sgSys');if(s)s.onchange=function(){SGD.system=s.value;SGD.confirm=false;sgRefresh()};
  var r=$('#sgReset');if(r)r.onclick=function(){if(!SGD.confirm){SGD.confirm=true;sgRefresh();return}
    var c=sgCounts(SGD.kind);sgReset(SGD.kind,SGD.system?c.pool.filter(function(x){return x.system===SGD.system}).map(function(x){return x.id}):null);SGD.confirm=false;sgRefresh();toast('Seen list reset')};
  var go=$('#modalFoot .primary');if(go)go.disabled=!(SGD.kind==='p'&&!PEARLS?false:sgScope(sgCounts(SGD.kind)).u)}
function openSerendipity(kind,preset){SGD.kind=kind;SGD.system=preset||'';SGD.confirm=false;modal(sgBody(),[['Cancel',''],['Go',function(){if(SGD.kind==='p')sgStartPearls();else sgStartCards()}]]);sgBind();
  if(kind==='p'&&!PEARLS)pearlsReady().then(function(r){if(!$('#modal').classList.contains('on')||!$('#modalBody').querySelector('.sg-h'))return;if(r)sgRefresh();else $('#modalBody').innerHTML='<div class="sgd"><h3 class="sg-h">Serendipity</h3><p class="muted">Pearls are not available right now.</p></div>'})}
function sgStartPearls(){var G=SGD;if(!PEARLS){toast('Pearls are still loading, try again');return}
  var seen=sgSeen('p'),map={},ids=[];PEARLS.forEach(function(p){var id=String(p.id);map[id]=p;if((!G.system||(p.system||'Other')===G.system)&&!seen[id])ids.push(id)});
  if(!ids.length){toast('Everything here is seen. Reset to start over.');openSerendipity('p',G.system);return}
  var pick=shuffle(ids).slice(0,G.n);if(pick.length<G.n)toast('Only '+pick.length+' unseen left');
  var P=S.pearls;P.mode='quick';P.system=G.system;P.subtopic='';P.q='';P.items=[];
  P.qf={items:pick.map(function(i){return map[i]}),i:0,knew:0,again:0,sg:{n:G.n,system:G.system,count:pick.length}};
  if(S.view==='pearls')render();else go('pearls')}
function sgStartCards(){var G=SGD,c=sgCounts('c'),seen=sgSeen('c'),idx={};D.decks.forEach(function(d){d.cards.forEach(function(x){idx[String(x.id)]={deck:d,card:x}})});
  var ids=c.pool.filter(function(x){return (!G.system||x.system===G.system)&&!seen[x.id]}).map(function(x){return x.id});
  if(!ids.length){toast('Everything here is seen. Reset to start over.');openSerendipity('c',G.system);return}
  var pick=shuffle(ids).slice(0,G.n);if(pick.length<G.n)toast('Only '+pick.length+' unseen left');
  openSet({mode:'browse',queue:pick.map(function(i){return idx[i]}),sg:{n:G.n,system:G.system,count:pick.length}},G.system)}
ACT.sgPearls=function(){openSerendipity('p',S.pearls.system)};
ACT.sgCards=function(b){openSerendipity('c',b&&b.dataset.sys||'')};
ACT.sgAgainP=function(){var g=S.pearls.qf.sg;SGD.kind='p';SGD.n=g.n;SGD.system=g.system;sgStartPearls()};
ACT.sgChangeP=function(){var g=S.pearls.qf.sg;SGD.n=g.n;openSerendipity('p',g.system)};
ACT.sgAgainC=function(){var g=S.cards.session.sg;SGD.kind='c';SGD.n=g.n;SGD.system=g.system;sgStartCards()};
ACT.sgChangeC=function(){var g=S.cards.session.sg;SGD.n=g.n;openSerendipity('c',g.system)};
ACT.sgResetNow=function(b){var k=b.dataset.k,sys=b.dataset.sys||'',u=k==='p'?'pearl':'card';
  modal('<h3 style="margin-top:0">Reset seen '+u+'s?</h3><p>'+(sys?'Every '+u+' in '+esc(sys)+' becomes unread again.':'Every '+u+' becomes unread again.')+'</p>',[['Cancel',''],['Reset',function(){var c=sgCounts(k);sgReset(k,sys?c.pool.filter(function(x){return x.system===sys}).map(function(x){return x.id}):null);toast('Seen list reset');render()}]])};

/* ---------------- Pearls ---------------- */
VIEWS.pearls=function(){var P=S.pearls;if(S.params&&Object.keys(S.params).length){if(S.params.mode)P.mode=S.params.mode==='quick'?'quick':'grid';if(S.params.system!=null){P.system=S.params.system;P.subtopic=S.params.subtopic||'';P.items=[];P.qf=null}S.params={}}
  var tops=D.pearl_topics||{},sys={};Object.keys(tops).forEach(function(s){sys[s]=Object.keys(tops[s]).reduce(function(a,k){return a+tops[s][k]},0)});
  var h='<span class="eyebrow">Study</span><h1 class="pt">Clinical pearls</h1><p class="psub">'+Number(D.pearl_count).toLocaleString()+' one-line takeaways. Quick-fire them, browse at leisure, or leave it to Serendipity. Pick your poison; every road ends a little smarter.</p>'+
   '<div class="toolbar"><div class="seg" role="group" aria-label="Mode"><button data-pm="quick" aria-pressed="'+(P.mode==='quick')+'">Quick-fire</button><button data-pm="grid" aria-pressed="'+(P.mode==='grid')+'">Browse</button></div><button class="btn" data-act="sgPearls">'+ic('i-shuffle')+'Serendipity</button>'+
   '<select class="sel" id="pSys" aria-label="Specialty"><option value="">All specialties</option>'+keysBy(sys).map(function(s){return '<option value="'+esc(s)+'"'+(P.system===s?' selected':'')+'>'+esc(s)+' ('+sys[s]+')</option>'}).join('')+'</select>'+
   (P.system?'<select class="sel" id="pSub" aria-label="Subtopic"><option value="">All subtopics</option>'+keysBy(tops[P.system]||{}).map(function(s){return '<option value="'+esc(s)+'"'+(P.subtopic===s?' selected':'')+'>'+esc(trunc(s,40))+' ('+tops[P.system][s]+')</option>'}).join('')+'</select>':'')+
   (P.mode==='grid'?'<label class="input">'+ic('i-search')+'<input id="pQ" placeholder="Search pearls" value="'+esc(P.q)+'" aria-label="Search pearls"></label>':'')+'</div>';
  if(P.mode==='quick')return h+'<div id="qf" class="qf"><div class="card empty">Loading…</div></div>';
  return h+'<p class="count-line" id="pCount"></p><div class="pearls" id="pGrid"></div><div style="display:flex;justify-content:center;padding:16px" id="pMore"></div>'};
AFTER.pearls=function(){var P=S.pearls,t=null;
  $$('[data-pm]').forEach(function(b){b.onclick=function(){P.mode=b.dataset.pm;render()}});
  $('#pSys').onchange=function(e){P.system=e.target.value;P.subtopic='';P.items=[];P.qf=null;render()};
  var sub=$('#pSub');if(sub)sub.onchange=function(e){P.subtopic=e.target.value;P.items=[];P.qf=null;render()};
  if(P.mode==='quick'){qfLoad();return}
  $('#pQ').addEventListener('input',function(e){clearTimeout(t);t=setTimeout(function(){P.q=e.target.value;loadPearls(true)},220)});
  if(P.items.length)drawPearls();else loadPearls(true)};
function loadPearls(reset){var P=S.pearls;if(reset){P.page=1;P.items=[];var g=$('#pGrid');if(g&&!PEARLS)g.innerHTML='<div class="card empty">Loading pearls…</div>'}pearlsApi({q:P.q,system:P.system,subtopic:P.subtopic,limit:36,page:P.page}).then(function(r){P.items=P.items.concat(r.pearls||[]);P.total=r.total||0;P.pages=r.pages||1;drawPearls()})}
function pearlSave(p){var ref='pearl:'+p.id,on=!!BM.items[ref];return '<button class="save'+(on?' on':'')+'" data-bm="'+esc(ref)+'" data-meta="'+esc(JSON.stringify({kind:'pearl',title:trunc(p.pearl,600),system:p.system||'',type:p.type||'',locator:{file_name:p.file_name||'',subtopic:p.subtopic||''}}))+'" aria-label="Save pearl">'+ic(on?'i-bmf':'i-bm')+'</button>'}
function drawPearls(){var P=S.pearls;if(!$('#pGrid'))return;$('#pCount').textContent=P.total.toLocaleString()+' pearls';
  $('#pGrid').innerHTML=P.items.length?P.items.map(function(p){return '<article class="card pearl" style="--c:'+color(p.system)+'"><p>'+mdi(p.pearl)+'</p><div class="src"><span>'+pill(p.system)+'<span class="srct">'+esc(p.source_paper)+'</span></span>'+pearlSave(p)+'</div></article>'}).join(''):'<div class="card empty">No pearls match.</div>';
  $('#pMore').innerHTML=P.page<P.pages?'<button class="btn" id="pMoreBtn">Load more pearls</button>':'';var m=$('#pMoreBtn');if(m)m.onclick=function(){P.page++;loadPearls(false)}}
function qfLoad(){var P=S.pearls;if(P.qf&&P.qf.items.length){qfDraw();return}
  pearlsApi({q:P.q,system:P.system,subtopic:P.subtopic,limit:30,shuffle:1+Math.random()*1e6|0}).then(function(r){P.qf={items:r.pearls||[],i:0,knew:0,again:0};qfDraw()})}
function qfDraw(){var Q=S.pearls.qf,el=$('#qf');if(!el||!Q)return;if(!Q.items.length){el.innerHTML='<div class="card empty">No pearls match.</div>';return}
  if(Q.i>=Q.items.length&&Q.sg){var cn=sgCounts('p'),left=(Q.sg.system?(cn.by[Q.sg.system]||{u:0}):cn.tot).u;
    el.innerHTML='<div class="card summary"><span class="eyebrow">Serendipity round complete</span><div class="big">'+Q.sg.count+'</div><div class="muted">pearls seen · '+Q.again+' to revisit · '+left+' unread left'+(Q.sg.system?' in '+esc(Q.sg.system):'')+'</div>'+
     '<div style="margin-top:18px;display:flex;gap:10px;justify-content:center;flex-wrap:wrap"><button class="btn primary" data-act="sgAgainP">'+ic('i-shuffle')+'Another round</button><button class="btn" data-act="sgChangeP">Change</button><button class="btn" data-act="sgResetNow" data-k="p" data-sys="'+esc(Q.sg.system||'')+'">Reset seen</button></div></div>';return}
  if(Q.i>=Q.items.length){el.innerHTML='<div class="card summary"><span class="eyebrow">Round complete</span><div class="big">'+Q.knew+'</div><div class="muted">pearls you already knew · '+Q.again+' to revisit</div><div style="margin-top:18px"><button class="btn primary" data-act="qfAgain">'+ic('i-shuffle')+'Another round</button></div></div>';return}
  var p=Q.items[Q.i];
  el.innerHTML='<div class="progress"><i style="width:'+(Q.i/Q.items.length*100)+'%"></i></div><div class="card"><div class="qfh">'+pill(p.system,p.subtopic&&p.subtopic!==p.system?trunc(p.subtopic,30):'')+pearlSave(p)+'</div>'+
   '<blockquote>'+mdi(p.pearl)+'</blockquote><div class="qfoot"><span class="src">'+esc(p.source_paper)+'</span><span class="qcount" aria-label="Pearl '+(Q.i+1)+' of '+Q.items.length+'">'+(Q.i+1)+' / '+Q.items.length+'</span></div></div>'+
   '<div class="actions2"><button class="btn" data-act="qfNo" style="color:var(--bad)">'+ic('i-x')+'Didn’t know</button><button class="btn primary" data-act="qfYes">'+ic('i-check')+'Knew it</button></div>'+swipeTip('Swipe left if you didn’t know it, right if you did');
  swipeCard($('.card',el),function(d){return d>0?{t:'Knew it',c:'ok',run:ACT.qfYes}:{t:'Didn’t know',c:'bad',run:ACT.qfNo}})}
ACT.qfYes=function(at){fly($('#qf .card'),1,fromAt(at),'qf');var Q=S.pearls.qf,it=Q.items[Q.i];if(Q.sg)sgAdd('p',String(it.id));Q.knew++;Q.i++;bump(1,{k:'pearls',key:'pearls:'+(it.system||'Pearls'),t:it.system||'Pearls',n:1});qfDraw();arrive($('#qf .card'))};
ACT.qfNo=function(at){fly($('#qf .card'),-1,fromAt(at),'qf');var Q=S.pearls.qf,it=Q.items[Q.i];if(Q.sg)sgAdd('p',String(it.id));Q.again++;Q.items.push(it);Q.i++;bump(1,{k:'pearls',key:'pearls:'+(it.system||'Pearls'),t:it.system||'Pearls',n:1});qfDraw();arrive($('#qf .card'))};
ACT.qfAgain=function(){S.pearls.qf=null;qfLoad()};

/* ---------------- Guidelines ---------------- */
/* A tab of Topics (?v=topics&kind=guidelines): specialty tiles naming their guidelines, then one specialty (&spec=). `short` and `brief`
   are the page's own heading and issuer line (portal/guidelines.py); the full title stays searchable and is the row's tooltip. */
function guidelines(){return D.articles.filter(isGuideline)}
function gName(a){return a.short||a.title}
function gSort(a,b){return gName(a).localeCompare(gName(b))}
function guidelineRow(a,inSpec){return '<button class="row" style="--c:'+color(a.system)+'" data-guideline="'+esc(a.id)+'" title="'+esc(a.title)+'"><span class="stripe"></span><span class="rb"><div class="t serif">'+esc(gName(a))+'</div><div class="m"><span>'+(inSpec===true?esc(a.subtopic||a.system):esc(a.system)+(a.subtopic&&a.subtopic!==a.system?' › '+esc(a.subtopic):''))+'</span>'+(a.brief||a.year?'<span>'+esc(a.brief||a.year)+'</span>':'')+'</div></span><span class="r">'+(BM.items['guideline:'+a.file_name]?ic('i-bmf','color:var(--accent)'):'')+ic('i-right','color:var(--muted)')+'</span></button>'}
function gSpec(){var s=new URL(location).searchParams.get('spec')||'';return guidelines().some(function(a){return a.system===s})?s:''}
function gTile(s,rows){var n=rows.length,more=n-TILE_MAX;if(more<2)more=0;rows=rows.slice().sort(gSort);
  return '<button class="sys names" style="--c:'+color(s)+'" data-go="topics" data-pkind="guidelines" data-pspec="'+esc(s)+'" aria-label="'+esc(s)+', '+n+' guideline'+(n===1?'':'s')+'"><span class="hd"><span class="sw"></span>'+esc(s)+'</span>'+
   '<span class="tnames plain">'+rows.slice(0,more?TILE_MAX:n).map(function(a){return '<span class="tn">'+esc(gName(a))+'</span>'}).join('')+(more?'<span class="tn more">'+more+' more</span>':'')+'</span>'+
   '<span class="nums"><span><b>'+n+'</b> guideline'+(n===1?'':'s')+'</span></span></button>'}
function gLanding(){var all=guidelines();
  return kindSwitch('guidelines')+(all.length?'<div class="toolbar"><label class="input">'+ic('i-search')+'<input id="tq" placeholder="Search guidelines" value="'+esc(S.topics.q)+'" aria-label="Search guidelines"></label></div>'+
   '<div class="sysgrid notes" id="tsys"'+(norm(S.topics.q)?' hidden':'')+'>'+keysBy(count(all,'system')).map(function(s){return gTile(s,all.filter(function(a){return a.system===s}))}).join('')+'</div><p class="count-line" id="tcount"></p><div id="tlist"></div>':
   '<div class="card empty">No guidelines yet.</div>')}
function gSpecPage(s){var rows=guidelines().filter(function(a){return a.system===s}).sort(gSort);
  return kindSwitch('guidelines')+'<div class="crumbs"><button data-go="topics" data-pkind="guidelines">Guidelines</button>›<span>'+esc(s)+'</span></div><h1 class="pt">'+esc(s)+'</h1><p class="psub">'+rows.length+' guideline'+(rows.length===1?'':'s')+'</p>'+
   '<div class="card list">'+rows.map(function(a){return guidelineRow(a,true)}).join('')+'</div>'}
function gList(){var q=norm(S.topics.q),el=$('#tlist'),ts=$('#tsys');if(!el)return;if(ts)ts.hidden=!!q;
  if(!q){el.innerHTML='';$('#tcount').textContent='';return}
  var rows=guidelines().filter(function(a){return q.split(' ').every(function(w){return norm(gName(a)+' '+a.title+' '+a.system+' '+a.subtopic+' '+(a.brief||'')+' '+a.journal).indexOf(w)>-1})}).sort(gSort);
  $('#tcount').textContent=rows.length+' guideline'+(rows.length===1?'':'s');
  el.innerHTML=rows.length?'<div class="card list">'+rows.map(guidelineRow).join('')+'</div>':'<div class="card empty">No guidelines match.</div>'}
function strengthTag(s){return /strong|^1|high|recommend(ed)? for/i.test(s)?'ok':/weak|cond|^2|low|suggest/i.test(s)?'warn':'neu'}
/* Interactive guideline page (guideline_bundles/): fills the slide-over and scrolls itself, so its own sticky bars, contents sheet and
   swipe work as designed. Sandboxed without allow-same-origin like the topic frame; hcBridge is NOT used (its #anchor handling would fight the page). */
var GF={el:null,n:0};
function mountGuidelinePage(html,title){
  var th=document.documentElement.dataset.theme==='dark'?'dark':'light',f=document.createElement('iframe'),
  doc=String(html).replace(/<html([^>]*)>/i,function(m,a){return '<html'+a+' data-theme="'+th+'" data-embedded="">'}).replace(/<head[^>]*>/i,function(m){return m+NOTE_FONTS});
  f.className='glframe';f.title=title||'Guideline';f.setAttribute('sandbox','allow-scripts allow-popups allow-popups-to-escape-sandbox');f.setAttribute('referrerpolicy','no-referrer');
  var b=$('#readerBody');b.innerHTML='';b.appendChild(f);GF.el=f;f.srcdoc=doc}
function postGuidelineTheme(){if(GF.el&&GF.el.contentWindow)try{GF.el.contentWindow.postMessage({hcTheme:document.documentElement.dataset.theme==='dark'?'dark':'light'},'*')}catch(e){}}
window.addEventListener('message',function(e){if(GF.el&&e.source===GF.el.contentWindow&&e.data&&e.data.glEsc)closeReader()});
function openGuideline(a){if(!a)return;var ref='guideline:'+a.file_name,tok=GF.n+1;
  var top=bmBtn(ref,{kind:'guideline',title:a.title,system:a.system,type:a.type,locator:{file_name:a.file_name,system:a.system,type:a.type}})+(a.doi?'<a class="btn sm" href="'+esc(a.doi)+'" target="_blank" rel="noopener">'+ic('i-ext')+'Source</a>':'')+
   '<a class="btn sm" href="/export/print?kind=guideline&file_name='+encodeURIComponent(a.file_name)+'&title='+encodeURIComponent(a.title)+'" target="_blank" rel="noopener">'+ic('i-print')+'Print</a>';
  var head=pill(a.system,a.subtopic!==a.system?a.subtopic:'')+' <span class="tag acc">Guideline</span><h1 class="rt">'+esc(a.title)+'</h1>';
  openReader(top,head+'<div class="empty">Loading…</div>','guideline',a.id);if(a.page)$('#reader').classList.add('gl');
  grab(guideURL(a)).then(function(d){
    if(tok!==GF.n)return;                       /* something else was opened (or the panel closed) meanwhile */
    if(d.html){mountGuidelinePage(d.html,a.title);return}
    $('#reader').classList.remove('gl');
    if(d.error||d.detail){$('#readerBody').innerHTML=head+'<div class="card empty">'+esc(d.error||d.detail)+'</div>';return}
    var meta=[];if(d.issuing_bodies&&d.issuing_bodies.length)meta.push(d.issuing_bodies.join(', '));if(d.year||a.year)meta.push(d.year||a.year);if(d.consensus_method)meta.push(trunc(d.consensus_method,60));
    var h=head+'<div class="rmeta">'+meta.map(function(m){return '<span>'+esc(m)+'</span>'}).join('')+'</div>';
    if(d.one_line_summary){var ol=String(d.one_line_summary).trim();if(/^- /.test(ol))ol=ol.replace(/ - /g,'\n- ');h+='<div class="callout"><span class="eyebrow">Bottom line</span><div class="prose" style="font-size:17px;line-height:1.55">'+md(ol)+'</div></div>'}
    var kp=(d.key_pearls||[]).filter(Boolean);if(kp.length)h+='<div class="callout" style="background:var(--surface-2);border-color:var(--line)"><span class="eyebrow" style="color:var(--muted)">Key pearls</span><ul>'+kp.slice(0,6).map(function(p){return '<li>'+mdi(p)+'</li>'}).join('')+'</ul></div>';
    var blocks=d.recommendation_blocks||[];
    if(blocks.length){h+='<h2 style="font-size:19px;margin:26px 0 12px">Recommendations <span class="mono muted" style="font-size:13px;font-weight:400">'+blocks.length+' sections</span></h2>';
      blocks.forEach(function(b,i){h+='<section class="card rec-block"><h3><span class="n">'+('0'+(i+1)).slice(-2)+'</span>'+esc(b.topic||'Section')+'</h3>'+(b.narrative?'<p class="nar">'+mdi(trunc(b.narrative,600))+'</p>':'')+
        (b.recommendations||[]).map(function(r){var bd=[];if(r.strength)bd.push('<span class="tag '+strengthTag(r.strength)+'">'+esc(r.strength)+'</span>');if(r.evidence_grade)bd.push('<span class="tag info">'+esc(r.evidence_grade)+'</span>');
          return '<div class="rec"><span class="tick">'+ic('i-check')+'</span><div class="st">'+mdi(r.statement)+(bd.length?'<div class="bd">'+bd.join('')+'</div>':'')+'</div></div>'}).join('')+'</section>'})}
    var bp=d.bedside_protocol;if(bp&&((Array.isArray(bp)&&bp.length)||(!Array.isArray(bp)&&typeof bp==='object'&&Object.keys(bp).length)||typeof bp==='string'))h+='<h2 style="font-size:19px;margin:26px 0 12px">Bedside protocol</h2><div class="prose">'+renderAny(bp)+'</div>';
    h+='<details class="full"><summary>Full structured summary</summary><div class="prose" style="padding-bottom:16px">'+md(d.markdown)+'</div></details>';
    $('#readerBody').innerHTML=h;mathify($('#readerBody'))}).catch(function(){if(tok===GF.n)$('#readerBody').innerHTML=head+LOST})}
var LOST='<div class="card empty" role="alert">This did not load. Check your connection, close this and open it again.</div>';

/* ---------------- Saved ---------------- */
VIEWS.saved=function(){var items=Object.keys(BM.items||{}).map(function(k){return BM.items[k]}).sort(function(a,b){return (b.added_at||'').localeCompare(a.added_at||'')});
  var label={note:'Theory topics',flashcard:'Flashcards',pearl:'Pearls',guideline:'Guidelines',trial:'Trials',condensed:'Condensed trials'};
  var h='<span class="eyebrow">Your library</span><h1 class="pt">Saved</h1><p class="psub">'+items.length+' item'+(items.length===1?'':'s')+', synced to your account</p>';
  if(!items.length)return h+'<div class="card empty">Nothing saved yet. Use the bookmark button on any topic, card, pearl, guideline or trial</div>';
  Object.keys(label).forEach(function(k){var g=items.filter(function(i){return i.kind===k});if(!g.length)return;
    h+='<h2 class="sec">'+label[k]+' <span class="mono muted" style="font-size:13px">'+g.length+'</span></h2><div class="card list">'+g.map(savedRow).join('')+'</div>'});
  return h};
AFTER.saved=function(){var ids=Object.keys(BM.items||{}).filter(function(k){return k.indexOf('pearl:')===0&&(BM.items[k].title||'').length<=300}).map(function(k){return k.slice(6)}).slice(0,50);if(!ids.length)return;
  pearlsApi({limit:50,ids:ids.join(',')}).then(function(r){(r.pearls||[]).forEach(function(p){var b=document.querySelector('.srow [data-ref="'+CSS.escape('pearl:'+p.id)+'"] .t');if(b&&S.view==='saved')b.innerHTML=mdi(p.pearl)})}).catch(function(){})};
function savedRow(i){return '<div class="srow"><button class="row" style="--c:'+color(i.system)+'" data-ref="'+esc(i.ref)+'"><span class="stripe"></span><span class="rb"><div class="t'+(i.kind==='pearl'?' serif':'')+'">'+esc(i.title)+'</div><div class="m"><span>'+esc(i.system||'')+'</span></div></span><span class="r">'+ic('i-right','color:var(--muted)')+'</span></button>'+
  '<button class="unsave" data-unsave="'+esc(i.ref)+'" aria-label="Remove from Saved" title="Remove from Saved">'+ic('i-bmf')+'</button></div>'}

/* ---------------- Trials ---------------- */
/* Unified trials (hackccm.trial/v1): list rows with a result pip (A), reader with visual abstract (B),
   outcome forest plot (C) and applies-to / does-not-mean (G). */
function trName(t){return t.acronym||t.trial_name||t.title||t.name||''}
function trKey(t){return t.id||t.slug||t.name}
var RES_LABEL={positive:'Positive',neutral:'Neutral',harm:'Harm',mixed:'Mixed',association:'Association'};
function resLab(r){return RES_LABEL[r]||r||'—'}
function uResTag(r){return r==='harm'?'bad':r==='positive'?'ok':r==='mixed'?'warn':r==='association'?'info':'neu'}
function fmtN(v){v=Number(v);return isFinite(v)?(Math.abs(v)>=100?v.toFixed(0):Math.abs(v)>=10?v.toFixed(1):v.toFixed(2)):''}
function effStr(m,v,ci){return esc(m)+' '+fmtN(v)+(ci?' ('+fmtN(ci[0])+'–'+fmtN(ci[1])+')':'')}
/* log-scale position (0–100%) */
function lscale(lo,hi){var a=Math.log(lo),b=Math.log(hi);return function(v){return Math.max(0,Math.min(100,(Math.log(Math.max(v,1e-6))-a)/(b-a)*100))}}
var PIP=lscale(0.5,2);
function pip(p){if(!p)return '';
  var l=PIP(p.lo),r=PIP(p.hi),x=PIP(p.v),lab=p.m+' '+fmtN(p.v)+' ('+fmtN(p.lo)+'–'+fmtN(p.hi)+')'+(p.src==='reported'?', reported':', from event counts');
  return '<span class="pipw"><span class="pip" role="img" aria-label="Primary outcome '+esc(lab)+'" title="'+esc(lab)+'"><i class="track"></i><i class="one-line"></i><i class="ci'+(p.lo>1||p.hi<1?' sig':'')+(p.lo<0.5?' cl':'')+(p.hi>2?' cr':'')+'" style="left:'+l+'%;width:'+Math.max(r-l,1)+'%"></i><i class="pt'+(p.src==='reported'?' hollow':'')+(p.lo>1||p.hi<1?' sig':'')+'" style="left:'+x+'%"></i></span><span class="pipv" aria-hidden="true">'+esc(p.m)+' '+fmtN(p.v)+' ('+fmtN(p.lo)+'–'+fmtN(p.hi)+')</span></span>'}

VIEWS.trials=function(){var T=S.trials,src=D.trials,areas=count(src,'area'),res=count(src,'result');
  return '<span class="eyebrow">Evidence</span><h1 class="pt">Landmark trials</h1><p class="psub">The trials that shaped ICU practice: who was studied, what was compared, what happened and the line to remember.</p>'+
   '<div class="toolbar"><label class="input">'+ic('i-search')+'<input id="trQ" placeholder="Search trials, drugs, outcomes" value="'+esc(T.q)+'" aria-label="Filter trials"></label>'+
   '<select class="sel" id="trSpec" aria-label="Area"><option value="">All areas</option>'+keysBy(areas).map(function(s){return '<option value="'+esc(s)+'"'+(T.spec===s?' selected':'')+'>'+esc(s)+' ('+areas[s]+')</option>'}).join('')+'</select>'+
   '<select class="sel" id="trRes" aria-label="Result"><option value="">All results</option>'+['positive','neutral','mixed','harm','association'].filter(function(k){return res[k]}).map(function(s){return '<option value="'+s+'"'+(T.res===s?' selected':'')+'>'+resLab(s)+' ('+res[s]+')</option>'}).join('')+'</select>'+
   '<select class="sel" id="trSort" aria-label="Sort"><option value="new"'+(T.sort!=='n'&&T.sort!=='az'?' selected':'')+'>Newest</option><option value="n"'+(T.sort==='n'?' selected':'')+'>Largest</option><option value="az"'+(T.sort==='az'?' selected':'')+'>A–Z</option></select></div>'+
   '<div id="trList"></div>'};
AFTER.trials=function(){var T=S.trials;
  $('#trQ').addEventListener('input',function(e){T.q=e.target.value;T.limit=40;trList()});
  $('#trSpec').onchange=function(e){T.spec=e.target.value;T.limit=40;trList()};$('#trRes').onchange=function(e){T.res=e.target.value;T.limit=40;trList()};
  $('#trSort').onchange=function(e){T.sort=e.target.value;trList()};trList()};
function trList(){var T=S.trials,q=norm(T.q);
  var src=D.trials.filter(function(t){return (!T.spec||t.area===T.spec)&&(!T.res||t.result===T.res)&&(!q||norm(t.acronym+' '+t.title+' '+(t.one_liner||'')+' '+(t.kw||'')+' '+(t.arms||[]).join(' ')+' '+t.subtopic).indexOf(q)>-1)});
  src.sort(T.sort==='n'?function(a,b){return (b.n||0)-(a.n||0)}:T.sort==='az'?function(a,b){return trName(a).localeCompare(trName(b))}:function(a,b){return (b.year||0)-(a.year||0)||trName(a).localeCompare(trName(b))});
  $('#trList').innerHTML='<p class="count-line">'+src.length+' trials · each plot is the primary outcome as a ratio; the vertical line is 1, no difference</p>'+(src.length?'<div class="card list">'+src.slice(0,T.limit).map(trRow).join('')+'</div>':'<div class="card empty">No trials match.</div>')+
   (src.length>T.limit?'<div style="display:flex;justify-content:center;padding:16px"><button class="btn" id="trMore">Show more</button></div>':'');var m=$('#trMore');if(m)m.onclick=function(){T.limit+=40;trList()}}
function trRow(t){var arms=(t.arms||[]).filter(Boolean);
  return '<button class="row tr-row" style="--c:'+color(t.system)+'" data-trial="'+esc(t.id)+'"><span class="stripe"></span><span class="rb"><div class="t clamp"><b>'+esc(trName(t))+'</b>'+(t.year?' <span class="muted">'+t.year+'</span>':'')+(t.title&&t.title!==t.acronym?'<span class="tr-title"> · '+esc(t.title)+'</span>':'')+'</div>'+
   (arms.length===2?'<div class="tr-vs">'+esc(arms[0])+' <span class="muted">vs</span> '+esc(arms[1])+'</div>':'')+(t.one_liner?'<div class="one clamp">'+esc(t.one_liner)+'</div>':'')+
   '<div class="m"><span class="tag '+uResTag(t.result)+'">'+resLab(t.result)+'</span>'+(t.status==='draft'?'<span class="tag" title="Not matched in PubMed; visible to admins only">Draft</span>':'')+'<span>'+esc(t.area)+'</span>'+(t.type&&t.type!=='RCT'?'<span>'+esc(t.type)+'</span>':'')+(t.n?'<span>n = '+Number(t.n).toLocaleString()+'</span>':'')+'</div></span>'+
   '<span class="r">'+pip(t.pip)+'</span></button>'}

/* ---- reader ---- */
function openTrial(key){openReader('','<div class="empty">Loading…</div>','trial',key);
  var tok=GF.n;grab(trialURL(key)).then(function(d){if(tok!==GF.n)return;if(d.error||d.detail){$('#readerBody').innerHTML='<div class="card empty">'+esc(d.error||d.detail)+'</div>';return}
    renderTrial(d)}).catch(function(){if(tok===GF.n)$('#readerBody').innerHTML=LOST})}
function renderTrial(d){var c=d.citation||{},v=d.verdict||{},tx=d.taxonomy||{};
  setReaderTop(bmBtn('trial:'+d.id,{kind:'trial',title:trName(d)+(d.year?' ('+d.year+')':''),system:tx.system||'General',type:(d.design||{}).type||'Trial',locator:{slug:d.id}})+(c.doi?'<a class="btn sm" href="'+esc(doi(c.doi))+'" target="_blank" rel="noopener">'+ic('i-ext')+'Source</a>':''));
  var h=pill(tx.area||tx.system,tx.subtopic&&tx.subtopic!==tx.area?tx.subtopic:'')+' <span class="tag '+uResTag(v.result)+'">'+resLab(v.result)+'</span>'+(d.status==='draft'?' <span class="tag" title="Not matched in PubMed; visible to admins only">Draft</span>':'')+
    '<h1 class="rt">'+esc(trName(d))+(d.year?' <span class="muted" style="font-weight:400">'+d.year+'</span>':'')+'</h1>'+(d.title&&d.title!==d.acronym?'<p class="tr-sub serif">'+esc(d.title)+'</p>':'')+
    '<div class="rmeta">'+[c.journal,c.first_author,c.registration].filter(Boolean).map(function(x){return '<span>'+esc(trunc(x,60))+'</span>'}).join('')+'</div>';
  h+=visualAbstract(d)+forest(d)+appliesBlock(d);
  var rc=d.recall||{};if((rc.numbers||[]).length)h+='<div class="tr-sec"><span class="eyebrow">Numbers to remember</span><ul class="tr-nums">'+rc.numbers.map(function(x){return '<li>'+mdi(x)+'</li>'}).join('')+'</ul></div>';
  var ap=d.appraisal||{};if(ap.summary||(ap.strengths||[]).length||(ap.limitations||[]).length)h+='<div class="tr-sec"><span class="eyebrow">Appraisal'+(ap.rating?' · '+esc(ap.rating):'')+'</span>'+(ap.summary?'<p>'+mdi(ap.summary)+'</p>':'')+
    '<div class="tr-two">'+((ap.strengths||[]).length?'<div><h4>Strengths</h4><ul>'+ap.strengths.map(function(x){return '<li>'+mdi(x)+'</li>'}).join('')+'</ul></div>':'')+((ap.limitations||[]).length?'<div><h4>Limitations</h4><ul>'+ap.limitations.map(function(x){return '<li>'+mdi(x)+'</li>'}).join('')+'</ul></div>':'')+'</div></div>';
  var rel=((d.context||{}).related||[]).filter(function(r){return r.name});if(rel.length)h+='<div class="tr-sec"><span class="eyebrow">Related trials</span><div class="chips">'+rel.map(function(r){var known=r.id&&D.trials.some(function(t){return t.id===r.id});return known?'<button class="chip" data-trial="'+esc(r.id)+'" title="'+esc(r.relation||'')+'">'+esc(r.name)+'</button>':'<span class="chip" title="'+esc(r.relation||'')+'">'+esc(r.name)+'</span>'}).join('')+'</div></div>';
  if((d.sections||[]).length)h+='<div class="prose tr-prose">'+d.sections.map(function(s){return '<h2>'+esc(s.heading)+'</h2>'+md(s.md)}).join('')+'</div>';
  h+=sourceNote(d);$('#readerBody').innerHTML=h;mathify($('#readerBody'))}

function hasData(o){var e=o.effect||{};return !!(o.plot||(o.a&&o.a.text)||(o.b&&o.b.text)||e.text||e.value!=null||e.p)}
function primaryOf(d){var p=(d.outcomes||[]).filter(function(o){return o.role==='primary'&&hasData(o)});return p.filter(function(o){return !o.adjusted})[0]||p[0]||null}
/* B: visual abstract */
function visualAbstract(d){var a=(d.arms||[])[0]||{},b=(d.arms||[])[1]||{},ds=d.design||{},pi=d.pico||{},v=d.verdict||{},p=primaryOf(d);
  var design=[ds.type,(ds.features||[]).slice(0,3).join(', '),ds.n?'n = '+Number(ds.n).toLocaleString():'',ds.follow_up?trunc(ds.follow_up,40):''].filter(Boolean).join(' · ');
  var h='<section class="va card" aria-label="Visual abstract"><div class="va-head"><span class="eyebrow">At a glance</span><span class="muted">'+esc(design)+'</span></div><div class="va-grid">'+
    '<div class="va-cell"><span class="va-k">Who</span><p>'+esc(trunc(pi.population||ds.setting||'—',220))+'</p></div>'+
    '<div class="va-cell"><span class="va-k">Compared</span><div class="va-arms"><div class="va-arm a"><b>'+esc(a.label||'Intervention')+'</b>'+(a.n?'<span class="mono">n = '+Number(a.n).toLocaleString()+'</span>':'')+'</div><span class="va-vs">vs</span><div class="va-arm b"><b>'+esc(b.label||'Control')+'</b>'+(b.n?'<span class="mono">n = '+Number(b.n).toLocaleString()+'</span>':'')+'</div></div></div>';
  if(p){var bars='';if(p.a&&p.b&&p.a.pct!=null&&p.b.pct!=null){bars='<div class="va-bars" role="img" aria-label="'+esc(a.label+' '+p.a.pct+'%, '+b.label+' '+p.b.pct+'%')+'">'+[['a',a,p.a],['b',b,p.b]].map(function(x){return '<div class="va-bar '+x[0]+'"><span class="va-bl">'+esc(trunc(x[1].label||x[0],26))+'</span><span class="va-track"><i style="width:'+Math.max(Math.min(x[2].pct,100),0.5)+'%"></i></span><span class="va-bv mono">'+x[2].pct+'%</span></div>'}).join('')+'</div>'}
      else if((p.a&&p.a.text)||(p.b&&p.b.text)){bars='<div class="va-txt"><div><span class="va-dot a"></span>'+esc(a.label||'A')+': <b>'+esc(p.a.text||'—')+'</b></div><div><span class="va-dot b"></span>'+esc(b.label||'B')+': <b>'+esc(p.b.text||'—')+'</b></div></div>'}
    var e=p.effect||{},es=e.text||(e.value!=null&&e.measure?effStr(e.measure,e.value,e.ci):'');
    h+='<div class="va-cell va-wide"><span class="va-k">Primary outcome</span><p class="va-o">'+esc(p.name)+'</p>'+bars+((es||e.p)?'<p class="va-eff mono">'+esc(es)+(e.p?(es?' · ':'')+'p '+(/^[<>=]/.test(e.p)?'':'= ')+esc(e.p):'')+'</p>':'')+'</div>'}
  return h+'</div>'+(v.one_liner?'<p class="va-line serif">'+esc(v.one_liner)+'</p>':'')+'</section>'}

/* C: outcome forest plot (HTML-positioned so it reflows without measuring) */
function forest(d){var a=(d.arms||[])[0]||{},b=(d.arms||[])[1]||{},os=(d.outcomes||[]).filter(function(o){return o.name&&hasData(o)});if(!os.length)return '';
  var pl=os.filter(function(o){return o.plot&&o.plot.ci}),lo=1,hi=1;pl.forEach(function(o){lo=Math.min(lo,o.plot.ci[0]);hi=Math.max(hi,o.plot.ci[1])});
  lo=Math.max(0.05,lo/1.25);hi=Math.min(20,hi*1.25);var sc=lscale(lo,hi),ticks=[0.05,0.1,0.2,0.25,0.33,0.5,0.67,0.8,1,1.25,1.5,2,3,4,5,10,20].filter(function(t){return t>=lo&&t<=hi});
  if(ticks.length>7)ticks=ticks.filter(function(t){return [0.1,0.25,0.5,1,2,4,10].indexOf(t)>-1});else if(ticks.length>5)ticks=ticks.filter(function(t){return [0.33,0.8,1.25,3].indexOf(t)<0});
  var role={primary:'Primary',secondary:'Secondary',safety:'Safety'};
  var rows=os.map(function(o){var p=o.plot,e=o.effect||{},cell='',val='';
    if(p){var l=sc(p.ci[0]),r=sc(p.ci[1]),x=sc(p.value),sig=p.ci[0]>1||p.ci[1]<1,lab=effStr(p.measure,p.value,p.ci)+(p.source==='computed'?' from event counts':' as reported');
      cell='<div class="fp-plot" style="--one:'+sc(1)+'%" title="'+esc(lab)+'"><i class="fp-ci'+(sig?' sig':'')+'" style="left:'+l+'%;width:'+Math.max(r-l,0.6)+'%"></i><i class="fp-pt'+(p.source==='reported'?' hollow':'')+(sig?' sig':'')+'" style="left:'+x+'%"></i></div>';
      val='<span class="mono">'+effStr(p.measure,p.value,p.ci)+'</span>'}
    else cell='<div class="fp-plot empty"><span class="muted">'+(e.measure&&!/^(HR|OR|RR)$/.test(e.measure)?esc(e.measure)+' (not a ratio)':'no ratio')+'</span></div>';
    var et=e.text||(e.value!=null&&e.measure?effStr(e.measure,e.value,e.ci):'');
    if(et&&(!p||p.source==='computed'||et.indexOf(fmtN(p.value))<0))val+=(val?'<br>':'')+'<span class="muted">'+esc(trunc(et,48))+'</span>';
    if(e.p)val+=(val?'<br>':'')+'<span class="muted mono">p '+(/^[<>=]/.test(e.p)?'':'= ')+esc(e.p)+'</span>';
    var arms=(o.a&&o.a.text)||(o.b&&o.b.text)?'<div class="fp-arms mono"><span class="va-dot a"></span>'+esc(trunc(o.a.text||'—',28))+' <span class="va-dot b"></span>'+esc(trunc(o.b.text||'—',28))+'</div>':'';
    return '<div class="fp-row"><div class="fp-name"><span class="tag '+(o.role==='primary'?'acc':'neu')+'">'+(role[o.role]||'Outcome')+'</span> '+esc(o.name)+(o.adjusted?' <span class="muted">(adjusted)</span>':'')+arms+'</div>'+cell+'<div class="fp-val">'+(val||'<span class="muted">—</span>')+'</div></div>'}).join('');
  var axis='<div class="fp-row fp-axis" aria-hidden="true"><div></div><div class="fp-plot">'+ticks.map(function(t){return '<span class="fp-tick'+(t===1?' one':'')+'" style="left:'+sc(t)+'%">'+t+'</span>'}).join('')+'</div><div></div></div>'+
    '<div class="fp-row fp-dir" aria-hidden="true"><div></div><div class="fp-plot"><span style="left:0">← lower</span><span style="right:0">higher →</span></div><div></div></div>';
  return '<section class="tr-sec fp" aria-label="Outcomes"><span class="eyebrow">Outcomes · '+esc(a.label||'A')+' vs '+esc(b.label||'B')+'</span>'+'<div class="fp-guide">'+rows+(pl.length?axis:'')+'</div>'+
    (pl.length?'<p class="fp-key muted"><span class="fp-k"><i class="fp-pt"></i> risk ratio from event counts</span><span class="fp-k"><i class="fp-pt hollow"></i> ratio as reported (HR/OR)</span><span>Ratios compare '+esc(a.label||'A')+' with '+esc(b.label||'B')+'; teal intervals exclude 1. Whether lower is better depends on the outcome.</span></p>':'')+'</section>'}

/* G: who it applies to / what it does not mean */
function appliesBlock(d){var v=d.verdict||{},dn=(v.does_not_mean||[]).filter(Boolean),cv=(v.caveats||[]).filter(Boolean);
  var h=v.bottom_line?'<div class="callout"><span class="eyebrow">Bottom line</span><div class="serif" style="font-size:18px">'+mdi(v.bottom_line)+'</div></div>':'';
  if(!v.applies_to&&!dn.length&&!cv.length)return h;
  return h+'<section class="tr-two tr-g"><div class="g-yes"><span class="eyebrow">Applies to</span><p>'+(v.applies_to?mdi(v.applies_to):'<span class="muted">Not stated</span>')+'</p></div>'+
    '<div class="g-no"><span class="eyebrow">Does not mean</span>'+(dn.length?'<ul>'+dn.map(function(x){return '<li>'+mdi(x)+'</li>'}).join('')+'</ul>':'<p class="muted">Not stated</p>')+'</div></section>'+
    (cv.length?'<div class="tr-sec"><span class="eyebrow">Before you apply it</span><ul>'+cv.map(function(x){return '<li>'+mdi(x)+'</li>'}).join('')+'</ul></div>':'')}
function sourceNote(d){var c=d.citation||{},pv=d.provenance||{},chk={pubmed:'Outcome numbers checked against the PubMed abstract'+(pv.pmid?' (PMID '+esc(pv.pmid)+')':''),reviewed:'Corrected in editorial review',source:'As summarised from the source collection'}[pv.check||'source'];
  return '<footer class="tr-src"><span class="eyebrow">Source</span>'+(c.text?'<p>'+esc(c.text)+'</p>':'')+(c.doi?'<p><a href="'+esc(doi(c.doi))+'" target="_blank" rel="noopener">doi:'+esc(c.doi)+'</a></p>':'')+
    '<p class="muted">'+chk+'.'+(pv.note?' '+esc(pv.note):'')+' Summaries are for study, not clinical decisions; check the original paper.</p></footer>'}

/* ---------------- Reader (slide-over for guidelines/trials) ---------------- */
function openReader(top,body,k,v){hread(k,v);GF.n++;GF.el=null;$('#reader').classList.remove('gl');$('#readerTop').innerHTML=top+'<button class="icon-btn" data-act="closeReader" aria-label="Close" style="margin-left:auto">'+ic('i-x')+'</button>';
  $('#readerBody').innerHTML=body;$('#readerBody').scrollTop=0;$('#reader').classList.add('on');$('#scrim').classList.add('on');setTimeout(function(){var b=$('#readerTop [data-act=closeReader]');if(b)b.focus()},50)}
function closeReader(){var was=!!RD;readerOff();if(was){hsoon();if(S.view==='saved'||S.view==='digest')render()}}
function readerOff(){RD=null;GF.n++;$('#reader').classList.remove('on');if(!$('#palette').classList.contains('on')&&!$('#drawer').classList.contains('on'))$('#scrim').classList.remove('on')}
function openDrawer(){layerOn('drawer',closeDrawer);$('#drawer').classList.add('on');$('#scrim').classList.add('on');$('#menuBtn').setAttribute('aria-expanded','true');setTimeout(function(){$('#drawerClose').focus()},30)}
function closeDrawer(){var d=$('#drawer');if(!d.classList.contains('on'))return;d.classList.remove('on');layerOff('drawer');$('#menuBtn').setAttribute('aria-expanded','false');if(!$('#reader').classList.contains('on')&&!$('#palette').classList.contains('on'))$('#scrim').classList.remove('on')}
ACT.menu=function(){if($('#drawer').classList.contains('on')){closeDrawer();$('#menuBtn').focus()}else openDrawer()};
ACT.closeDrawer=function(){closeDrawer();$('#menuBtn').focus()};
$('#scrim').onclick=function(){closeReader();closePalette();closeDrawer()};
function bmBtn(ref,meta){var on=!!BM.items[ref];return '<button class="btn sm'+(on?' saved':'')+'" data-bm="'+esc(ref)+'" data-meta="'+esc(JSON.stringify(meta))+'">'+ic(on?'i-bmf':'i-bm')+(on?'Saved':'Save')+'</button>'}
function renderAny(v){if(v==null||v==='')return '';if(typeof v==='string')return md(v);if(Array.isArray(v))return '<ul>'+v.map(function(x){return '<li>'+(typeof x==='object'?renderAny(x):mdi(x))+'</li>'}).join('')+'</ul>';
  if(typeof v==='object')return Object.keys(v).map(function(k){var x=v[k];if(x==null||x===''||(Array.isArray(x)&&!x.length))return '';return '<h4>'+esc(k.replace(/_/g,' '))+'</h4>'+renderAny(x)}).join('');return '<p>'+esc(v)+'</p>'}
function setReaderTop(btns){$('#readerTop').innerHTML=btns+'<button class="icon-btn" data-act="closeReader" aria-label="Close" style="margin-left:auto">'+ic('i-x')+'</button>'}
function doi(x){x=String(x||'');return /^https?:/.test(x)?x:'https://doi.org/'+x}
function openRef(ref){var i=ref.indexOf(':'),k=ref.slice(0,i),v=ref.slice(i+1);
  if(k==='paper'||k==='guideline'){var a=D.articles.find(function(x){return x.file_name===v});if(a)openGuideline(a);else toast('Not available');return}
  if(k==='theory'||k==='note'){var n=D.notes.find(function(x){return x.rel===v||x.id===v})||D.pnotes.find(function(x){return x.id===v});if(n){closeReader();go('topic',{id:n.id})}else toast('Not available');return}
  if(k==='deck'){var d=D.decks.find(function(x){return x.id===v});if(d)startCards([d],'review');return}
  if(k==='trial'){openTrial(v);return}
  if(k==='condensed'){var j=v.indexOf(':'),cs=v.slice(0,j),cn=v.slice(j+1),ut=D.trials.find(function(t){return (t.cond||[]).indexOf(cs+'/'+cn)>-1});if(ut)openTrial(ut.id);else toast('Not available');return}
  if(k==='pearl'){openPearl(v,BM.items[ref]);return}
  if(k==='flashcard'){var loc=(BM.items[ref]||{}).locator||{},dk=D.decks.find(function(x){return x.id===loc.deck});if(dk){var c=dk.cards.find(function(x){return x.id===v})||dk.cards[0];openSet({mode:'browse',queue:[{deck:dk,card:c}]})}}}

/* ---------------- Bookmarks ---------------- */
function loadBM(){if(!D.features.bookmarks)return Promise.resolve();return api('/api/bookmarks').then(function(r){BM=r&&r.items?r:{items:{},folders:{}};
  /* saved papers cannot be opened any more (removed 2026-12-25): left out here, still in the account */
  Object.keys(BM.items).forEach(function(k){var i=BM.items[k];if(i.kind!=='paper')return;
    if(guidelines().some(function(a){return 'paper:'+a.file_name===k}))i.kind='guideline';else delete BM.items[k]})}).catch(function(){})}
function toggleBM(ref,meta){if(BM.items[ref])return fetch('/api/bookmarks?ref='+encodeURIComponent(ref),{method:'DELETE',credentials:'same-origin'}).then(function(){delete BM.items[ref];toast('Removed from Saved')});
  return fetch('/api/bookmarks',{method:'POST',credentials:'same-origin',headers:{'Content-Type':'application/json'},body:JSON.stringify(Object.assign({ref:ref},meta))}).then(function(r){return r.json()}).then(function(r){if(r.item){BM.items[ref]=r.item;toast('Saved')}})}

/* ---------------- Command palette ---------------- */
var palSel=0,palItems=[],palT=null;
function openPalette(){layerOn('palette',closePalette);$('#palette').classList.add('on');$('#scrim').classList.add('on');$('#palInput').value='';palSearch('');setTimeout(function(){$('#palInput').focus()},30);
  if(!CL())loadJs('calc').then(function(){var q=$('#palInput').value;if(q&&$('#palette').classList.contains('on'))palSearch(q)},function(){})}
function closePalette(){layerOff('palette');$('#palette').classList.remove('on');if(!$('#reader').classList.contains('on'))$('#scrim').classList.remove('on')}
$('#palInput').addEventListener('input',function(e){clearTimeout(palT);var q=e.target.value;palT=setTimeout(function(){palSearch(q)},110)});
function score(h,w){h=norm(h);var s=0;for(var i=0;i<w.length;i++){var k=h.indexOf(w[i]);if(k<0)return 0;s+=k===0?3:1}return s}
function palSearch(q){var w=norm(q).split(' ').filter(Boolean),G=[];
  var take=function(arr,fn,lim){return arr.map(function(x){return [score(fn(x),w),x]}).filter(function(p){return p[0]}).sort(function(a,b){return b[0]-a[0]}).slice(0,lim).map(function(p){return p[1]})};
  if(!w.length){G.push({g:'Jump to',items:NAV.filter(function(n){return n.id&&navOn(n)}).map(function(n){return {t:n.label,s:'',run:function(){go(n.id)}}}).concat(extraJumps())})}
  else{var nt=take(D.notes,function(n){return n.title+' '+n.subtopic+' '+n.system},6);if(nt.length)G.push({g:'Topics',items:nt.map(function(n){return {t:n.title,s:n.system,run:function(){go('topic',{id:n.id})}}})});
  var pn=take(D.pnotes,function(n){return n.title+' '+n.system},4);if(pn.length)G.push({g:'Practical',items:pn.map(function(n){return {t:n.title,s:n.system,run:function(){go('topic',{id:n.id})}}})});
    if(take([ECMOJ],function(x){return x.t+' simulator crrt'},1).length)G.push({g:'Trainer',items:[ECMOJ]});
    var L=CL();if(L){var cc=take(L.CALCS,function(c){return c.title+' '+c.blurb+' '+cvGroupsOf(c).join(' ')},5);if(cc.length)G.push({g:'Calculators',items:cc.map(function(c){return {t:c.title,s:cvGroupsOf(c)[0],run:function(){calcOpen(c.id,$('#calcBtn'))}}})})}
    var dk=take(D.decks,function(d){return d.title+' '+d.specialty+' '+(d.subtopics||[]).join(' ')},3);if(dk.length)G.push({g:'Flashcard decks',items:dk.map(function(d){return {t:d.title,s:d.cards.length+' cards',run:function(){startCards([d],'review')}}})});
    var mt={};D.mcqs.forEach(function(x){var k=x.s+'|'+x.t;mt[k]=(mt[k]||0)+1});var mk=take(Object.keys(mt),function(k){return k.replace('|',' ')},3);if(mk.length)G.push({g:'MCQs',items:mk.map(function(k){var p=k.split('|');return {t:p[1],s:mt[k]+' MCQs',run:function(){startMcq(pickMcqs({spec:p[0],topic:p[1],n:20,filter:'all'}),'tutor')}}})});
    var gl=take(guidelines(),function(a){return gName(a)+' '+a.title+' '+a.subtopic},4);if(gl.length)G.push({g:'Guidelines',items:gl.map(function(a){return {t:gName(a),s:a.system,run:function(){openGuideline(a)}}})});
    if(D.features.pearls)G.push({g:'Pearls',items:[{t:'Search pearls for “'+q+'”',s:'↵',run:function(){S.pearls.q=q;S.pearls.mode='grid';S.pearls.items=[];go('pearls')}}]});
    var tr=take(D.trials,function(t){return trName(t)+' '+(t.title||'')+' '+(t.one_liner||'')+' '+(t.kw||t.keywords_str||'')},3);if(tr.length)G.push({g:'Trials',items:tr.map(function(t){return {t:trName(t)+(t.year?' ('+t.year+')':''),s:t.result?resLab(t.result):t.result_category,run:function(){openTrial(trKey(t))}}})})}
  palItems=[];var h='';G.forEach(function(g){h+='<div class="pal-group">'+g.g+'</div>';g.items.forEach(function(it){h+='<button class="pal-item" role="option" data-pi="'+palItems.length+'"><span class="pt">'+esc(it.t)+'</span><span class="ps">'+esc(it.s)+'</span></button>';palItems.push(it)})});
  $('#palRes').innerHTML=h||'<div class="empty">No matches.</div>';palSel=0;palMark()}
function palMark(){$$('.pal-item').forEach(function(b,i){b.setAttribute('aria-selected',i===palSel);if(i===palSel)b.scrollIntoView({block:'nearest'})})}
$('#palRes').addEventListener('click',function(e){var b=e.target.closest('.pal-item');if(b){var it=palItems[+b.dataset.pi];closePalette();it.run()}});

/* ---------------- Calculators overlay (registry + engine live in calculators.js; nothing here is stored or sent) ---------------- */
var CV={open:false,id:'',q:'',vals:{},og:{},opener:null,last:null};
function CL(){return window.HC_CALCS||null}
function cvRecent(){try{var r=JSON.parse(localStorage.getItem('hc2-calc-recent')||'[]');return Array.isArray(r)?r.filter(function(x){return typeof x==='string'}).slice(0,5):[]}catch(e){return []}}
function cvPush(id){var r=[id].concat(cvRecent().filter(function(x){return x!==id})).slice(0,5);try{localStorage.setItem('hc2-calc-recent',JSON.stringify(r))}catch(e){}}
function cvGroupsOf(c){var L=CL();return c.groups.map(L.groupLabel)}
function cvMatches(q){var L=CL();if(!L)return [];var w=norm(q).split(' ').filter(Boolean);
  return L.CALCS.filter(function(c){if(!w.length)return true;var h=norm(c.title+' '+c.blurb+' '+cvGroupsOf(c).join(' '));return w.every(function(x){return h.indexOf(x)>-1})})}
function calcOpen(id,opener){
  if(CV.open){if(id)calcSelect(id);return}
  CV.opener=opener||document.activeElement;CV.open=true;$('#calc').hidden=false;document.documentElement.classList.add('calc-open');
  layerOn('calc',calcClose);
  var show=function(){if(!CV.open)return;calcShell();var L=CL();
  if(L&&id&&L.byId(id))calcSelect(id);else if(L&&CV.id&&matchMedia('(min-width:861px)').matches)calcSelect(CV.id);
  setTimeout(function(){var f=(matchMedia('(pointer:fine)').matches&&$('#cQ'))||$('#calcBox .calc-x');if(f)f.focus({preventScroll:true})},30)};
  CV.err=false;show();if(!CL())loadJs('calc').then(show,function(){CV.err=true;show()})}
function calcClose(){
  if(!CV.open)return;CV.open=false;$('#calc').hidden=true;document.documentElement.classList.remove('calc-open');
  layerOff('calcOne');layerOff('calc');
  var o=CV.opener;CV.opener=null;if(!o||!o.focus||(o.closest&&o.closest('#drawer')))o=$('#calcBtn');try{o.focus({preventScroll:true})}catch(e){}}
function calcShell(){var L=CL(),b=$('#calcBox');
  if(!L&&!CV.err){b.dataset.pane='list';b.innerHTML='<div class="calc-pick" aria-busy="true"><p>Loading…</p></div>';return}
  if(!L){b.dataset.pane='list';b.innerHTML='<div class="calc-pick"><p>The calculators could not be loaded.</p><p><button class="btn primary" data-act="calcReload">Reload</button> <button class="btn" data-act="calcClose">Close</button></p></div>';return}
  b.dataset.pane='list';
  b.innerHTML='<section class="calc-list" aria-label="Calculator list"><header class="calc-h"><h2>Calculators</h2><button class="icon-btn calc-x" data-act="calcClose" aria-label="Close calculators">'+ic('i-x')+'</button></header>'+
    '<label class="input">'+ic('i-search')+'<input id="cQ" type="search" placeholder="Search calculators or conditions" autocomplete="off" aria-label="Search calculators" value="'+esc(CV.q)+'"></label>'+
    '<div class="calc-chips" id="cChips" role="group" aria-label="Jump to condition"></div><div class="calc-groups" id="cGroups"></div></section>'+
    '<section class="calc-main" id="calcMain" aria-label="Calculator"></section>';
  calcList();calcPick()}
function calcPick(){$('#calcMain').innerHTML='<div class="calc-pick">'+ic('i-calc')+'<p>Pick a calculator from the list. Values you enter stay in this tab only and are never saved or sent anywhere.</p></div>'}
function calcRow(c){return '<button class="calc-row" data-calc="'+c.id+'" aria-current="'+(CV.id===c.id)+'"><b>'+esc(c.title)+'</b><span>'+esc(c.blurb)+'</span></button>'}
function calcList(){var L=CL(),q=CV.q,items=cvMatches(q),h='',ch='',rec=q?[]:cvRecent().map(L.byId).filter(Boolean);
  if(rec.length)h+='<div class="calc-recent"><div class="eyebrow">Recent</div><div class="card list">'+rec.map(calcRow).join('')+'</div></div>';
  L.GROUPS.forEach(function(g){var cs=items.filter(function(c){return c.groups.indexOf(g.id)>-1});if(!cs.length)return;
    var open=q?true:(g.id in CV.og?CV.og[g.id]:L.CALCS.length<=30);
    ch+='<button type="button" class="chip" data-cg="'+g.id+'"><span class="dot" style="--c:'+color(g.sys)+'"></span>'+esc(g.label)+'</button>';
    h+='<details class="og" id="cg-'+g.id+'" data-og="'+g.id+'"'+(open?' open':'')+'><summary><span class="chev" style="display:inline-flex">'+ic('i-right')+'</span><span class="dot" style="--c:'+color(g.sys)+'"></span>'+esc(g.label)+'<span class="n">'+cs.length+'</span></summary><div>'+cs.map(calcRow).join('')+'</div></details>'});
  $('#cChips').innerHTML=ch;$('#cGroups').innerHTML=h||'<div class="calc-empty">No calculators match “'+esc(q)+'”.</div>'}
/* phones show the list or one calculator: Back from a calculator picked in the list returns to the list */
function calcSelect(id,fromList){var L=CL(),c=L&&L.byId(id);if(!c)return;if(fromList&&matchMedia('(max-width:860px)').matches)layerOn('calcOne',ACT.calcBack);CV.id=id;cvPush(id);$('#calcBox').dataset.pane='calc';calcMain(c);
  $$('.calc-row').forEach(function(b){b.setAttribute('aria-current',String(b.dataset.calc===id))})}
function calcState(c){var v=CV.vals[c.id];if(!v)v=CV.vals[c.id]={raw:{},unit:{}};
  c.inputs.forEach(function(i){if(i.type==='sel'&&i.def!==undefined&&v.raw[i.k]===undefined)v.raw[i.k]=String(i.def)});return v}
function calcField(i,v,noPts){var t=i.type||'num',k=i.k,id='cf-'+k,raw=v.raw[k],sec=i.sec?'<div class="cf-sec" data-f="'+k+'">'+esc(i.sec)+'</div>':'',hint=i.hint?'<div class="cf-hint">'+esc(i.hint)+'</div>':'';
  if(t==='chk')return sec+'<label class="chk" data-f="'+k+'"><input type="checkbox" data-k="'+k+'"'+(raw?' checked':'')+'><span>'+esc(i.label)+'</span>'+(noPts?'':'<em>'+(i.minus?'−':'+')+i.pts+'</em>')+'</label>';
  if(t==='sel'){var o=i.options;
    if(i.ui==='seg')return sec+'<div class="cf" data-f="'+k+'"><div class="cl"><span id="'+id+'l">'+esc(i.label)+'</span></div><div class="seg" role="group" aria-labelledby="'+id+'l">'+o.map(function(x){return '<button type="button" data-cs="'+k+'" data-v="'+esc(x.v)+'" aria-pressed="'+(String(raw)===String(x.v))+'">'+esc(x.l)+'</button>'}).join('')+'</div>'+hint+'</div>';
    return sec+'<div class="cf" data-f="'+k+'"><label class="cl" for="'+id+'">'+esc(i.label)+'</label><select id="'+id+'" data-k="'+k+'"><option value="">Select…</option>'+o.map(function(x){return '<option value="'+esc(x.v)+'"'+(String(raw)===String(x.v)?' selected':'')+'>'+esc(x.l)+'</option>'}).join('')+'</select>'+hint+'</div>'}
  var u=v.unit[k]&&i.alt?1:0,unit=u?i.alt.unit:i.unit;
  return sec+'<div class="cf" data-f="'+k+'"><label class="cl" for="'+id+'"><span>'+esc(i.label)+(i.req===false?' <span class="muted">(optional)</span>':'')+'</span>'+
    (i.alt?'<span class="seg u" role="group" aria-label="Unit for '+esc(i.label)+'"><button type="button" data-cu="'+k+'" data-u="0" aria-pressed="'+(!u)+'">'+esc(i.unit)+'</button><button type="button" data-cu="'+k+'" data-u="1" aria-pressed="'+!!u+'">'+esc(i.alt.unit)+'</button></span>':'')+'</label>'+
    '<div class="input"><input id="'+id+'" type="text" inputmode="decimal" autocomplete="off" data-k="'+k+'" value="'+esc(raw==null?'':raw)+'">'+(unit?'<span class="unit" id="'+id+'u">'+esc(unit)+'</span>':'')+'</div>'+hint+'</div>'}
function calcRefs(c){return c.refs.map(function(r){return '<li>'+esc(r).replace(/PMID (\d+)/g,'<a href="https://pubmed.ncbi.nlm.nih.gov/$1/" target="_blank" rel="noopener noreferrer">PMID $1</a>')+'</li>'}).join('')}
function calcMain(c){var v=calcState(c);
  $('#calcMain').innerHTML='<header class="calc-h"><button class="icon-btn calc-back" data-act="calcBack" aria-label="Back to calculator list">'+ic('i-left')+'</button><div class="grow"><div class="eyebrow">'+esc(cvGroupsOf(c).join(' · '))+'</div><h2>'+esc(c.title)+'</h2></div><button class="icon-btn calc-x" data-act="calcClose" aria-label="Close calculators">'+ic('i-x')+'</button></header>'+
    '<div class="calc-body" id="calcBody"><p class="psub">'+esc(c.blurb)+'</p><form id="calcForm" autocomplete="off" novalidate>'+c.inputs.map(function(i){return calcField(i,v,c.noPts)}).join('')+'</form>'+
    '<div class="calc-res" id="calcRes" role="status" aria-live="polite"></div>'+
    '<div class="calc-actions"><button type="button" class="btn sm" data-act="calcReset">Reset</button><button type="button" class="btn sm" data-act="calcCopy">Copy result</button></div>'+
    '<details class="calc-how"><summary>How it is calculated</summary><div>'+c.formula+'<ol>'+calcRefs(c)+'</ol></div></details>'+
    '<p class="calc-note">'+(c.reviewed?'':'<span class="tag warn">Awaiting clinician review</span>')+'Decision support only: check the inputs and the source before acting on a result.</p></div>';
  calcUpdate()}
function calcUpdate(){var L=CL(),c=L&&L.byId(CV.id);if(!c)return;var v=calcState(c),r=L.run(c,v.raw,v.unit),el=$('#calcRes');if(!el)return;var h='',cls='calc-res';CV.last=null;
  $$('#calcForm [data-f]').forEach(function(x){x.hidden=!!r.hidden[x.dataset.f]});
  if(r.state==='ok'){var x=r.res;if(x.band.tone&&x.band.tone!=='neu')cls+=' '+x.band.tone;CV.last={c:c,r:r};
    h='<div class="rl">'+esc(x.primary.label)+'</div><div class="rv">'+esc(x.primary.value)+(x.primary.unit?'<small>'+esc(x.primary.unit)+'</small>':'')+'</div><div class="rb">'+esc(x.band.text)+'</div>'+
      (x.lines.length?'<ul>'+x.lines.map(function(l){return '<li>'+esc(l)+'</li>'}).join('')+'</ul>':'')+x.warnings.map(function(w){return '<div class="rw">'+esc(w)+'</div>'}).join('')}
  else if(r.state==='invalid')h='<div class="rl">Check the entries</div><ul>'+r.invalid.map(function(l){return '<li>'+esc(l)+'</li>'}).join('')+'</ul>';
  else{var m=r.missing.length>4?r.missing.slice(0,3).map(esc).join(', ')+' and '+(r.missing.length-3)+' more':r.missing.map(esc).join(', ');h='<div class="rmiss">Enter '+m+' to see the result.</div>'}
  el.className=cls;el.innerHTML=h}
function calcUnitSwap(c,k,to){var v=calcState(c),i=c.inputs.filter(function(x){return x.k===k})[0],from=v.unit[k]?1:0;if(!i||!i.alt||from===to)return;
  var n=Number(String(v.raw[k]==null?'':v.raw[k]).trim().replace(',','.'));
  if(String(v.raw[k]||'').trim()!==''&&isFinite(n)){var base=from?n*i.alt.f:n,nv=to?base/i.alt.f:base;v.raw[k]=String(Number(nv.toPrecision(4)));var inp=$('#cf-'+k);if(inp)inp.value=v.raw[k]}
  v.unit[k]=to;$$('[data-cu="'+k+'"]').forEach(function(b){b.setAttribute('aria-pressed',String(+b.dataset.u===to))});var u=$('#cf-'+k+'u');if(u)u.textContent=to?i.alt.unit:i.unit;calcUpdate()}
function calcTrap(e){var f=$$('#calcBox button,#calcBox input,#calcBox select,#calcBox summary,#calcBox a[href]').filter(function(x){return !x.disabled&&x.offsetParent!==null});if(!f.length)return;
  var a=document.activeElement,i=f.indexOf(a),inside=$('#calcBox').contains(a);
  if(e.shiftKey&&(i<=0||!inside)){e.preventDefault();f[f.length-1].focus()}else if(!e.shiftKey&&(i===f.length-1||!inside)){e.preventDefault();f[0].focus()}}
ACT.calc=function(a){calcOpen(null,a)};
ACT.calcClose=function(){calcClose()};
ACT.calcReload=function(){location.reload()};
ACT.calcBack=function(){layerOff('calcOne');$('#calcBox').dataset.pane='list';calcList();var q=$('#cQ');if(q&&matchMedia('(pointer:fine)').matches)q.focus()};
ACT.calcReset=function(){var L=CL(),c=L&&L.byId(CV.id);if(!c)return;delete CV.vals[c.id];calcMain(c);var f=$('#calcForm input[type=text],#calcForm select');if(f&&matchMedia('(pointer:fine)').matches)f.focus()};
ACT.calcCopy=function(){var l=CV.last;if(!l){toast('Enter the values first');return}var x=l.r.res,t=l.c.title+': '+x.primary.value+(x.primary.unit?' '+x.primary.unit:'')+' ('+x.band.text+')\nInputs: '+l.r.inputs.join('; ');
  var done=function(){toast('Result copied')},fb=function(){var ta=document.createElement('textarea');ta.value=t;ta.style.cssText='position:fixed;opacity:0';document.body.appendChild(ta);ta.select();try{document.execCommand('copy');done()}catch(e){toast('Copy not available')}ta.remove()};
  if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(done,fb);else fb()};
(function(){var b=$('#calcBox');
  b.addEventListener('input',function(e){var t=e.target;if(t.id==='cQ'){CV.q=t.value;calcList();return}
    if(t.matches('input[type=text][data-k]')){var c=CL().byId(CV.id);calcState(c).raw[t.dataset.k]=t.value;calcUpdate()}});
  b.addEventListener('change',function(e){var t=e.target,L=CL(),c=L&&L.byId(CV.id);if(!c||!t.dataset||!t.dataset.k)return;
    if(t.type==='checkbox'){calcState(c).raw[t.dataset.k]=t.checked;calcUpdate()}else if(t.tagName==='SELECT'){calcState(c).raw[t.dataset.k]=t.value;calcUpdate()}});
  b.addEventListener('click',function(e){var o,L=CL();
    if((o=e.target.closest('[data-calc]'))){calcSelect(o.dataset.calc,true);return}
    if((o=e.target.closest('[data-cg]'))){var d=$('#cg-'+o.dataset.cg);if(d){d.open=true;CV.og[o.dataset.cg]=true;d.scrollIntoView({block:'start',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'})}return}
    if((o=e.target.closest('[data-cs]'))){var c=L.byId(CV.id);calcState(c).raw[o.dataset.cs]=o.dataset.v;$$('[data-cs="'+o.dataset.cs+'"]').forEach(function(x){x.setAttribute('aria-pressed',String(x===o))});calcUpdate();return}
    if((o=e.target.closest('[data-cu]'))){calcUnitSwap(L.byId(CV.id),o.dataset.cu,+o.dataset.u);return}});
  b.addEventListener('toggle',function(e){var d=e.target;if(d.matches&&d.matches('details.og')&&!CV.q)CV.og[d.dataset.og]=d.open},true)})();

/* ---------------- Keyboard ---------------- */
document.addEventListener('keydown',function(e){var inF=/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName);
  if(CV.open){if(e.key==='Escape'){e.preventDefault();calcClose()}else if(e.key==='Tab')calcTrap(e);return}
  if((e.key==='k'&&(e.metaKey||e.ctrlKey))||(e.key==='/'&&!inF)){e.preventDefault();openPalette();return}
  if($('#palette').classList.contains('on')){if(e.key==='Escape')closePalette();else if(e.key==='ArrowDown'){e.preventDefault();palSel=Math.min(palSel+1,palItems.length-1);palMark()}else if(e.key==='ArrowUp'){e.preventDefault();palSel=Math.max(palSel-1,0);palMark()}else if(e.key==='Enter'&&palItems[palSel]){var it=palItems[palSel];closePalette();it.run()}return}
  if($('#modal').classList.contains('on')){if(e.key==='Escape')closeModal();return}
  if(e.key==='c'&&!inF&&!e.metaKey&&!e.ctrlKey&&!e.altKey&&!e.shiftKey&&!document.activeElement.isContentEditable&&!(S.view==='mcq'&&S.mcq.run&&!S.mcq.run.done)){e.preventDefault();calcOpen(null,$('#calcBtn'));return}
  if(e.key==='Escape'){if(TV.open){closeTableView();return}closeReader();closeDrawer();closeAcct();return}
  if(inF||e.metaKey||e.ctrlKey||e.altKey||$('#reader').classList.contains('on'))return;
  var C=S.cards.session;
  if(S.view==='cards'&&C&&!C.done){
    if(e.key===' '){e.preventDefault();if(C.mode==='browse'||!C.flipped)ACT.flip();return}
    if(C.mode==='browse'){if(e.key==='ArrowRight')ACT.cnext();else if(e.key==='ArrowLeft')ACT.cprev();return}
    if(C.flipped&&/^[1-4]$/.test(e.key)){ACT.rate(+e.key);return}
    if(e.key==='Enter'&&!C.flipped){ACT.flip();return}}
  var R=S.mcq.run;
  if(S.view==='mcq'&&R&&!R.done){var q=R.qs[R.i],idx='ABCDE'.indexOf(e.key.toUpperCase());if(idx<0&&/^[1-5]$/.test(e.key))idx=+e.key-1;
    if(idx>-1&&q.shown[idx]){var btn=$$('.opt')[idx];if(btn&&!btn.disabled)ACT.mPick(btn);return}
    var can=!(R.mode==='tutor'&&R.ans[q.id]==null);
    if(e.key==='Enter'||e.key==='ArrowRight'){if(!can)return;if(R.i<R.qs.length-1)ACT.mNext();else ACT.mFinish();return}
    if(e.key==='ArrowLeft'){ACT.mPrev();return}}
  if(S.view==='pearls'&&S.pearls.mode==='quick'&&S.pearls.qf&&S.pearls.qf.i<S.pearls.qf.items.length){if(e.key==='ArrowRight')ACT.qfYes();else if(e.key==='ArrowLeft')ACT.qfNo()}
});

/* ---------------- Modal / theme / boot ---------------- */
function modal(html,buttons,still){if(!still)layerOn('modal',closeModal);$('#modalBody').innerHTML=html;$('#modalFoot').innerHTML=(buttons||[]).map(function(b,i){return '<button class="btn'+(i===buttons.length-1?' primary':'')+'" data-mb="'+i+'">'+b[0]+'</button>'}).join('');$('#modal').classList.add('on');
  $('#modalFoot').onclick=function(e){var b=e.target.closest('[data-mb]');if(!b)return;var fn=buttons[+b.dataset.mb][1];closeModal();if(typeof fn==='function')fn()};setTimeout(function(){var f=$('#modalFoot .primary');if(f)f.focus()},30)}
function closeModal(){layerOff('modal');$('#modal').classList.remove('on')}
$('#modalBody').addEventListener('click',function(e){if(e.target.closest('[data-go],[data-act]'))closeModal()});
function syncTheme(){var dark=document.documentElement.dataset.theme==='dark',b2=$('#themeBtn2');if(b2)b2.innerHTML=ic(dark?'i-sun':'i-moon')+(dark?'Light mode':'Dark mode');$('#themeBtn').innerHTML=ic(dark?'i-sun':'i-moon');$('#themeBtn').setAttribute('aria-label',dark?'Switch to light mode':'Switch to dark mode')}
function toggleTheme(){var t=document.documentElement.dataset.theme==='dark'?'light':'dark';document.documentElement.dataset.theme=t;localStorage.setItem('hc2-theme',t);syncTheme();postFrameTheme();postGuidelineTheme();if(acctOpen)buildAcct()}
$('#themeBtn').onclick=toggleTheme;ACT.theme=toggleTheme;
/* ---------------- Daily digest, pending, pearl reader, account menu ---------------- */
function hashStr(s){var h=2166136261;for(var i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)}return h>>>0}
function seededShuffle(a,seed){var s=hashStr(seed)||1,b=a.slice();for(var i=b.length-1;i>0;i--){s=(Math.imul(s,1664525)+1013904223)>>>0;var j=Math.floor(s/4294967296*(i+1));var t=b[i];b[i]=b[j];b[j]=t}return b}
var cardIdx=null;
function cardIndex(){if(!cardIdx){cardIdx={};D.decks.forEach(function(d){d.cards.forEach(function(c){cardIdx[c.id]={deck:d,card:c}})})}return cardIdx}
function pickDay(list,kind,key){if(!list.length)return null;var l=list.slice().sort(function(a,b){var x=key(a),y=key(b);return x<y?-1:x>y?1:0});return l[hashStr(today()+'|'+kind)%l.length]}
function digestSave(){var st=S.digest;try{localStorage.setItem('hc2-digest-'+st.day,JSON.stringify({cards:st.cards,mcqs:st.mcqs,done:st.done}))}catch(e){}}
function digestState(){var day=today();if(S.digest&&S.digest.day===day)return S.digest;
  var st={cards:null,mcqs:null,done:{}};try{var raw=localStorage.getItem('hc2-digest-'+day);if(raw)st=Object.assign(st,JSON.parse(raw))}catch(e){}
  try{Object.keys(localStorage).forEach(function(k){if(k.indexOf('hc2-digest-')===0&&k!=='hc2-digest-'+day)localStorage.removeItem(k)})}catch(e){}
  st.day=day;st.done=st.done||{};
  var tl=D.trials;
  st.trial=tl.length?pickDay(tl,'trial',trKey):null;
  st.guideline=D.features.guidelines?pickDay(D.articles.filter(isGuideline),'guideline',function(a){return a.file_name}):null;
  S.digest=st;
  if(D.features.theory){
    if(!st.cards){var all=Object.keys(cardIndex()),due=all.filter(isDue),neu=all.filter(function(id){return !cardState(id)}),rest=all.filter(function(id){return cardState(id)&&!isDue(id)});
      st.cards=seededShuffle(due,day+'cd').concat(seededShuffle(neu,day+'cn'),seededShuffle(rest,day+'cr')).slice(0,5)}
    if(!st.mcqs){var ids=D.mcqs.map(function(q){return q.id}),unseen=ids.filter(function(i){return !PR.mcq[i]}),wrong=ids.filter(function(i){return PR.mcq[i]&&PR.mcq[i].a===0}),rest2=ids.filter(function(i){return PR.mcq[i]&&PR.mcq[i].a!==0});
      st.mcqs=seededShuffle(unseen,day+'mu').concat(seededShuffle(wrong,day+'mw'),seededShuffle(rest2,day+'mr')).slice(0,5)}}
  digestSave();return st}
function digestItems(){var st=digestState(),o=[];
  if(st.trial)o.push({kind:'trial'});if(st.guideline)o.push({kind:'guideline'});
  if(st.cards&&st.cards.filter(function(id){return cardIndex()[id]}).length)o.push({kind:'cards'});
  if(st.mcqs&&st.mcqs.length)o.push({kind:'mcqs'});return o}
function digestDone(){var it=digestItems(),st=digestState();return it.filter(function(k){return st.done[k.kind]}).length}
function markDigest(kind){var st=digestState();if(st.done[kind])return;st.done[kind]=1;digestSave();if(kind==='trial'||kind==='guideline')bump(1,{k:'read',key:'read:'+kind,t:{trial:'Trials',guideline:'Guidelines'}[kind],n:1})}
function digestCardHTML(){var it=digestItems();if(!it.length)return '';var st=digestState();
  return '<button class="card digest" data-go="digest"><span class="dg-t"><span class="dg-h">Daily digest</span><span class="muted">'+it.length+' items · '+digestDone()+' of '+it.length+' done</span></span>'+
    '<span class="dg-dots" aria-hidden="true">'+it.map(function(k){return '<i class="'+(st.done[k.kind]?'on':'')+'"></i>'}).join('')+'</span>'+ic('i-arrow','color:var(--accent)')+'</button>'}
/* ECMO console trainer: a separate full page at /ecmo (portal_static/ecmo.html), open to every signed-in user */
var ECMOJ={t:'ECMO console trainer',s:'Simulator',run:function(){location.href='/ecmo'}};
function ecmoCardHTML(){return '<a class="card digest" href="/ecmo"><span class="dg-t"><span class="dg-h">ECMO console trainer</span><span class="muted">Live simulator, evolving cases, viva and emergencies</span></span>'+ic('i-arrow','color:var(--accent);margin-left:auto')+'</a>'}
/* ---------------- Antibiotics (admins see every card, learners with Topics access the signed ones) ---------------- */
function abxOpen(){return !!(D.user.is_admin||D.features.theory)}
function abxCardHTML(){if(!abxOpen())return '';
  return '<button class="card digest" data-go="abx"><span class="dg-t"><span class="dg-h">Antibiotics</span><span class="muted">Roulette, bug of the day and coverage grid</span></span>'+ic('i-arrow','color:var(--accent);margin-left:auto')+'</button>'}
var ABX_URL='/api/redefined/abx';
VIEWS.abx=function(){return '<h1 class="pt">Antibiotics</h1>'+(abxOpen()?'<div class="abx-host" id="abxHost" aria-busy="true"></div>':'<p class="psub">This page is not open for your account.</p>')};
AFTER.abx=function(){var host=$('#abxHost');if(!host)return;
  function fail(){if(host.isConnected){host.removeAttribute('aria-busy');host.innerHTML='<div class="card skelerr" role="alert"><p class="muted" style="margin:0">The cards did not load.</p><button class="btn primary" data-go="abx">Try again</button></div>'}}
  Promise.all([grab(ABX_URL),loadJs('abx')]).then(function(r){var d=r[0];
    if(!d||!d.bugs||!d.bugs.length||!window.ABX)return fail();
    if(!host.isConnected)return;host.removeAttribute('aria-busy');H.ax1=1;ABX.mount(host,d,$('meta[name="abx-css"]').content,{admin:!!D.user.is_admin,at:H.c.ax,nav:abxNav})},fail)};
/* Antibiotics screens in history: abxNav hears every screen change, abxSync puts back the one an entry was made on */
function abxNav(key){if(S.view!=='abx')return;hrun(function(){var c=H.c,cur=c.ax||'home',first=H.ax1;H.ax1=0;if(key===cur)return;
  if(!first&&key===c.axp){hback();return}hset({p:c.p,ax:key,axp:first?'':cur},null,!!first||!!c.t)})}
function abxSync(st){H.ax1=1;ABX.show(st.ax||'home');H.ax1=0}
function dgTop(label,st,kind){return '<span class="dg-top"><span class="lb">'+label+'</span>'+(st.done[kind]?'<span class="dn" title="Done">'+ic('i-check')+'</span>':'')+'</span>'}
function digestCard(kind,st){
  if(kind==='trial'){var t=st.trial,sp=t.area;return '<button class="card dg-item" data-dg="trial">'+dgTop('Trial of the day',st,'trial')+'<span class="tt">'+esc(trName(t))+'</span>'+(t.one_liner?'<span class="one">'+esc(t.one_liner)+'</span>':'')+'<span class="m"><span class="tag '+uResTag(t.result)+'">'+esc(resLab(t.result))+'</span><span>'+esc(sp||'')+'</span>'+(t.year?'<span>'+t.year+'</span>':'')+'</span></button>'}
  if(kind==='guideline'){var g=st.guideline;return '<button class="card dg-item" data-dg="guideline">'+dgTop('Guideline of the day',st,'guideline')+'<span class="tt serif">'+esc(gName(g))+'</span><span class="m"><span>'+esc(g.system)+'</span>'+(g.year?'<span>'+esc(g.year)+'</span>':'')+'</span></button>'}
  if(kind==='cards'){var ids=st.cards.filter(function(id){return cardIndex()[id]}),due=ids.filter(isDue).length,neu=ids.filter(function(i){return !cardState(i)}).length;return '<button class="card dg-item" data-dg="cards">'+dgTop('Flashcards',st,'cards')+'<span class="tt">'+ids.length+' cards to review</span><span class="m"><span>'+due+' due</span><span>'+neu+' new</span></span></button>'}
  var n=st.mcqs.length,un=st.mcqs.filter(function(i){return !PR.mcq[i]}).length;return '<button class="card dg-item" data-dg="mcqs">'+dgTop('MCQs',st,'mcqs')+'<span class="tt">'+n+' questions</span><span class="m"><span>'+un+' unseen</span><span>Tutor mode</span></span></button>'}
VIEWS.digest=function(){var it=digestItems(),st=digestState(),done=digestDone();
  var h='<span class="eyebrow">'+esc(new Date().toLocaleDateString(undefined,{weekday:'long',day:'numeric',month:'long'}))+'</span><h1 class="pt">Daily digest</h1><p class="psub">'+(it.length?done+' of '+it.length+' done':'Nothing to show yet')+'</p>';
  if(!it.length)return h+'<div class="card empty">The digest fills in once trials, guidelines or theory are available</div>';
  return h+'<div class="dgrid">'+it.map(function(k){return digestCard(k.kind,st)}).join('')+'</div>'};
function openDigest(kind){var st=digestState();
  if(kind==='trial'){markDigest('trial');openTrial(trKey(st.trial))}
  else if(kind==='guideline'){markDigest('guideline');openGuideline(st.guideline)}
  else if(kind==='cards')startCardSet(st.cards,true);
  else if(kind==='mcqs')startMcq(st.mcqs,'tutor',true)}
function startCardSet(ids,digest){var q=ids.map(function(id){return cardIndex()[id]}).filter(Boolean);if(!q.length){toast('No cards available');return}
  openSet({mode:'review',queue:q,digest:!!digest})}

function wrongMcqIds(){return D.mcqs.filter(function(q){var p=PR.mcq[q.id];return p&&p.a===0}).map(function(q){return q.id})}
function pendingCount(){return D.features.theory?totalDue()+wrongMcqIds().length:0}
VIEWS.pending=function(){var due=totalDue(),wrong=wrongMcqIds(),decks=D.decks.map(function(d){return [d,deckStats(d).due]}).filter(function(x){return x[1]}).sort(function(a,b){return b[1]-a[1]});
  return '<span class="eyebrow">Study</span><h1 class="pt">Pending repetition</h1><p class="psub">Cards scheduled for review and questions you answered incorrectly</p>'+
    '<div class="pgrid"><section class="card pcard"><span class="lb">Flashcards due</span><span class="big">'+due+'</span>'+
    (decks.length?'<div class="plist">'+decks.slice(0,8).map(function(x){return '<button class="prow" data-act="reviewDeck" data-deck="'+esc(x[0].id)+'"><span>'+esc(x[0].title)+'</span><span class="mono muted">'+x[1]+' due</span></button>'}).join('')+'</div><button class="btn primary" data-act="reviewDue">Start review</button>':'<p class="muted">Nothing due</p>')+'</section>'+
    '<section class="card pcard"><span class="lb">MCQs to revisit</span><span class="big">'+wrong.length+'</span>'+(wrong.length?'<p class="muted">Answered incorrectly</p><button class="btn primary" data-act="retryWrong">Retry '+Math.min(20,wrong.length)+'</button>':'<p class="muted">Nothing to revisit</p>')+'</section></div>'};
ACT.reviewDue=function(){startCards(D.decks,'due')};
ACT.reviewDeck=function(b){startCards([D.decks.find(function(d){return d.id===b.dataset.deck})],'due')};
ACT.retryWrong=function(){startMcq(shuffle(wrongMcqIds()).slice(0,20),'tutor')};
function extraJumps(){var o=[{t:'Calculators',s:'',run:function(){calcOpen(null,$('#calcBtn'))}}];if(digestItems().length)o.push({t:'Daily digest',s:'',run:function(){go('digest')}});if(D.features.theory)o.push({t:'Pending repetition',s:'',run:function(){go('pending')}});if(abxOpen())o.push({t:'Antibiotics',s:D.user.is_admin?'Admin':'',run:function(){go('abx')}});o.push(ECMOJ);if(D.user.is_admin)o.push({t:'Users',s:'Admin',run:function(){go('users')}});return o}

var artStem=null;
function stemOf(f){return String(f||'').replace(/\.[A-Za-z0-9]+$/,'')}
function pearlArticle(p){if(!artStem){artStem={};D.articles.forEach(function(a){artStem[stemOf(a.file_name)]=a})}return artStem[stemOf(p.file_name)]||null}
function pearlNote(p){return D.notes.find(function(n){return n.system===p.system&&n.subtopic===p.subtopic})||null}
function openPearl(id,saved){openReader('','<div class="empty">Loading…</div>','pearl',id);
  pearlsApi({ids:id,limit:1}).then(function(r){var p=(r.pearls||[])[0],loc=(saved&&saved.locator)||{};
    if(!p&&saved)p={id:id,pearl:saved.title,system:saved.system,subtopic:loc.subtopic||'',source_paper:'',type:saved.type,file_name:loc.file_name||''};
    if(!p){$('#readerBody').innerHTML='<div class="card empty">Pearl not found</div>';return}
    renderPearl(p)})}
function renderPearl(p){var ref='pearl:'+p.id,art=pearlArticle(p),note=pearlNote(p),
    meta={kind:'pearl',title:trunc(p.pearl,600),system:p.system||'',type:p.type||'',locator:{file_name:p.file_name||'',subtopic:p.subtopic||''}},acts='';
  setReaderTop(bmBtn(ref,meta));
  if(art)acts+='<button class="btn" data-guideline="'+esc(art.id)+'">'+ic('i-guide')+'Open source guideline</button>';
  else if(p.doi)acts+='<a class="btn" href="'+esc(doi(p.doi))+'" target="_blank" rel="noopener">'+ic('i-ext')+'Source (DOI)</a>';
  if(note)acts+='<button class="btn" data-go="topic" data-pid="'+esc(note.id)+'">'+ic('i-book')+'Open topic</button>';
  acts+='<button class="btn" data-go="pearls" data-pmode="quick" data-psystem="'+esc(p.system||'')+'" data-psubtopic="'+esc(p.subtopic||'')+'">'+ic('i-bolt')+'More pearls</button>';
  $('#readerBody').innerHTML=pill(p.system||'Pearl',p.subtopic&&p.subtopic!==p.system?p.subtopic:'')+'<blockquote class="pq">'+mdi(p.pearl)+'</blockquote>'+(p.source_paper?'<p class="psrc">'+esc(p.source_paper)+'</p>':'')+'<div class="ractions">'+acts+'</div>'}

/* ---------------- Admin: users and per-user progress ---------------- */
var UA={list:null,defs:null,q:'',loading:false,cur:null,data:null,deckIds:{},err:''};
function adminApi(url,method,body){return fetch(url,{method:method||'GET',credentials:'same-origin',headers:{'Content-Type':'application/json'},body:body==null?undefined:JSON.stringify(body)}).then(function(r){if(r.status===401){location.reload();return {}}return r.json().then(function(j){if(!r.ok)throw new Error(j.detail||('HTTP '+r.status));return j})})}
function flagLabel(k){k=String(k).replace(/_/g,' ');return k.charAt(0).toUpperCase()+k.slice(1)}
function userName(u){return ((u.first_name||'')+' '+(u.last_name||'')).trim()||u.email}
function loadUsers(){if(!D.user.is_admin||UA.loading)return;UA.loading=true;UA.err='';
  Promise.all([adminApi('/api/admin/users'),adminApi('/api/redefined/admin/defaults')]).then(function(r){UA.list=r[0]||[];UA.defs=Object.assign({},r[1]);UA.loading=false;if(S.view==='users')render()})
    .catch(function(e){UA.loading=false;UA.list=[];UA.defs=UA.defs||{};UA.err=e.message;if(S.view==='users')render()})}
function usersListHTML(){var q=UA.q.toLowerCase().trim(),L=UA.list.filter(function(u){return !q||[u.email,u.first_name,u.last_name,u.workplace,u.city].join(' ').toLowerCase().indexOf(q)>=0});
  if(!L.length)return '<div class="card empty">No users found</div>';
  return '<div class="card list">'+L.map(function(u){return '<button class="row" data-uopen="'+esc(u.email)+'" style="--c:'+(u.is_admin?'var(--accent)':'var(--line-2)')+'"><span class="stripe"></span><span class="rb"><div class="t">'+esc(userName(u))+(u.is_admin?' <span class="tag neu">Admin</span>':'')+'</div><div class="m"><span>'+esc(u.email)+'</span>'+(u.workplace?'<span>'+esc(u.workplace)+'</span>':'')+(u.city?'<span>'+esc(u.city)+'</span>':'')+(u.created_at?'<span>Joined '+esc(String(u.created_at).slice(0,10))+'</span>':'')+'</div></span><span class="r">'+ic('i-right','color:var(--muted)')+'</span></button>'}).join('')+'</div>'}
function usersCount(){var n=UA.list.length,q=UA.q.trim();return q?'Filtered from '+n+' accounts':n+' account'+(n===1?'':'s')}
VIEWS.users=function(){if(!D.user.is_admin)return '<div class="card empty">This page is for admins</div>';
  var h='<span class="eyebrow">Administration</span><h1 class="pt">Users</h1><p class="psub" id="ucount">'+(UA.list?usersCount():'Loading accounts')+'</p>';
  if(UA.err)h+='<div class="card empty">Could not load users: '+esc(UA.err)+'</div>';
  if(UA.list===null||UA.err)return h;
  h+='<section class="card upanel"><h2 class="sec" style="margin-top:0">Access defaults</h2><p class="muted" style="margin:0 0 12px">Apply to every user. A per-user switch overrides them.</p><div class="chips">'+
    Object.keys(UA.defs).map(function(k){return '<button class="chip" data-dflag="'+esc(k)+'" aria-pressed="'+(!!UA.defs[k])+'">'+esc(flagLabel(k))+'</button>'}).join('')+'</div><div class="uactions"><button class="btn primary" data-act="saveDefaults">Save defaults</button></div></section>';
  h+='<div class="usearch"><input class="inp" id="usearch" type="search" placeholder="Search by email, name or workplace" autocomplete="off" aria-label="Search users" value="'+esc(UA.q)+'"><button class="btn" data-act="usersRefresh">Refresh</button></div><div id="ulist">'+usersListHTML()+'</div>';
  return h};
AFTER.users=function(){if(UA.list===null&&D.user.is_admin)loadUsers();var i=$('#usearch');if(i)i.oninput=function(){UA.q=i.value;$('#ulist').innerHTML=usersListHTML();$('#ucount').textContent=usersCount()}};
ACT.usersRefresh=function(){UA.list=null;render()};
ACT.saveDefaults=function(){adminApi('/api/admin/users/defaults','PUT',UA.defs).then(function(d){UA.defs=Object.assign({},d);toast('Defaults saved')}).catch(function(e){toast('Failed: '+e.message)})};

function openUser(email){UA.cur=email;openReader('','<div class="empty">Loading…</div>','user',email);loadUser(email)}
function loadUser(email,keep){return adminApi('/api/redefined/admin/user?email='+encodeURIComponent(email)).then(function(r){if(UA.cur!==email)return;var st=$('#readerBody').scrollTop;renderUser(r);if(keep)$('#readerBody').scrollTop=st})
  .catch(function(e){$('#readerBody').innerHTML='<div class="card empty">'+esc(e.message)+'</div>'})}
function effFlag(u,k){var f=u.features||{};return f[k]===true?true:f[k]===false?false:!!(UA.defs&&UA.defs[k])}
function isSelf(u){return String(u.email).toLowerCase()===String(D.user.email).toLowerCase()}
function ustat(l,v,s){return '<div class="ustat"><div class="l">'+l+'</div><div class="v">'+v+'</div><div class="s">'+s+'</div></div>'}
function urow(main,sub,btn){return '<div class="udl"><div class="ut"><div>'+main+'</div>'+(sub?'<div class="muted mono" style="font-size:12.5px">'+sub+'</div>':'')+'</div>'+btn+'</div>'}
function renderUser(r){UA.data=r;var u=r.user,s=r.summary,self=isSelf(u),flags=Object.keys(UA.defs||{});
  var acc=s.mcq.attempts?Math.round(s.mcq.correct/s.mcq.attempts*100)+'% correct':'No answers yet';
  var h='<span class="eyebrow">'+(u.is_admin?'Admin account':'User account')+'</span><h1 class="rt">'+esc(userName(u))+'</h1><p class="mono muted" style="margin:0 0 4px;overflow-wrap:anywhere">'+esc(u.email)+'</p><p class="muted" style="margin:0 0 20px">'+(u.created_at?'Joined '+esc(String(u.created_at).slice(0,10)):'')+(s.last_active?' · Last active '+esc(s.last_active):' · No activity yet')+'</p>';
  h+='<h2 class="sec">Progress</h2><div class="ustats">'+
    ustat('Flashcards',s.cards.n,s.cards.due+' due')+ustat('MCQs answered',s.mcq.answered,acc)+ustat('Topics read',s.notes.read,s.notes.started+' started')+
    ustat('Streak',s.streak+(s.streak===1?' day':' days'),s.days_active+(s.days_active===1?' active day':' active days'))+ustat('Wrong MCQs',s.mcq.wrong,'To revisit')+
    ustat('Saved items',Object.keys(s.bookmarks).reduce(function(a,k){return a+s.bookmarks[k]},0),Object.keys(s.bookmarks).map(function(k){return s.bookmarks[k]+' '+k}).join(' · ')||'None')+'</div>';
  // activity
  h+='<h2 class="sec">Activity, last 14 days</h2><div class="card list">'+r.activity.slice().reverse().map(function(a){return '<div class="udl"><div class="ut mono">'+esc(a.d)+'</div><input class="inp num" type="number" min="0" max="10000" inputmode="numeric" data-uact="'+esc(a.d)+'" value="'+a.n+'" aria-label="Items done on '+esc(a.d)+'"></div>'}).join('')+'</div><p class="muted" style="font-size:13px;margin:8px 0 0">Items done per day drive the streak. Set a day to 0 to clear it.</p>';
  var hd=Object.keys(r.history||{}).sort().reverse();if(hd.length)h+='<h2 class="sec">What was done</h2><div class="card list">'+hd.map(function(d){return '<div class="udl"><div class="ut mono">'+esc(d)+'</div><div style="flex:1;font-size:13px">'+r.history[d].map(function(x){return esc(x.t)+' ×'+x.n}).join(' · ')+'</div></div>'}).join('')+'</div>';
  // flashcards by deck
  var by={},other=[];Object.keys(r.cards).forEach(function(id){var x=cardIndex()[id];if(x){(by[x.deck.id]=by[x.deck.id]||{t:x.deck.title,ids:[]}).ids.push(id)}else other.push(id)});
  UA.deckIds={};var deckRows=Object.keys(by).sort(function(a,b){return by[a].t.localeCompare(by[b].t)}).map(function(k){UA.deckIds[k]=by[k].ids;return urow(esc(by[k].t),by[k].ids.length+' cards reviewed','<button class="btn sm" data-udeck="'+esc(k)+'">Reset</button>')});
  if(other.length){UA.deckIds.__other=other;deckRows.push(urow('Cards from removed decks',other.length+' cards','<button class="btn sm" data-udeck="__other">Reset</button>'))}
  h+='<h2 class="sec">Flashcards by deck</h2>'+(deckRows.length?'<div class="card list">'+deckRows.join('')+'</div>':'<div class="card empty">No cards reviewed</div>');
  // wrong mcqs
  var wr=Object.keys(r.mcq).filter(function(k){return r.mcq[k].a===0});
  h+='<h2 class="sec">MCQs to revisit <span class="mono muted" style="font-size:13px">'+wr.length+'</span></h2>'+(wr.length?'<div class="card list">'+wr.slice(0,50).map(function(id){var q=D.mcqs.find(function(x){return x.id===id});return urow(esc(q?q.s+' · '+q.t:'Removed question'),r.mcq[id].c+' of '+r.mcq[id].n+' correct','<button class="btn sm" data-urm="mcq" data-uid="'+esc(id)+'">Clear</button>')}).join('')+'</div>'+(wr.length>50?'<p class="muted" style="font-size:13px;margin:8px 0 0">Showing 50 of '+wr.length+'. Use Reset MCQs to clear all.</p>':''):'<div class="card empty">Nothing to revisit</div>');
  // topics
  var nk=Object.keys(r.notes).map(function(id){var n=noteById(id);return {id:id,t:n?n.title:'Removed topic',p:r.notes[id]}}).sort(function(a,b){return a.t.localeCompare(b.t)});
  h+='<h2 class="sec">Topic progress <span class="mono muted" style="font-size:13px">'+nk.length+'</span></h2>'+(nk.length?'<div class="card list">'+nk.slice(0,100).map(function(n){return urow(esc(n.t),n.p.r?'Read':Math.round((n.p.p||0)*100)+'% read','<button class="btn sm" data-urm="notes" data-uid="'+esc(n.id)+'">Clear</button>')}).join('')+'</div>'+(nk.length>100?'<p class="muted" style="font-size:13px;margin:8px 0 0">Showing 100 of '+nk.length+'. Use Reset topics to clear all.</p>':''):'<div class="card empty">No topics started</div>');
  // reset
  h+='<h2 class="sec">Reset</h2><div class="chips"><button class="btn sm" data-ureset="cards">Reset flashcards</button><button class="btn sm" data-ureset="mcq">Reset MCQs</button><button class="btn sm" data-ureset="notes">Reset topics</button><button class="btn sm" data-ureset="activity">Reset activity and streak</button><button class="btn sm" data-ureset="bookmarks">Clear saved items</button><button class="btn sm danger" data-ureset="all">Reset all progress</button></div>';
  // profile
  h+='<h2 class="sec">Profile</h2><div class="ugrid2">'+[['first_name','First name'],['last_name','Last name'],['workplace','Workplace'],['city','City']].map(function(f){return '<label class="field" style="margin:0"><span class="lb">'+f[1]+'</span><input class="inp" id="uf-'+f[0]+'" value="'+esc(u[f[0]]||'')+'" maxlength="80" autocomplete="off"></label>'}).join('')+'</div><div class="uactions"><button class="btn primary" data-usave="1">Save profile</button></div>';
  // access
  h+='<h2 class="sec">Access</h2><div class="chips"><button class="chip" data-uadmin="1" aria-pressed="'+(!!u.is_admin)+'"'+(self?' title="You cannot change your own admin access"':'')+'>Admin</button>'+
    flags.map(function(k){return '<button class="chip" data-uflag="'+esc(k)+'" aria-pressed="'+(u.is_admin||effFlag(u,k))+'"'+(u.is_admin?' disabled':'')+'>'+esc(flagLabel(k))+'</button>'}).join('')+'</div>'+(u.is_admin?'<p class="muted" style="font-size:13px;margin:8px 0 0">Admins always have every feature.</p>':'');
  // danger
  h+='<h2 class="sec">Delete account</h2><p class="muted" style="margin:0 0 12px">Removes the account and its sessions. Progress and saved items stay in storage until cleared above.</p><button class="btn danger" data-udel="1"'+(self?' disabled title="You cannot delete your own account"':'')+'>Delete user</button>';
  $('#readerBody').innerHTML=h}
function adminProgress(body,msg){body.email=UA.cur;return adminApi('/api/redefined/admin/user/progress','POST',body).then(function(){toast(msg||'Updated');return loadUser(UA.cur,true)}).catch(function(e){toast('Failed: '+e.message)})}
function adminUserPut(body,msg){var email=UA.cur;return adminApi('/api/admin/users/'+encodeURIComponent(email),'PUT',body).then(function(nu){UA.list=(UA.list||[]).map(function(x){return x.email===email?Object.assign({},x,nu):x});toast(msg||'Saved');return loadUser(email,true)}).catch(function(e){toast('Failed: '+e.message);return loadUser(email,true)})}
var RESET_TXT={cards:'all flashcard progress',mcq:'all MCQ results',notes:'all topic reading progress',activity:'the activity history and streak',bookmarks:'all saved items',all:'flashcards, MCQs, topic progress, activity and streak (saved items are kept)'};
document.addEventListener('click',function(e){var o;
  if((o=e.target.closest('[data-uopen]'))){openUser(o.dataset.uopen);return}
  if((o=e.target.closest('[data-dflag]'))){var k=o.dataset.dflag;UA.defs[k]=!UA.defs[k];o.setAttribute('aria-pressed',String(!!UA.defs[k]));return}
  if(!UA.cur||!UA.data||!$('#reader').classList.contains('on'))return;
  var u=UA.data.user;
  if((o=e.target.closest('[data-uadmin]'))){if(isSelf(u)){toast('You cannot change your own admin access');return}adminUserPut({is_admin:!u.is_admin},u.is_admin?'Admin removed':'Admin granted');return}
  if((o=e.target.closest('[data-uflag]'))){if(o.disabled)return;var f={};Object.keys(UA.defs).forEach(function(k){f[k]=effFlag(u,k)});f[o.dataset.uflag]=!f[o.dataset.uflag];adminUserPut({features:f},'Access updated');return}
  if(e.target.closest('[data-usave]')){var b={};['first_name','last_name','workplace','city'].forEach(function(k){b[k]=$('#uf-'+k).value});adminUserPut(b,'Profile saved');return}
  if((o=e.target.closest('[data-ureset]'))){var sec=o.dataset.ureset;modal('<p>Reset '+RESET_TXT[sec]+' for <b>'+esc(u.email)+'</b>? This cannot be undone.</p>',[['Cancel'],['Reset',function(){adminProgress({reset:[sec]},'Reset done')}]]);return}
  if((o=e.target.closest('[data-urm]'))){var rm={};rm[o.dataset.urm]=[o.dataset.uid];adminProgress({remove:rm},'Cleared');return}
  if((o=e.target.closest('[data-udeck]'))){var ids=UA.deckIds[o.dataset.udeck]||[];modal('<p>Reset '+ids.length+' reviewed cards for <b>'+esc(u.email)+'</b>? This cannot be undone.</p>',[['Cancel'],['Reset',function(){adminProgress({remove:{cards:ids}},'Deck reset')}]]);return}
  if(e.target.closest('[data-udel]')){if(isSelf(u))return;modal('<p>Delete <b>'+esc(u.email)+'</b>? This removes the account and its sessions and cannot be undone.</p>',[['Cancel'],['Delete',function(){toast('Deleting…');adminApi('/api/admin/users/'+encodeURIComponent(u.email),'DELETE').then(function(){UA.list=(UA.list||[]).filter(function(x){return x.email!==u.email});UA.cur=null;closeReader();toast('User deleted');if(S.view==='users')render()}).catch(function(er){toast('Failed: '+er.message)})}]]);return}
});
document.addEventListener('change',function(e){var o=e.target.closest&&e.target.closest('[data-uact]');if(!o||!UA.cur)return;var n=Math.max(0,Math.min(10000,parseInt(o.value,10)||0)),m={};m[o.dataset.uact]=n;adminProgress({activity:m},'Activity updated')});

var acctOpen=false;
function buildAcct(){var dark=document.documentElement.dataset.theme==='dark',it=[],di=digestItems(),pc=pendingCount();
  if(di.length)it.push('<button class="acct-item" role="menuitem" data-go="digest">'+ic('i-cal')+'<span>Daily digest</span><span class="n">'+digestDone()+' of '+di.length+'</span></button>');
  if(D.features.bookmarks)it.push('<button class="acct-item" role="menuitem" data-go="saved">'+ic('i-bm')+'<span>Saved</span><span class="n">'+Object.keys(BM.items||{}).length+'</span></button>');
  if(D.features.theory)it.push('<button class="acct-item" role="menuitem" data-go="pending">'+ic('i-repeat')+'<span>Pending repetition</span><span class="n'+(pc?' hot':'')+'">'+pc+'</span></button>');
  if(D.user.is_admin)it.push('<button class="acct-item" role="menuitem" data-go="users">'+ic('i-users')+'<span>Users</span><span class="n">'+(UA.list?UA.list.length:'')+'</span></button>');
  it.push('<button class="acct-item" role="menuitem" data-act="theme">'+ic(dark?'i-sun':'i-moon')+'<span>'+(dark?'Light mode':'Dark mode')+'</span></button>');
  $('#acctMenu').innerHTML='<div class="acct-head"><b>'+esc(D.user.name)+'</b><span class="mono">'+esc(D.user.email)+'</span></div>'+
    '<button class="acct-item acct-streak'+(streak()?'':' zero')+'" id="acctStreak" role="menuitem" data-go="today" title="Study streak">'+streakRow()+'</button>'+it.join('')+'<div class="acct-sep"></div>'+
    '<a class="acct-item" role="menuitem" href="'+esc(D.links.subscribe)+'" target="_blank" rel="noopener">'+ic('i-msg')+'<span>Subscribe to email digest</span></a>'+
    '<a class="acct-item" role="menuitem" href="'+esc(D.links.unsubscribe)+'" target="_blank" rel="noopener">'+ic('i-ext')+'<span>Unsubscribe</span></a>'+
    (D.local_dev?'':'<button class="acct-item" role="menuitem" data-act="logout">'+ic('i-logout')+'<span>Sign out</span></button>')}
function toggleAcct(){if(acctOpen){closeAcct();return}closeDrawer();buildAcct();$('#acctMenu').classList.add('on');acctOpen=true;layerOn('account',closeAcct);$('#avatar').setAttribute('aria-expanded','true')}
function closeAcct(){if(!acctOpen)return;$('#acctMenu').classList.remove('on');acctOpen=false;layerOff('account');$('#avatar').setAttribute('aria-expanded','false')}
$('#avatar').onclick=function(e){e.stopPropagation();toggleAcct()};
$('#acctMenu').addEventListener('click',function(e){if(e.target.closest('.acct-item')){closeAcct();$('#avatar').focus({preventScroll:true})}});

syncTheme();
var slowT=setTimeout(function(){var n=$('#skelNote');if(n)n.textContent='Waking the server, this can take a few seconds…'},6000);
function bootFail(){clearTimeout(slowT);var v=$('#view');v.removeAttribute('aria-busy');v.innerHTML='<div class="card skelerr" role="alert"><h2 class="serif" style="margin:0">Could not load hack.CCM</h2><p class="muted" style="margin:0">The server did not answer. Check your connection and try again.</p><button class="btn primary" id="bootRetry">Try again</button></div>';$('#bootRetry').onclick=function(){location.reload()}}
function useCatalogue(d){D=d;D.pnotes=[];((D.practical&&D.practical.tiles)||[]).forEach(function(t){t.topics.forEach(function(x){D.pnotes.push({id:x.id,rel:x.id,title:x.title,system:t.title,subtopic:x.subtopic||'',words:x.words,fmt:'html',kind:'practical',order:x.order})})});
  cardIdx=null;artStem=null;S.digest=null;
  if(D.local_dev){$('#logoutBtn').style.display='none';$('#logoutBtn2').style.display='none'}
  $('#avatar').textContent=(D.user.name||'?').charAt(0).toUpperCase()}
function start(d){
  clearTimeout(slowT);$('#view').removeAttribute('aria-busy');useCatalogue(d);
  /* the page entry we are on; a reload keeps its id and the open reader item */
  var st=history.state;H.c=st&&st.p?st:{p:pid(),i:0};H.p=H.c.p;try{history.replaceState(H.c,'')}catch(e){}
  readURL();renderStreak();renderNav();render();S.at=placeOf();syncReader(H.c);hsoon();
  setTimeout(pearlsReady,2500);
  loadBM().then(function(){renderNav();if(S.view==='saved')render();
    /* a topic opened by link is already on screen: update its Save button instead of building the page a second time */
    var b=S.view==='topic'&&$('.hub-actions [data-bm]');if(b&&BM.items[b.dataset.bm]){b.classList.add('saved');b.innerHTML=ic('i-bmf')+'Saved'}
    b=RD&&$('#readerTop [data-bm]');if(b&&BM.items[b.dataset.bm]){b.classList.add('saved');b.innerHTML=ic('i-bmf')+'Saved'}});
  if(D.disclaimer&&!localStorage.getItem('hc2-disclaimer-ok'))modal(md(D.disclaimer),[['I understand',function(){localStorage.setItem('hc2-disclaimer-ok','1')}]],true)}
/* The server's answer after a start from the device copy: redraw only a list page nobody is in the middle of using, and only if it differs. */
function quietRedraw(){renderNav();renderStreak();
  if(T.length||RD||S.cards.session||(S.mcq.run&&S.view==='mcq')||['today','topics','cards','mcq','trials','digest','pending','saved'].indexOf(S.view)<0||$('#modal').classList.contains('on')||/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName))return;
  if(VIEWS[S.view]()===S.html)return;var y=scrollY;render();scrollTo(0,y)}
(function(){var on=false,had=null,fresh=false;
  var net=fetch('/api/redefined/bootstrap',{credentials:'same-origin'}).then(function(r){if(r.status===401){signedOut();return new Promise(function(){})}return r.text()}),
      prog=api('/api/redefined/progress').catch(function(){return null});
  var dev=!ME?Promise.resolve():Promise.all([idbGet('boot'),idbGet('prog')]).then(function(r){var b=r[0];if(fresh||!b||b.u!==ME||b.v!==BV||!b.raw)return;var d=JSON.parse(b.raw);
    if(r[1]&&r[1].u===ME&&r[1].pr)PR=Object.assign(PR,r[1].pr);had=b.raw;on=true;start(d)}).catch(function(e){if(on)throw e});
  Promise.all([net,prog]).then(function(r){var d=r[0]===had?null:JSON.parse(r[0]);if(d&&!d.user)throw new Error('bootstrap');
    fresh=true;mergeProgress(r[1]&&r[1].cards?r[1]:null);
    if(!on){on=true;start(d)}
    else{if(d){var ver=D.pearl_ver;useCatalogue(d);if(D.pearl_ver!==ver){PEARLS=PEARLS_S=pearlsP=null;setTimeout(pearlsReady,500)}}quietRedraw()}
    if(d&&!GONE)idbSet('boot',{u:ME,v:BV,raw:r[0]}).catch(function(){});if(r[1])keepProgress()
  }).catch(function(e){LOC=null;if(fresh)throw e;
    dev.then(function(){if(on)toast('Could not refresh. Showing the copy saved on this device.');else bootFail()})})})();
})();
