/* Antibiotics: the roulette and the coverage grid, ported from the "One flow" prototype.
   Loaded on every portal page, idle until redefined.js calls ABX.mount(host, cards, stylesheet).
   It draws inside a shadow root, so portal styles and this screen's styles cannot reach each other.
   Cards come from GET /api/redefined/abx (portal/abx.py). Scores stay in localStorage on this device and are also saved to the
   signed-in account (GET/PATCH /api/redefined/abx/progress), so they follow the learner between devices. */
window.ABX=(function(){
"use strict";
const $=(q,r=ROOT)=>r.querySelector(q),$$=(q,r=ROOT)=>[...r.querySelectorAll(q)];
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
let ROOT=null,app=null,live=null,over=null,topH=0,gen=0,needSeen="";
const EASE="cubic-bezier(.22,1,.36,1)";
const WORD={first:"First choice",works:"Works",test:"Test first",trap:"Trap",none:"No cover",ungraded:"No data"};
const RANK={first:0,works:1,test:2,trap:3,none:4,ungraded:5};
const ICON={first:'<path d="M2 11l4 4 8-9M10 14l1.500 1.500L20 6"/>',works:'<path d="M4 11l5 5 9-10"/>',test:'<path d="M7.500 7.500a3.500 3.500 0 1 1 5 3.200c-1 .5-1.500 1.200-1.500 2.300M11 17v.1"/>',trap:'<path d="M11 3l9 16H2zM11 9v4M11 16v.1"/>',none:'<path d="M5 5l12 12M17 5L5 17"/>',ungraded:'<path d="M6 11h10"/>'};
const ico=v=>`<svg viewBox="0 0 22 22" fill="none" stroke="var(--${v==="ungraded"?"un":v})" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICON[v]}</svg>`;
const STAR='<svg viewBox="0 0 24 24" fill="none" stroke="var(--ac)" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l2.700 5.800 6.300.8-4.600 4.300 1.200 6.200L12 17l-5.600 3.100 1.200-6.200L3 9.600l6.300-.8z"/></svg>';
const SITE={blood:"Blood",lung:"Lung",urine:"Urine",bladder:"Bladder",abdomen:"Abdomen",csf:"CSF",tissue:"Soft tissue",gut:"Gut"};
const cap=s=>s?s[0].toUpperCase()+s.slice(1):s;
const siteName=s=>SITE[s]||cap(s);
const SETS=[["Everyday Gram-negative",["piperacillin-tazobactam","cefepime","meropenem","amikacin"]],["Newer agents for CRE",["ceftazidime-avibactam","aztreonam-avibactam","meropenem-vaborbactam","cefiderocol"]],["ESBL question",["piperacillin-tazobactam","cefepime","ertapenem","meropenem"]],["MRSA and VRE",["vancomycin","linezolid","daptomycin"]]];
const EASY={"Gram-positives":["polymyxin-b","sulbactam-durlobactam","aztreonam-avibactam","cefiderocol","metronidazole","colistin","aztreonam"],
  "Anaerobes":["polymyxin-b","daptomycin","aztreonam-avibactam","sulbactam-durlobactam","amikacin","colistin","aztreonam","gentamicin"],
  "Nocardia":["polymyxin-b","colistin","aztreonam","aztreonam-avibactam","cefiderocol","sulbactam-durlobactam","metronidazole"],
  gn:["vancomycin","teicoplanin","linezolid","daptomycin","clindamycin","metronidazole","cloxacillin","benzylpenicillin"]};
const PASS=7,MAX=4,KEY="abx-pilot-1";
let D,B={},R={},SITES=[],timers=[],anims=0;
const mq=typeof matchMedia==="function"?matchMedia("(prefers-reduced-motion: reduce)"):{matches:false};
let S={view:"home",deck:null,page:null,phase:"spin",bug:null,opts:[],marks:[],star:null,ans:null,hist:[],rot:0,cdeck:"all",shut:[],q:"",sel:["meropenem","piperacillin-tazobactam","ceftazidime-avibactam"],site:"main",diff:false,open:null,unfold:false,pin:null,calm:null,pick:null,len:3,day:"",gain:0,tip:null,cell:null,swiped:false};
// Kept on this device only: each day's bug and the best score for every bug.
let P={days:{},best:{},spin:{},fill:{},due:[]},wipe=false,ADMIN=false,NAV=null;
// Which screen is up, for the portal's Back button; the picker sheet counts as one.
const spot=()=>S.view+(S.view==="bug"?":"+S.page:"")+(S.pick?"+pick":"");
const calm=()=>S.calm??mq.matches;

/* ---------- data rules ---------- */
// The card for this drug, bug and site; ungraded when nobody checked that site.
function look(b,d,site){
  if(site==="main")site=B[b].site;
  const rows=(D.cells[b]||{})[d]||[];
  return rows.find(c=>c.s===site)||rows.find(c=>c.s==="any"&&c.in.includes(site))||{v:"ungraded",r:"",src:[]};
}
const usable=c=>c.v==="first"||c.v==="works";
// A card may name its partner drugs, or ask for any second active agent: another picked drug that is usable for this bug here.
const SECOND="second active agent";
const partnerOk=(c,sel,b,site)=>!c.p||c.p.some(p=>p===SECOND?sel.some(d=>{const o=look(b,d,site);return o!==c&&usable(o)}):sel.includes(p));
// A combination the card itself lists (B[b].pairs), with every drug of it picked: cover as a pair, never drug by drug.
const pairOn=(b,sel)=>(B[b].pairs||[]).find(p=>p.every(d=>sel.includes(d)));
function standing(b,sel,site){
  const cs=sel.map(d=>look(b,d,site));
  // a listed pair counts at the bug's own site only: elsewhere no row says so, which is neither cover nor a gap
  const pair=pairOn(b,sel),own=site==="main"||site===B[b].site;
  if(cs.every(c=>c.v==="ungraded"))return "blank";
  if(cs.some(c=>usable(c)&&partnerOk(c,sel,b,site)))return "covered";
  if(pair&&own)return "pair";
  if(cs.some(usable))return "partner";
  if(cs.some(c=>c.v==="test"))return "test";
  if(pair||cs.some(c=>c.v==="ungraded"))return "part";
  return "gap";
}
const keep=()=>{try{localStorage.setItem(KEY,JSON.stringify(P))}catch{}push()};
/* ---------- the account copy: scores merge up (the higher one wins), so no device loses what another earned ---------- */
const PROG="/api/redefined/abx/progress";
const call=(url,method,body)=>fetch(url,{method,credentials:"same-origin",keepalive:true,headers:body?{"Content-Type":"application/json"}:undefined,body:body?JSON.stringify(body):undefined}).then(r=>r.ok?r.json():Promise.reject(r.status));
let pushT=null,sent="";
const snap=()=>JSON.stringify({best:P.best,days:P.days,spin:P.spin,fill:P.fill,due:P.due});
function adopt(m,union){
  for(const k of["best","fill","spin"])for(const[id,v]of Object.entries(m[k]||{}))if((k==="spin"?R:B)[id])P[k][id]=Math.max(P[k][id]||0,+v||0);
  for(const[d,v]of Object.entries(m.days||{}))if(!P.days[d]&&B[v&&v.b])P.days[d]={b:v.b,t:+v.t||0};
  const due=(m.due||[]).filter(b=>B[b]);P.due=(union?[...new Set([...P.due,...due])]:due).slice(0,12);
}
function push(now){clearTimeout(pushT);pushT=setTimeout(flush,now?0:1200)}
function flush(){
  clearTimeout(pushT);const s=snap();if(s===sent)return;
  call(PROG,"PATCH",JSON.parse(s)).then(m=>{sent=s;adopt(m,false);try{localStorage.setItem(KEY,JSON.stringify(P))}catch{}},()=>{pushT=setTimeout(flush,30000)});
}
// On opening: take the account's scores in, then send back whatever this device has that the account lacks.
function pull(mine){
  call(PROG,"GET").then(m=>{if(mine!==gen)return;adopt(m,true);try{localStorage.setItem(KEY,JSON.stringify(P))}catch{}
    if(ROOT&&!S.pick&&["home","brd"].includes(S.view))draw();flush()},()=>{})}
const recall=(o)=>{try{o??=JSON.parse(localStorage.getItem(KEY)||"{}");
  for(const[k,v]of Object.entries(o.days||{}))if(/^\d{4}-\d\d-\d\d$/.test(k)&&v&&B[v.b])P.days[k]={b:v.b,t:+v.t||0};
  for(const[k,v]of Object.entries(o.best||{}))if(B[k])P.best[k]=+v||0;
  for(const[k,v]of Object.entries(o.spin||{}))if(R[k])P.spin[k]=+v||0;
  for(const[k,v]of Object.entries(o.fill||{}))if(B[k])P.fill[k]=+v||0;
  P.due=[...new Set([...(P.due||[]),...(Array.isArray(o.due)?o.due:[])].filter(b=>B[b]))].slice(0,12)}catch{}};
const addDue=(b,ok)=>{P.due=ok?P.due.filter(x=>x!==b):[b,...P.due.filter(x=>x!==b)].slice(0,12)};
const mastered=(list=playable())=>list.filter(b=>P.best[b.id]>=PASS).length;
const playable=()=>D.bugs.filter(b=>b.play);
const deck=()=>D.decks.find(d=>d.id===S.deck)||D.decks[0];
const deckOf=b=>D.decks.find(d=>d.bugs.includes(b));
// The bugs on the wheel: the chosen deck, or the deck of the bug in hand when that one is from another (the day's bug).
const wheelBugs=()=>(S.bug&&!deck().bugs.includes(S.bug)&&deckOf(S.bug)||deck()).bugs.map(b=>B[b]);
// A small deck goes round more than once, so the wheel always has at least six wedges.
const wedges=()=>{const l=wheelBugs();return Array.from({length:l.length*Math.ceil(6/l.length)},(_,i)=>l[i%l.length])};
const inHand=()=>["bet","verdict","why"].includes(S.phase);
function freshSpin(){S.phase="spin";S.bug=null;S.day="";S.pin=null;S.tip=null;S.open=null;S.cell=null;if(S.hist.length>=S.len)S.hist=[]}
/* the day: one bug and one set of eight drugs, worked out from the date, so everyone gets the same */
const dayKey=(d=new Date())=>`${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,"0")}-${String(d.getDate()).padStart(2,"0")}`;
const dayNo=k=>{const[y,m,d]=k.split("-").map(Number);return Math.round(Date.UTC(y,m-1,d)/864e5)};
const dayOf=n=>new Date(n*864e5).toISOString().slice(0,10); // n is a plain day count, so UTC is right here
let rnd=Math.random;
function seeded(seed,f){let a=seed*2654435761>>>0;rnd=()=>{a=a+0x6D2B79F5>>>0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
  try{return f()}finally{rnd=Math.random}}
function dayBug(k){const n=dayNo(k),len=playable().length,c=Math.floor(n/len),ids=playable().map(b=>b.id).sort(),deck=x=>seeded(x+11,()=>mix(ids));
  const now=deck(c),before=deck(c-1);if(now[0]===before[len-1])[now[0],now[1]]=[now[1],now[0]];return now[n-c*len]}
function streak(){let n=dayNo(dayKey()),c=0;if(!P.days[dayOf(n)])n--;while(P.days[dayOf(n)]){c++;n--}return c}
const masked=b=>b===S.bug&&S.phase==="bet";
// The grid's bugs: every one, or one deck's. The bug from this round stays whichever deck is chosen.
const gridBugs=()=>{const d=D.decks.find(x=>x.id===S.cdeck);return D.bugs.map(b=>b.id).filter(b=>!d||d.bugs.includes(b)||b===S.pin)};
const mix=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
// Eight options: 1 or 2 first choices, 1 or 2 that work, a trap where one exists, near misses, at most one easy one.
function pickEight(b){
  const bug=B[b],v=d=>look(b,d.id,bug.site).v,by=k=>mix(D.drugs.filter(d=>v(d)===k));
  const f=by("first"),w=by("works"),t=by("trap"),x=by("test"),n=by("none");
  const easyIds=EASY[bug.n]||EASY[bug.g]||EASY.gn,easy=n.filter(d=>easyIds.includes(d.id)),hard=n.filter(d=>!easyIds.includes(d.id));
  const out=[],add=(a,k)=>{while(k-->0&&a.length&&out.length<8)out.push(a.shift())},r=()=>1+(rnd()<.5);
  add(f,r());add(w,r());add(t,r());add(x,rnd()<.5?1:0);
  const cls=new Set(out.map(d=>d.c));hard.sort((p,q)=>cls.has(q.c)-cls.has(p.c));
  add(easy,rnd()<.35?1:0);add(hard,8);add(t,8);add(x,8);add(w,8);add(f,8);add(easy,8);
  return mix(out).map(d=>d.id);
}
function scoreOf(b,opts,marks,star){
  const site=B[b].site,row=opts.map(d=>{const c=look(b,d,site),m=marks.includes(d);
    return{d,c,m,ok:c.v==="test"||(c.v==="first"||c.v==="works")===m}});
  const sv=star&&look(b,star,site).v;const top=row.some(r=>r.c.v==="first");let bonus=sv==="first"||(sv==="works"&&!top)?2:sv==="works"?1:0;
  const spare=star&&R[star].a==="Reserve"&&row.some(r=>r.c.v==="first"&&R[r.d].a!=="Reserve")?1:0;
  return{row,bonus,spare,total:Math.max(0,row.filter(r=>r.ok).length+bonus-spare)};
}
const result=()=>scoreOf(S.bug,S.opts,S.marks,S.star);
function nextBug(){
  const mine=deck().bugs,due=(S.due||[]).find(b=>mine.includes(b));
  if(due){S.due=S.due.filter(b=>b!==due);return due}
  const seen=S.hist.map(h=>h.b),missed=S.hist.filter((h,i)=>h.t<7&&mine.includes(h.b)&&S.hist.length-i>=3&&seen.lastIndexOf(h.b)===i).map(h=>h.b);
  if(missed.length&&Math.random()<.5)return mix(missed)[0];
  // a bug scored under 7 on an earlier visit comes back, about every other spin
  const back=P.due.filter(b=>mine.includes(b)&&b!==seen[seen.length-1]);
  if(back.length&&Math.random()<.5)return mix(back)[0];
  const fresh=mine.filter(b=>!seen.includes(b));
  return mix(fresh.length?fresh:mine.filter(b=>b!==seen[seen.length-1]))[0];
}
// What the round hands to the grid: the star, the first choice, what was misjudged, then other marks.
function handOver(){
  const r=result(),firsts=r.row.filter(x=>x.c.v==="first").sort((a,b)=>(R[a.d].a==="Reserve")-(R[b.d].a==="Reserve")).map(x=>x.d);
  return[...new Set([S.star,firsts[0],...r.row.filter(x=>!x.ok).map(x=>x.d),...S.marks,...firsts])].filter(Boolean).slice(0,MAX);
}

/* ---------- motion: remember where each named part was, redraw, move it from there ---------- */
const inView=r=>r.bottom>-40&&r.top<innerHeight+40&&r.width>0;
function shot(){const m=new Map();for(const e of $$("[data-f]"))m.set(e.dataset.f,{r:e.getBoundingClientRect(),v:e.dataset.v,e});return m}
function play(old,swap){
  if(calm()||typeof app.animate!=="function")return;
  const seen=new Set();let i=0;
  for(const e of $$("[data-f]")){
    const k=e.dataset.f,o=old.get(k)||(e.dataset.from&&old.get(e.dataset.from)),r=e.getBoundingClientRect();
    seen.add(k);if(e.dataset.from)seen.add(e.dataset.from);
    if(!inView(r)&&!(o&&inView(o.r)))continue;
    const wait=Math.min(+(e.dataset.i||0)*28,320);
    if(!o&&e.dataset.open){e.animate([{clipPath:"inset(0 0 100% 0)",opacity:.2},{clipPath:"inset(0 0 0 0)",opacity:1}],{duration:480,easing:EASE});continue}
    if(!o){e.animate([{opacity:0,transform:"translateY(10px)"},{opacity:1,transform:"none"}],{duration:320,delay:wait,easing:EASE,fill:"backwards"});i++;continue}
    const x=o.r.left-r.left,y=o.r.top-r.top,z=e.dataset.z?o.r.width/r.width:1;
    if(Math.abs(x)+Math.abs(y)>1||Math.abs(z-1)>.02)e.animate([{transformOrigin:"0 0",transform:`translate(${x}px,${y}px) scale(${z})`},{transformOrigin:"0 0",transform:"none"}],{duration:e.dataset.z?620:480,easing:EASE});
    if(e.dataset.v&&o.v&&e.dataset.v!==o.v&&e.firstElementChild)for(const c of e.children)c.animate([{transform:"rotateX(90deg)",opacity:0},{transform:"none",opacity:1}],{duration:340,delay:wait,easing:EASE,fill:"backwards"});
  }
  let g=0;for(const[k,o]of old)if(!seen.has(k)&&inView(o.r)&&g++<30){
    const c=o.e.cloneNode(true);c.removeAttribute("data-f");c.classList.add("ghost");c.setAttribute("aria-hidden","true");c.inert=true;
    for(const n of [c,...c.querySelectorAll("[id],[data-k],[data-a]")])for(const k of ["id","data-k","data-a"])n.removeAttribute(k);
    Object.assign(c.style,{left:o.r.left+"px",top:o.r.top+"px",width:o.r.width+"px",height:o.r.height+"px"});
    ROOT.querySelector(".abx").append(c);const done=()=>c.remove();
    const shut_=o.e.dataset.open&&!swap;
    c.animate(shut_?[{clipPath:"inset(0 0 0 0)",opacity:1},{clipPath:"inset(0 0 100% 0)",opacity:.2}]:[{opacity:swap?.6:1},{opacity:0}],{duration:shut_?400:180,easing:shut_?EASE:"ease"}).onfinish=done;setTimeout(done,shut_?500:400);
  }
}
function go(change,opt={}){
  const old=shot(),key=ROOT.activeElement?.dataset?.k;
  change();draw();
  if(opt.top)scrollTo(0,0);
  if(opt.to)$(opt.to)?.scrollIntoView({block:"start"});
  play(old,opt.top);
  if(opt.focus)$(opt.focus)?.focus({preventScroll:true});
  else if(key)$$("[data-k]").find(e=>e.dataset.k===key)?.focus({preventScroll:true});
  if(opt.say)say(opt.say);
}
const say=t=>{live.textContent="";setTimeout(()=>live.textContent=t,30)};
const later=(f,ms)=>timers.push(setTimeout(f,ms));
const stop=()=>{timers.forEach(clearTimeout);timers=[];spinNow=null};

/* ---------- the bug under the microscope: Gram-negatives pink, Gram-positives violet ---------- */
// rod: x, y, angle, length. cocci: x, y, and the angle of an oval one.
const RODS=[[30,30,20,1],[58,22,-35,1],[72,46,70,1],[44,50,-12,1],[24,58,80,1],[62,70,25,1],[38,78,-28,1]];
const LOOK={
  "E. coli":{w:9,l:15},"K. pneumoniae":{w:11,l:9,halo:1},"E. cloacae":{w:9,l:11},"S. marcescens":{w:8,l:7},
  "P. aeruginosa":{w:5.5,l:18,bend:3},"S. maltophilia":{w:5.5,l:13},
  "A. baumannii":{dots:[[30,28],[39,33],[62,24],[70,30],[50,50],[59,54],[24,56],[27,66],[74,58],[70,68],[42,76],[52,78]],rad:6.2,wide:1.18},
  "S. aureus":{dots:[[42,30],[52,26],[34,38],[46,40],[57,37],[66,33],[38,49],[50,50],[61,47],[71,44],[45,59],[56,59],[66,57],[51,69],[25,70],[33,75],[74,74]],rad:5.8},
  "E. faecium":{dots:[[24,36],[33,31],[42,27],[51,25],[62,42],[70,48],[77,55],[28,60],[37,63],[46,65],[55,68],[64,72],[50,45]],rad:5,wide:1.2},
  "E. faecalis":{dots:[[27,30],[36,27],[60,22],[68,28],[74,36],[40,48],[49,52],[22,58],[28,66],[62,60],[71,57],[44,74],[53,76],[62,78]],rad:5,wide:1.2},
  // pointed pairs inside a capsule
  "Pneumococcus":{dots:[[29,32,30],[39,38,30],[62,25,-40],[71,18,-40],[63,56,75],[66,67,75],[30,65,-15],[41,62,-15],[46,82,10],[57,84,10]],rad:4.4,wide:1.45,halo:1},
  // small clusters
  "CoNS":{dots:[[30,32],[38,29],[36,39],[62,30],[70,36],[64,41],[42,60],[50,64],[46,71],[55,56],[68,66],[26,62]],rad:4.6},
  // chains
  "S. pyogenes":{dots:[[22,40],[29,35],[36,32],[43,32],[50,35],[57,39],[64,42],[71,42],[28,68],[35,64],[42,62],[49,63],[56,67],[63,71],[70,72],[62,22],[69,24],[76,28]],rad:3.8},
  // short Gram-positive rods
  "Listeria":{w:6,l:8,pos:true},
  // long rods, some with an oval spore near one end
  "C. difficile":{w:7,l:17,pos:true,spores:[[36,32],[66,49],[34,74]]},
  // kidney-shaped pairs
  "Meningococcus":{dots:[[32,34,0],[41,34,0],[62,30,90],[62,39,90],[47,57,35],[54,62,35],[27,64,-60],[31,56,-60],[68,66,10],[77,68,10]],rad:6,wide:.68},
  // thin pink rods
  "Legionella":{w:4,l:17},"B. pseudomallei":{w:6,l:12},"B. cepacia":{w:6.5,l:11},
  // neutral grey: no cell wall, or not stained by Gram. Rings, small coccobacilli and a spiral.
  "Mycoplasma":{dots:[[30,34],[44,27],[60,35],[72,30],[36,52],[53,49],[67,55],[28,68],[45,73],[60,69],[73,66],[50,62]],rad:3.9,neutral:1,halo:1},
  "Scrub typhus":{dots:[[28,36,20],[40,30,-30],[56,34,40],[68,40,-10],[34,54,60],[50,50,0],[64,58,30],[30,70,-40],[46,70,10],[60,74,-20],[72,70,50]],rad:3.1,wide:1.6,neutral:1},
  "Leptospira":{coil:1,neutral:1},
  // violet branching filaments
  "Nocardia":{fil:1,pos:true},
  // pale rods of uneven length
  "B. fragilis":{w:8,l:12,rods:[[30,30,20,1.3],[60,24,-35,.6],[72,48,70,1.1],[44,52,-12,.7],[26,62,80,1],[62,72,25,.55],[40,78,-28,1.2],[50,36,100,.5]]}
};
function mic(id){
  const b=B[id],k=LOOK[b.n]||{w:9,l:12},pos=k.pos??b.g==="Gram-positives",neu=!!k.neutral,a=neu?"#5E6B73":pos?"#5B3FA8":"#CF3F76",hi=neu?"#AAB5BB":pos?"#A794E0":"#F19ABB",f=x=>+x.toFixed(1);
  const rod=([x,y,g,n],w,c,sh=0)=>{const t=g*Math.PI/180,dx=Math.cos(t)*k.l*n/2,dy=Math.sin(t)*k.l*n/2,q=k.bend||0;
    return`<path d="M${f(x-dx-sh)} ${f(y-dy-sh)}Q${f(x-sh-Math.sin(t)*q)} ${f(y-sh+Math.cos(t)*q)} ${f(x+dx-sh)} ${f(y+dy-sh)}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/>`};
  const oval=([x,y,g=0],grow,c)=>`<ellipse cx="${x}" cy="${y}" rx="${f(k.rad*(k.wide||1)+grow)}" ry="${f(k.rad+grow)}" fill="${c}"${g?` transform="rotate(${g} ${x} ${y})"`:""}/>`;
  const wave=(y,p)=>`<path d="M${8+p} ${y}q5.5 -10 11 0t11 0t11 0t11 0t11 0t11 0t11 0t11 0" fill="none" stroke="${a}" stroke-width="3.4" stroke-linecap="round" transform="translate(${-p} 0)"/><path d="M${8+p} ${y-1.4}q5.5 -10 11 0t11 0t11 0t11 0t11 0t11 0t11 0t11 0" fill="none" stroke="${hi}" stroke-width="1" stroke-linecap="round" transform="translate(${-p} 0)"/>`;
  const fil=[["M16 82C26 66 34 58 46 48S64 34 82 26",4.2],["M46 48C54 58 60 66 76 72",3.6],["M30 62C24 52 20 44 22 32",3.2],["M64 36C68 46 80 50 86 46",3],["M58 40C58 30 54 22 48 16",3]].map(([d,w])=>`<path d="${d}" fill="none" stroke="${a}" stroke-width="${w}" stroke-linecap="round"/><path d="${d}" fill="none" stroke="${hi}" stroke-width="${w*.28}" stroke-linecap="round" transform="translate(-.8 -.8)"/>`).join("");
  const body=k.coil?wave(30,0)+wave(52,5)+wave(74,2):k.fil?fil:k.dots?(k.halo?k.dots.map(d=>oval(d,3.5,"#FFFFFF")).join(""):"")+k.dots.map(d=>{const[x,y]=d;return`${oval(d,0,a)}<circle cx="${f(x-k.rad*.3)}" cy="${f(y-k.rad*.35)}" r="${f(k.rad*.32)}" fill="${hi}"/>`}).join("")
    :(k.rods||RODS).map(q=>(k.halo?rod(q,k.w+9,"#FFFFFF"):"")+rod(q,k.w,a)+rod(q,k.w*.26,hi,k.w*.17)).join("");
  const spores=(k.spores||[]).map(([x,y])=>`<ellipse cx="${x}" cy="${y}" rx="5.5" ry="4" fill="#FFFFFF" stroke="${a}" stroke-width="2.5"/>`).join("");
  return`<svg class="mic" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="50" fill="${neu?"#E8EDEF":pos?"#EDE7FA":"#FBE0E9"}"/>${body}${spores}</svg>`;
}

/* ---------- wheel ---------- */
let spinNow=null;
const pt=(r,a)=>{a=a*Math.PI/180;return(r*Math.cos(a)).toFixed(2)+" "+(r*Math.sin(a)).toFixed(2)};
function wheel(mini){
  const list=wedges(),n=list.length,step=360/n,hit=S.phase==="landed"&&!mini?S.bug:null;
  const col={"Enterobacterales":"gn","Non-fermenters":"nf","Gram-positives":"gp","Anaerobes":"ot","Atypical and others":"ot"};
  return`<div class="wheel${mini?" mini":""}" data-f="wheel" data-z="1"><svg class="disc" viewBox="-104 -104 208 208" style="transform:rotate(${S.rot}deg)" role="img" aria-label="Wheel of ${new Set(list.map(b=>b.id)).size} bacteria">
  <circle r="103" fill="var(--hub)"/>${list.map((b,i)=>{const a=i*step,h=step/2;
  return`<g class="${hit&&hit!==b.id?"off":""}"><path d="M0 0L${pt(99,a-h)}A99 99 0 0 1 ${pt(99,a+h)}Z" fill="var(--${col[b.g]}${i%2+1})" stroke="var(--bg)" stroke-width="1"/><g transform="rotate(${a})" fill="var(--wt)"><text x="88" y="-1.200" text-anchor="end" font-size="8.500" font-style="italic">${esc(b.n)}</text><text x="88" y="8.400" text-anchor="end" font-size="${b.t.length>13?"7.400":"8.400"}" style="font-weight:400">${esc(b.t)}</text></g></g>`}).join("")}
  ${list.map((b,i)=>`<circle cx="${pt(100,i*step+step/2).split(" ")[0]}" cy="${pt(100,i*step+step/2).split(" ")[1]}" r="2.600" fill="var(--bg)"/>`).join("")}</svg>
  <svg class="ptr" viewBox="0 0 44 36" aria-hidden="true"><path d="M2 18L42 3V33Z" fill="var(--ac)" stroke="var(--bg)" stroke-width="2"/></svg>
  ${mini||hit?`<span class="field">${mic(S.bug)}</span>`:`<button class="hub" data-a="spin" data-k="spin" aria-label="Spin the wheel">Spin</button>`}</div>`;
}
function spin(){
  if(S.phase==="spinning"){spinNow?.();return}
  if(S.phase!=="spin")return;
  S.bug=null;
  const id=nextBug(),list=wedges(),at=mix(list.map((b,i)=>b.id===id?i:-1).filter(i=>i>=0)),i=at[0],step=360/list.length,from=S.rot;
  const end=from+1440+(((-i*step-from)%360)+360)%360+(Math.random()-.5)*step*.5;
  S.phase="spinning";S.bug=id;say("Spinning");
  const disc=$(".disc",app),ptr=$(".ptr",app),mine=gen;let over_=false,t0=null;const T=2100;
  const finish=()=>{if(over_||mine!==gen)return;over_=true;spinNow=null;if(S.phase!=="spinning")return;
    S.rot=end;S.phase="landed";draw();if(!calm()&&app.animate)$(".field",app)?.animate([{transform:"scale(.4)",opacity:0},{transform:"none",opacity:1}],{duration:420,easing:EASE});say(`${B[id].full}, ${B[id].t}, ${B[id].site}`);later(deal,calm()?500:900)};
  spinNow=finish;
  if(calm()||typeof requestAnimationFrame!=="function"){finish();return}
  const tick=t=>{if(over_||mine!==gen)return;t0??=t;const p=Math.min((t-t0)/T,1),q=1-Math.pow(1-p,3.4),now=from+(end-from)*q;
    disc.style.transform=`rotate(${now}deg)`;
    const speed=(1-p)*1.2,peg=(((now+step/2)%step)+step)%step/step;ptr.style.transform=`rotate(${p<1?-(1-peg)*22*Math.min(1,.35+speed):0}deg)`;
    p<1?requestAnimationFrame(tick):finish()};
  requestAnimationFrame(tick);later(finish,T+500);
}
function deal(){
  if(S.phase!=="landed")return;
  go(()=>{S.phase="bet";S.opts=S.day?seeded(dayNo(S.day),()=>pickEight(S.bug)):pickEight(S.bug);S.gain=0;S.marks=[];S.star=null;S.ans=null;S.pin=null;if(S.open===S.bug)S.open=null},{top:S.view==="game",focus:S.view==="game"?"#gh":null});
}
function doShow(){
  const t=result().total,had=P.best[S.bug]||0;S.phase="verdict";S.tip=null;S.gain=t>=PASS&&had<PASS?1:0;P.best[S.bug]=Math.max(had,t);addDue(S.bug,t>=PASS);
  if(S.day)P.days[S.day]={b:S.bug,t};else S.hist.push({b:S.bug,t});
}
function doAgain(){S.view=S.day?"home":"game";S.pick=null;S.day="";S.phase=S.hist.length>=S.len?"sum":"spin";if(S.phase==="spin")S.bug=null;S.pin=null;S.open=null;S.cell=null;S.tip=null}
function doCompare(){S.view="compare";S.open=null;S.cell=null;if(isDone()&&S.pin!==S.bug){S.sel=handOver();S.pin=S.bug;S.site="main";S.diff=false}}
const isDone=()=>["verdict","why"].includes(S.phase);
function show(){
  if(!S.star){say("Star your first choice before the verdicts");$("#hint").textContent=S.marks.length?"Tap a star to name your first choice.":"Mark what covers it, then star one.";return}
  go(()=>{doShow();keep()},{top:true,focus:"#gh",say:`${result().total} out of 10`});
}
function again(){stop();go(doAgain,{top:true,focus:"#gh"})}
function toCompare(){
  go(()=>{S.pin=null;doCompare()},{top:true,focus:"#ch"});
}

/* ---------- swipe: the next or previous section follows the finger ---------- */
// What a swipe leads to: 1 is forward, -1 is back. Null where there is nothing that way.
function hop(dir){
  if(S.pick||!["game","compare"].includes(S.view))return null;
  if(S.view==="compare")return dir<0?()=>{S.view="game";if(isDone())S.phase="why"}:isDone()?doAgain:null;
  if(dir>0)return{spin:doCompare,bet:S.star?doShow:null,verdict:()=>{S.phase="why"},why:doCompare}[S.phase]||null;
  return S.phase==="why"?()=>{S.phase="verdict"}:null;
}
const screen=()=>S.view==="game"?`<section class="game">${GAME[S.phase]()}</section>`:VIEW[S.view]();
function preview(change){
  const s=S,p=P;S=JSON.parse(JSON.stringify(S));P=JSON.parse(JSON.stringify(P));
  try{change();return{html:screen(),wide:S.view==="compare"}}finally{S=s;P=p}
}
let sw=null,noTap=0;
const stageTop=()=>{const e=$(".stage",app);return e?e.getBoundingClientRect().top-45-topH:0};
function swStart(e){
  if(sw||e.pointerType==="mouse"||!e.isPrimary||!e.target.closest?.(".stage")||e.target.closest(".decks"))return;
  sw={id:e.pointerId,x:e.clientX,y:e.clientY,t:e.timeStamp,dx:0,on:false};
}
function swMove(e){
  if(!sw||sw.done||e.pointerId!==sw.id)return;
  const dx=e.clientX-sw.x,dy=e.clientY-sw.y;
  if(!sw.on){if(Math.abs(dy)>12&&Math.abs(dy)>Math.abs(dx)){sw=null;return}if(Math.abs(dx)<14||Math.abs(dx)<Math.abs(dy)*1.6)return;sw.on=true;sw.x=e.clientX;sw.w=innerWidth;return}
  const dir=dx<0?1:-1;
  if(dir!==sw.dir){sw.near?.remove();sw.near=null;sw.dir=dir;sw.hop=hop(dir);
    if(sw.hop&&!calm()){const v=preview(sw.hop),n=document.createElement("div");n.className="pane near flow"+(v.wide?" wideflow":"");n.inert=true;n.setAttribute("aria-hidden","true");n.innerHTML=v.html;
      n.style.top=Math.max(0,-stageTop())+"px";$(".stage",app).append(n);sw.near=n}}
  sw.dx=dx;sw.v=(e.clientX-(sw.lx??e.clientX))/Math.max(1,e.timeStamp-(sw.lt??e.timeStamp));sw.lx=e.clientX;sw.lt=e.timeStamp;
  if(!calm())place(sw.hop?dx:dx*.22);
}
function place(x){$(".stage>.pane",app).style.transform=x?`translateX(${x}px)`:"";if(sw?.near)sw.near.style.transform=`translateX(${x+sw.dir*sw.w}px)`}
function swEnd(e){
  if(!sw||sw.done||e.pointerId!==sw.id)return;
  if(!sw.on){sw=null;return}
  noTap=Date.now()+350;
  const g=sw,mine=gen,go_=e.type==="pointerup"&&g.hop&&(Math.abs(g.dx)>g.w*.28||(Math.abs(g.dx)>30&&-g.v*g.dir>.45));
  if(e.type==="pointerup"&&!g.hop&&g.dir>0&&S.phase==="bet"&&S.view==="game")A.show();
  const land=()=>{if(mine!==gen)return;g.near?.remove();sw=null;if(!go_){const m=$(".stage>.pane",app);if(m)m.style.transform="";return}turn(g.hop)};
  g.done=true;
  const main=$(".stage>.pane",app);
  if(calm()||!main?.animate){land();return}
  const from=main.style.transform||"none",to=go_?-g.dir*g.w:0,o={duration:go_?240:200,easing:EASE,fill:"forwards"};
  if(g.near)g.near.animate([{transform:g.near.style.transform},{transform:`translateX(${to+g.dir*g.w}px)`}],o);
  const a=main.animate([{transform:from},{transform:`translateX(${to}px)`}],o);let once=false;const end=()=>{if(once)return;once=true;a.cancel?.();land()};a.onfinish=end;setTimeout(end,320);
}
function turn(change){
  const y=stageTop(),mark=$("[data-f=stepmark]")?.getBoundingClientRect();
  stop();change();S.swiped=true;keep();draw();
  if(y<0)scrollBy(0,stageTop());
  const m=$("[data-f=stepmark]");if(m&&mark&&m.animate&&!calm()){const n=m.getBoundingClientRect();m.animate([{transform:`translateX(${mark.left-n.left}px)`},{transform:"none"}],{duration:300,easing:EASE})}
  $(S.view==="compare"?"#ch":"#gh")?.focus({preventScroll:true});say($(".steps [aria-current],.steps [aria-selected=true]")?.textContent||"");
}
const swipeTip=t=>S.swiped||!t?"":`<p class="swipe">${t}<svg viewBox="0 0 22 22" fill="none" stroke="var(--ac)" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 11H4M10 5l-6 6 6 6"/></svg></p>`;

/* ---------- roulette screens ---------- */
const CHEV='<svg class="chev" viewBox="0 0 22 22" fill="none" stroke="var(--mut)" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 8l6 6 6-6"/></svg>';
const keyRow=(more="")=>`<div class="key">${Object.keys(WORD).map(v=>`<span>${ico(v)}${WORD[v]}</span>`).join("")}${more}</div>`;
const drugName=p=>R[p]?R[p].n:cap(p);
const inline=n=>n[0].toLowerCase()+n.slice(1);
const terms=c=>`${c.if?` Only if ${esc(c.if)}.`:""}${c.p?` Partner: ${esc(c.p.map((p,i)=>i?inline(drugName(p)):drugName(p)).join(" or "))}.`:""}`;
const bugHead=(right="")=>{const b=B[S.bug];return`<div class="head">${wheel(true)}<div><h2 id="gh" tabindex="-1"><span class="bug" data-f="b:${b.id}" style="display:inline-block">${esc(b.full)}</span></h2><div class="tags" data-f="t"><span class="tag">${esc(b.t)}</span><span class="tag">${siteName(b.site)}</span></div></div>${right}</div>`};
function session(){
  if(!S.hist.length||S.day)return"";
  return`<div class="sess" aria-label="This round">${S.hist.map(h=>`<s class="${h.t>=7?"g":"r"}" title="${esc(B[h.b].n)} ${esc(B[h.b].t)}">${h.t}</s>`).join("")}${Array.from({length:Math.max(0,S.len-S.hist.length)},()=>'<s class="e"></s>').join("")}${S.phase!=="bet"&&S.phase!=="sum"?'<button class="link" data-a="end" data-k="end">End round</button>':""}</div>`;
}
const nextWord=()=>S.day?"Back to all decks":S.hist.length>=S.len?"See the round":"Next spin";
const RIGHT='<svg class="chev r" viewBox="0 0 22 22" fill="none" stroke="var(--mut)" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 5l6 6-6 6"/></svg>';
function dayRow(){
  const k=dayKey(),p=P.days[k],hand=S.day===k&&inHand(),id=hand?S.bug:p?p.b:dayBug(k),n=streak(),run=n>1?` ${n} days in a row.`:n?" Day 1 of a streak.":"";
  const inner=`<span class="pic">${mic(id)}</span><span class="tx"><b>${p?`Today: ${p.t} out of 10`:"Bug of the day"}</b><small>${bugName(id)}.${run}</small></span>${hand?'<span class="go">Resume</span>':p?"":'<span class="go">Play</span>'}`;
  return p&&!hand?`<div class="day" data-f="day">${inner}</div>`:`<button class="day" data-a="day" data-k="day" data-f="day">${inner}</button>`;
}
// The names in a deck, for its tile.
const holds=d=>{const l=[...new Set(d.bugs.map(b=>B[b].n))];return l.slice(0,3).join(", ")+(l.length>3?" and more":"")};
// The drawing on a deck tile; the joined deck shows a Gram-positive so that two tiles do not look alike.
const face=d=>d.id==="mixed"&&d.bugs.find(b=>B[b].g==="Gram-positives")||d.bugs[0];
function home(){
  const all=playable();
  return`${dayRow()}<h2 id="gh" tabindex="-1" class="sec">Pick a deck to spin</h2>
  <ul class="rack">${D.decks.map((d,i)=>{const l=d.bugs.map(b=>B[b]),m=mastered(l);return`<li data-f="deck:${d.id}" data-i="${i}"><button class="glass" data-a="odeck" data-x="${d.id}" data-k="d${d.id}"><span class="end"><span>${mic(face(d))}</span></span><span class="txt"><b>${esc(d.n)}</b><small>${esc(holds(d))}</small><span class="pips">${l.map(b=>`<s class="${P.best[b.id]>=PASS?"on":""}"></s>`).join("")}<em>${m} of ${l.length}<span class="sr"> mastered</span></em></span></span></button></li>`}).join("")}</ul>
  ${spinPool().length?`<h3 class="shelf">More ways to play</h3><div class="two modes"><button class="mode" data-a="modeD" data-k="modeD"><b>Drug spin</b><small>A drug comes up. Mark the bugs it covers.</small><em>${spinDone()} of ${spinPool().length} drugs at ${PASS8}+</em></button><button class="mode" data-a="modeF" data-k="modeF"><b>Fill the board</b><small>One bug, eight drugs. Give each its verdict.</small><em>${fillDone()} of ${all.length} bugs at ${PASS8}+</em></button></div>`:""}
  <div class="two"><button class="btn" data-a="tocmp" data-k="tocmp">Compare drugs</button><button class="btn" data-a="lib" data-k="lib">Bug library</button></div>
  <button class="more" data-a="brd" data-k="brd">Mastery board: ${mastered()} of ${all.length}${RIGHT}</button>${ADMIN?`<button class="more" data-a="reports" data-k="reports">Wrong-verdict reports${REPS?`: ${repsOpen()} open`:""}${RIGHT}</button>`:""}`;
}
function lib(){
  const row=b=>`<li><button data-a="page" data-x="${b}" data-k="g${b}"><span class="pic">${mic(b)}</span><span class="tx"><i>${esc(B[b].full)}</i><small>${esc(B[b].t)}, ${siteName(B[b].site)}</small></span>${RIGHT}</button></li>`;
  const rest=D.bugs.filter(b=>!b.play).map(b=>b.id);
  return`<h2 id="gh" tabindex="-1" class="sec">Bug library</h2>${[...D.decks.map(d=>[d.n,d.bugs]),["Not on the wheel",rest]].filter(x=>x[1].length).map(([n,l])=>`<h3 class="shelf">${esc(n)}</h3><ul class="lib">${l.map(row).join("")}</ul>`).join("")}`;
}
function bugPage(){
  const b=B[S.page],head=`<div class="head"><span class="pic">${mic(b.id)}</span><div><h2 id="gh" tabindex="-1"><span class="bug">${esc(b.full)}</span></h2><div class="tags"><span class="tag">${esc(b.t)}</span><span class="tag">${siteName(b.site)}</span></div></div></div>`;
  // no peeking at the bug being bet on
  if(masked(b.id))return`${head}<p class="ask">This bug is in play. Place your bet first.</p><div class="acts"><button class="btn p" data-a="game" data-k="game">Back to your bet</button></div>`;
  const rows=D.drugs.map(d=>({d:d.id,c:look(b.id,d.id,b.site)})).filter(x=>x.c.v!=="ungraded");
  const extra=[["If not available",b.alt],["India",b.india]].filter(m=>m[1]).map(([h,x])=>`<div><h3>${h}</h3><p>${esc(x)}</p></div>`).join("");
  return`${head}<div class="facts"><div><h3>Mechanism</h3><p>${esc(b.mech)}</p></div><div><h3>Lab clue</h3><p>${esc(b.lab)}</p></div></div>
  <h3 class="shelf">Antibiotics, ${siteName(b.site)}</h3>${ladder(rows)}
  <div class="facts"><p class="take">${esc(b.take)}</p>${extra}</div>
  <div class="acts">${b.play?`<button class="btn p" data-a="aim" data-x="${b.id}" data-k="aim">Spin this bug</button>`:""}<button class="btn" data-a="lib" data-k="lib">Back to the library</button></div>`;
}
const brd=()=>`<h2 id="gh" tabindex="-1" class="sr">Mastery board</h2>${board(true,playable())}`;
const VIEW={home,compare:()=>compare(),lib,bug:bugPage,brd};

/* ---------- the verdicts as a ladder, best rung first ---------- */
// rows: {d, c} in a bug's page; after a bet also m (marked) and ok (judged right), with mine and spare from the score.
function ladder(rows,r){
  let at=0;
  const item=x=>{
    const on=S.tip===x.d,mine=r&&x.d===S.star,needs=usable(x.c)&&(x.c.p?"needs a partner":x.c.if?"has a condition":"");
    return`<li><button class="rd${x.m?" bet":""}" data-a="tip" data-x="${x.d}" data-k="t${x.d}" data-i="${at++}" aria-expanded="${on}"><span class="nm"><b data-f="d:${x.d}">${esc(R[x.d].n)}</b>${needs?`<small>${needs}</small>`:""}${x.m?'<span class="sr">, you marked it</span>':""}</span><span class="st_">${mine?`<span class="mine" role="img" aria-label="Your first choice">${STAR.replace('fill="none"','fill="var(--ac)"')}</span>`:""}${r&&!x.ok?`<em class="miss">${x.m?"Wrong pick":"Missed"}</em>`:""}</span></button>
    ${on?`<div class="tip" data-f="tip:${x.d}" data-open="1"><p><b>${WORD[x.c.v]}.</b> ${esc(x.c.r)}${terms(x.c)}</p>${r?`<p class="you">${mine?`Your first choice, ${r.bonus?"+"+r.bonus:"0"}. `:""}${x.m?"You marked it":"You left it out"}, ${x.ok?"+1":"0"}.${mine&&r.spare?" A first choice outside Reserve was on the board, so −1.":""}</p>`:""}${srcs(x.c.src)}${repBtn(S.view==="bug"?S.page:S.bug,x.d,B[S.view==="bug"?S.page:S.bug].site)}</div>`:""}</li>`};
  const rung=v=>{const l=rows.filter(x=>x.c.v===v);return`<div class="rung"><div class="lab ${v}">${ico(v)}<span>${WORD[v]}</span></div><ul>${l.length?l.map(item).join(""):`<li class="empty">${r?"None of your eight":"None"}</li>`}</ul></div>`};
  const partner=rows.some(x=>usable(x.c)&&x.c.p);
  return`<div class="ladder">${rung("first")}${rung("works")}<p class="coverline">${partner?"Cover stops here. Check the partner named.":"Only the two rungs above count as cover"}</p>${rung("test")}${rung("trap")}${rung("none")}</div>`;
}

const lenRow=()=>`<div class="len" data-f="len"><span id="lenl">Round</span><div class="sites" role="group" aria-labelledby="lenl">${[3,10].map(n=>`<button data-a="len" data-x="${n}" data-k="len${n}" aria-pressed="${S.len===n}">${S.len===n?'<em data-f="lenmark"></em>':""}<span>${n} spins</span></button>`).join("")}</div></div>`;
function board(tap=true,list=wheelBugs()){
  const n=mastered(list),any=Object.keys(P.best).length;
  return`<section class="board"><div class="top"><h3>Mastery board: ${n} of ${list.length}</h3>${any?`<button class="link" data-a="wipe" data-k="wipe">${wipe?"Tap again to clear":"Clear my scores"}</button>`:""}</div>
  <p class="note">A bug fills in at ${PASS} out of 10.${tap?" Tap one to spin it.":""}</p>
  <ul>${list.map((b,i)=>{const t=P.best[b.id],c=t>=PASS?"won":t!=null?"try":"";return`<li class="${c}"><button data-a="aim" data-x="${b.id}" data-k="aim${b.id}" aria-label="${esc(b.full)}, ${esc(b.t)}: ${t!=null?`best ${t} out of 10`:"not played"}. Spin this bug" ${tap?"":"disabled"}><span class="pic">${mic(b.id)}</span><i>${esc(b.n)}</i><small>${esc(b.t)}${t!=null?`<br>Best ${t}`:""}</small></button></li>`}).join("")}</ul></section>`;
}
const deckRow=()=>D.decks.length>1?`<div class="decks" role="group" aria-label="Deck">${D.decks.map(d=>`<button data-a="deck" data-x="${d.id}" data-k="c${d.id}" aria-pressed="${deck().id===d.id}">${esc(d.n)}</button>`).join("")}</div>`:"";
const GAME={
  spin(){const b=S.phase==="landed"&&B[S.bug],l=wheelBugs();
    return`<div class="wheelbox"><h2 id="gh" tabindex="-1" class="sr">Antibiotic roulette, ${esc(deck().n)}</h2>${b?"":deckRow()}${wheel()}
    ${b?`<div class="landed"><span class="bug" data-f="b:${b.id}" style="display:inline-block">${esc(b.full)}</span><br><span data-f="t" style="display:inline-block"><span class="tag">${esc(b.t)}</span> <span class="tag">${siteName(b.site)}</span></span></div>`:`<p class="note">${l.length} bugs in this deck. ${mastered(l)} mastered.${l.some(x=>x.g==="Gram-positives")?" Violet wedges are Gram-positive.":""}</p>${S.hist.length?"":lenRow()}`}</div>${session()}${b?"":board()}`},
  bet(){return`${bugHead()}<p class="ask">Which of these cover it? Star the one you would give first.</p>
    <div class="chips">${S.opts.map((d,i)=>{const on=S.marks.includes(d),st=S.star===d;return`<div class="chip${on?" on":""}" data-f="d:${d}" data-i="${i}"><button class="m" data-a="mark" data-x="${d}" data-k="m${d}" aria-pressed="${on}">${esc(R[d].n)}</button>${on?`<button class="st" data-a="star" data-x="${d}" data-k="s${d}" aria-pressed="${st}" aria-label="First choice: ${esc(R[d].n)}">${STAR}</button>`:""}</div>`}).join("")}</div>
    <div class="acts"><button class="btn p" data-a="show" data-k="show" aria-disabled="${!S.star}">Show verdicts</button></div><p class="note" id="hint" style="margin-top:8px">${S.star?`${S.marks.length} marked. First choice: ${esc(R[S.star].n)}.`:"Tap a drug to mark it, then tap its star."}</p>${session()}`},
  verdict(){const r=result(),b=B[S.bug];
    return`${bugHead(`<div class="score" data-f="score"><div><b>${r.total}</b> <span>/ 10</span></div></div>`)}
    ${S.gain?`<div class="gain" data-f="gain"><span class="pic">${mic(S.bug)}</span><span>New on your mastery board: ${mastered()} of ${playable().length}</span></div>`:""}
    <p class="note how">Thick outline: you marked it. Tap a drug for the reason.</p>${ladder(r.row,r)}
    ${[["alt","If not available",b.alt],["india","India",b.india]].filter(m=>m[2]).map(([k,t,x])=>`<button class="more" data-a="tip" data-x="${k}" data-k="t${k}" data-f="m:${k}" aria-expanded="${S.tip===k}" ${k==="alt"?'style="margin-top:14px"':""}>${t}${CHEV}</button>${S.tip===k?`<div class="tip w" data-f="tip:${k}" data-open="1"><p>${esc(x)}</p></div>`:""}`).join("")}
    <div data-f="vfoot"><div class="acts"><button class="btn p" data-a="why" data-k="why">One question on why</button><button class="btn" data-a="cmp" data-k="cmp">Compare these drugs</button></div>${swipeTip("Swipe left for the next section")}${session()}</div>`},
  why(){const b=B[S.bug],w=b.why,a=S.ans;
    return`${bugHead()}<p class="ask" data-f="q">${esc(w.q)}</p><div class="opts">${w.o.map((o,i)=>`<button data-a="ans" data-x="${i}" data-k="o${i}" data-f="o${i}" data-i="${i}" ${a!=null?"disabled":""} class="${a!=null&&i===w.k?"ok":a===i?"no":""}">${esc(o)}${a!=null&&i===w.k?`<svg viewBox="0 0 22 22" fill="none" stroke="var(--first)" stroke-width="2.600" aria-label="Correct answer">${ICON.works}</svg>`:a===i?`<svg viewBox="0 0 22 22" fill="none" stroke="var(--none)" stroke-width="2.600" aria-label="Your answer">${ICON.none}</svg>`:""}</button>`).join("")}</div>
    ${a==null?"":`<div class="facts" data-f="facts"><div><h3>Mechanism</h3><p>${esc(b.mech)}</p></div><div><h3>Lab clue</h3><p>${esc(b.lab)}</p></div><p class="take">${esc(b.take)}</p>${srcs(w.src)}</div>`}
    <div class="acts"><button class="btn${a!=null?" p":""}" data-a="cmp" data-k="cmp">Compare these drugs</button><button class="btn" data-a="again" data-k="again">${nextWord()}</button>${a==null?'<button class="link" data-a="back" data-k="back">Back to verdicts</button>':""}</div>${session()}`},
  sum(){const n=S.hist.length,t=S.hist.reduce((a,h)=>a+h.t,0);
    return`<h2 id="gh" tabindex="-1" style="font-size:34px">${t} out of ${n*10}</h2><p class="sub" style="margin:6px 0 14px">${S.hist.some(h=>h.t<7)?"Bugs under 7 come back first in the next round.":"Every bug scored 7 or more."}</p>
    <ul class="sum">${S.hist.map((h,i)=>`<li data-f="h${i}" data-i="${i}"><span><i>${esc(B[h.b].n)}</i> ${esc(B[h.b].t)}</span><b>${h.t}</b></li>`).join("")}</ul>
    <div class="acts"><button class="btn p" data-a="fresh" data-k="fresh">New round</button><button class="btn" data-a="tocmp" data-k="tocmp">Compare antibiotics</button></div>${board(false)}`}
};
GAME.spinning=GAME.landed=GAME.spin;
const srcs=list=>{const ids=[...new Map(list.map(s=>[s[0]+s[1],s])).values()];return ids.length?`<p class="src">Sources: ${ids.map(([id,at])=>{const s=D.src[id],n=esc(s.t)+(at?", "+esc(at):"");return/^https:\/\//.test(s.u)?`<a href="${esc(s.u)}" target="_blank" rel="noopener">${n}</a>`:n}).join("; ")}.</p>`:""};

/* ---------- more ways to play: Drug spin and Fill the board ---------- */
// Both read the same cards as the roulette. A bug is judged at its own site; "Test first" counts as right either way in Drug spin.
const N8=8,PASS8=6;
const usableAt=(b,d)=>usable(look(b,d,B[b].site));
// A drug can be spun when enough bugs say yes and enough say no at their own site.
const spinPool=()=>D.drugs.map(d=>d.id).filter(d=>{const v=playable().map(b=>look(b.id,d,b.site).v);return v.filter(x=>x==="first"||x==="works").length>=3&&v.filter(x=>x==="trap"||x==="none").length>=3});
// Eight bugs for one drug: three or four it covers, up to one that needs a test, the rest it does not cover.
function pickBugs(d){
  const all=mix(playable().map(b=>b.id)),v=b=>look(b,d,B[b].site).v;
  const yes=all.filter(b=>v(b)==="first"||v(b)==="works"),no=all.filter(b=>v(b)==="trap"||v(b)==="none"),t=all.filter(b=>v(b)==="test");
  const out=[],add=(a,k)=>{while(k-->0&&a.length&&out.length<N8)out.push(a.shift())};
  add(yes,3+(rnd()<.5?1:0));add(t,rnd()<.5?1:0);add(no,3);add(no,8);add(yes,8);add(t,8);
  return mix(out);
}
const bugLine=b=>`<i>${esc(B[b].n)}</i> ${esc(B[b].t)}`;
// The reveal both modes share: best rung first, tap a row for the reason. rows: {k, label, c, ok, note}.
function reveal(rows){
  return`<ul class="rv">${[...rows].sort((a,b)=>RANK[a.c.v]-RANK[b.c.v]).map((x,i)=>{const on=S.tip===x.k,needs=usable(x.c)&&(x.c.p?"needs a partner":x.c.if?"has a condition":"");
  return`<li><button class="rd${x.m?" bet":""}" data-a="tip" data-x="${x.k}" data-k="r${x.k}" data-i="${i}" aria-expanded="${on}"><span class="nm"><b>${x.label}</b>${needs?`<small>${needs}</small>`:""}${x.note?`<small>${x.note}</small>`:""}</span><span class="st_"><span class="vw ${x.c.v}">${ico(x.c.v)}${WORD[x.c.v]}</span><em class="${x.ok?"hit":"miss"}">${x.close?"Close":x.ok?"Right":"Missed"}</em></span></button>
  ${on?`<div class="tip" data-open="1"><p><b>${WORD[x.c.v]}.</b> ${esc(x.c.r)}${terms(x.c)}</p>${srcs(x.c.src)}${repBtn(...x.rep)}</div>`:""}</li>`}).join("")}</ul>`;
}
/* Drug spin: a drug comes up, mark the bugs it covers. */
function dspinStart(){
  const pool=spinPool(),rest=pool.filter(d=>d!==S.dsp?.d);
  S.dsp={d:mix(rest.length?rest:pool)[0],phase:"ready",bugs:[],marks:[]};S.tip=null;
}
const dspinRows=()=>S.dsp.bugs.map(b=>{const c=look(b,S.dsp.d,B[b].site),m=S.dsp.marks.includes(b);return{k:b,label:bugLine(b),note:siteName(B[b].site),c,m,ok:c.v==="test"||usable(c)===m,rep:[b,S.dsp.d,B[b].site]}});
const dspinScore=()=>dspinRows().filter(r=>r.ok).length;
function dspinRoll(){
  const s=S.dsp;if(!s||s.phase!=="ready")return;
  const end=()=>{go(()=>{s.phase="bet";s.bugs=pickBugs(s.d);s.marks=[]},{focus:"#gh",say:`${R[s.d].n}. Mark the bugs it covers.`})};
  if(calm()||typeof requestAnimationFrame!=="function"){end();return}
  const names=mix(spinPool()),mine=gen;let i=0;
  s.phase="rolling";draw();
  const tick=()=>{if(mine!==gen||S.dsp!==s||s.phase!=="rolling")return;const e=$("#dname");
    if(i<14){if(e)e.textContent=R[names[i%names.length]].n;i++;later(tick,70+i*14)}
    else{if(e)e.textContent=R[s.d].n;later(()=>{if(mine===gen&&S.dsp===s&&s.phase==="rolling")end()},380)}};
  tick();
}
function dspinView(){
  const s=S.dsp,d=R[s.d];
  if(s.phase==="ready"||s.phase==="rolling")return`<section class="mode2"><h2 id="gh" tabindex="-1" class="sec">Drug spin</h2><p class="ask">A drug comes up. Say which bugs it covers.</p>
    <div class="dcard" aria-live="off"><b id="dname"${s.phase==="rolling"?"":' class="qm"'}>${s.phase==="rolling"?"":"?"}</b></div>
    <div class="acts"><button class="btn p" data-a="roll" data-k="roll" ${s.phase==="rolling"?'aria-disabled="true"':""}>${s.phase==="rolling"?"Spinning":"Spin"}</button></div></section>`;
  const head=`<div class="head"><div><h2 id="gh" tabindex="-1"><span class="bug" style="font-style:normal">${esc(d.n)}</span></h2><div class="tags"><span class="tag">${esc(d.c)}</span></div></div>${s.phase==="verdict"?`<div class="score"><div><b>${dspinScore()}</b> <span>/ ${N8}</span></div></div>`:""}</div>`;
  if(s.phase==="bet")return`<section class="mode2">${head}<p class="ask">Which of these does it cover? Each bug is judged at the site shown.</p>
    <div class="chips">${s.bugs.map((b,i)=>{const on=s.marks.includes(b);return`<div class="chip${on?" on":""}" data-i="${i}"><button class="m" data-a="dmark" data-x="${b}" data-k="m${b}" aria-pressed="${on}">${bugLine(b)}<small>${siteName(B[b].site)}</small></button></div>`}).join("")}</div>
    <div class="acts"><button class="btn p" data-a="dshow" data-k="dshow">Show verdicts</button></div><p class="note" style="margin-top:8px">${s.marks.length} marked.</p></section>`;
  const had=P.spin[s.d]||0;
  return`<section class="mode2">${head}${s.gain?`<div class="gain"><span>New on your list: ${spinDone()} of ${spinPool().length} drugs at ${PASS8} or more</span></div>`:""}<p class="note how">Thick outline: you marked it. Tap a bug for the reason.</p>${reveal(dspinRows().map(r=>({...r,label:r.label+(r.m?'<span class="sr">, you marked it</span>':"")})))}
    <div class="acts"><button class="btn p" data-a="dnext" data-k="dnext">Next drug</button><button class="btn" data-a="home" data-k="home2">All decks</button></div>${had?`<p class="note" style="margin-top:8px">Best on this drug: ${had} out of ${N8}.</p>`:""}</section>`;
}
const spinDone=()=>spinPool().filter(d=>P.spin[d]>=PASS8).length;
/* Fill the board: one bug, eight drugs, a verdict for each. */
const VERDICTS=["first","works","test","trap","none"];
function fillStart(){
  const ids=playable().map(b=>b.id),rest=ids.filter(b=>b!==S.fill?.bug),bug=mix(rest.length?rest:ids)[0];
  S.fill={bug,opts:pickEight(bug),ans:{},cur:null,done:false};S.tip=null;
}
// First choice and Works are neighbours: mixing them up still counts, and the reveal says so.
const near=v=>v==="first"||v==="works";
const fillRows=()=>{const f=S.fill,site=B[f.bug].site;return f.opts.map(d=>{const c=look(f.bug,d,site);const a=f.ans[d],close=a!==c.v&&near(a)&&near(c.v);return{k:d,label:esc(R[d].n),c,close,rep:[f.bug,d,site],ok:a===c.v||close,note:a===c.v?"":`You chose ${WORD[a]}`}})};
const fillScore=()=>fillRows().filter(r=>r.ok).length;
function fillView(){
  const f=S.fill,b=B[f.bug];
  const head=`<div class="head"><span class="pic">${mic(b.id)}</span><div><h2 id="gh" tabindex="-1"><span class="bug">${esc(b.full)}</span></h2><div class="tags"><span class="tag">${esc(b.t)}</span><span class="tag">${siteName(b.site)}</span></div></div>${f.done?`<div class="score"><div><b>${fillScore()}</b> <span>/ ${N8}</span></div></div>`:""}</div>`;
  if(f.done)return`<section class="mode2">${head}${f.gain?`<div class="gain"><span class="pic">${mic(b.id)}</span><span>New on your list: ${fillDone()} of ${playable().length} bugs at ${PASS8} or more</span></div>`:""}<p class="note how">One point for each verdict. First choice for Works, or the other way round, counts as close. Tap a drug for the reason.</p>${reveal(fillRows())}
    <div class="acts"><button class="btn p" data-a="fnext" data-k="fnext">Next bug</button><button class="btn" data-a="home" data-k="home2">All decks</button></div></section>`;
  const n=Object.keys(f.ans).length;
  return`<section class="mode2">${head}<p class="ask">Fill the board: give each drug its verdict for this bug at this site.</p>
    <ul class="ftiles">${f.opts.map((d,i)=>{const v=f.ans[d];return`<li><button class="ft${f.cur===d?" cur":""}${v?" set":""}" data-a="fcur" data-x="${d}" data-k="f${d}" data-i="${i}" aria-pressed="${f.cur===d}"><b>${esc(R[d].n)}</b>${v?`<span class="vw ${v}">${ico(v)}${WORD[v]}</span>`:`<small>Tap to choose</small>`}</button></li>`}).join("")}</ul>
    ${f.cur?`<div class="vpick" role="group" aria-label="Verdict for ${esc(R[f.cur].n)}"><h3>${esc(R[f.cur].n)}</h3><div>${VERDICTS.map(v=>`<button class="v ${v}" data-a="fset" data-x="${v}" data-k="p${v}" aria-pressed="${f.ans[f.cur]===v}">${ico(v)}${WORD[v]}</button>`).join("")}</div></div>`:""}
    <div class="acts"><button class="btn p" data-a="fcheck" data-k="fcheck" aria-disabled="${n<N8}">Check the board</button></div><p class="note" id="hint" style="margin-top:8px">${n} of ${N8} filled.${n<N8&&!f.cur?" Tap a drug to choose its verdict.":""}</p></section>`;
}
// keep the tile being filled in view above the picker
const toCur=()=>$(".ft.cur",app)?.scrollIntoView({block:"center",behavior:calm()?"auto":"smooth"});
const fillDone=()=>playable().filter(b=>P.fill[b.id]>=PASS8).length;
VIEW.dspin=dspinView;VIEW.fill=fillView;

/* ---------- wrong-verdict reports: a learner flags one verdict, the admin closes it once the card is settled ---------- */
const REPORTED=new Set();
const repBtn=(b,d,site)=>{const k=[b,d,site].join("|");
  return REPORTED.has(k)?'<p class="src rep" role="status">Reported. Thank you.</p>':`<button class="link rep" data-a="rep" data-x="${esc(k)}" data-k="rep${esc(d)}">Report a wrong verdict</button>`};
let REPS=null;
const loadReps=()=>call("/api/redefined/abx/reports","GET").then(r=>{REPS=r.reports||[];if(ROOT&&S.view==="home"&&!S.pick)draw()},()=>{});
const repsOpen=()=>REPS?REPS.filter(r=>r.status==="open").length:0;
function repsView(){
  const l=REPS||[];
  return`<h2 id="gh" tabindex="-1" class="sec">Wrong-verdict reports</h2><p class="note">${repsOpen()} open. Close a report once the card is settled.</p>
  <ul class="reps">${l.length?l.map((r,i)=>`<li class="${r.status==="open"?"":"shut"}"><span><b>${B[r.bug]?bugName(r.bug):esc(r.bug)}</b>, ${R[r.drug]?esc(R[r.drug].n):esc(r.drug)}, ${esc(siteName(r.site))}<small>The card said ${esc(WORD[r.shown]||r.shown)}. ${esc((r.at||"").slice(0,10))}, ${esc(r.email||"")}${r.note?". "+esc(r.note):""}</small></span><button class="btn" data-a="repst" data-x="${i}" data-k="rs${i}">${r.status==="open"?"Close":"Reopen"}</button></li>`).join(""):'<li class="empty">No reports yet.</li>'}</ul>`;
}
VIEW.reports=repsView;

/* ---------- compare ---------- */
const bugName=b=>`<i>${esc(B[b].n)}</i> ${esc(B[b].t)}`;
function gapLines(){
  const on=gridBugs().filter(b=>!masked(b)),by=k=>on.filter(b=>standing(b,S.sel,S.site)===k);
  const rows=b=>S.sel.map(d=>look(b,d,S.site)).filter(usable);
  const jump=b=>`<button data-a="jump" data-x="${b}" data-k="j${b}">${bugName(b)}</button>`;
  const head=(kind,icon,text)=>`<span class="hd ${kind}">${icon}${text}</span>`;
  const line=(hd,l)=>l.length?`<div class="gl">${hd}<p>${l.slice(0,3).map(jump).join(", ")}${l.length>3?` and ${l.length-3} more`:""}.</p></div>`:"";
  // what would complete each half of a pair: "imipenem or meropenem", or any second active agent
  const want=b=>{const p=[...new Set(rows(b).flatMap(c=>c.p||[]))];
    const n=p.map(x=>inline(drugName(x)));
    return p.includes(SECOND)?"a second active agent":n.length>1?`${n.slice(0,-1).join(", ")} or ${n[n.length-1]}`:n[0]};
  const g=by("gap"),part=by("partner");
  // covered, but only because two active agents are picked together
  const two=by("covered").filter(b=>rows(b).every(c=>c.p?.includes(SECOND)));
  const plus='<b aria-hidden="true">+</b>';
  // the card's "If not available" line carries any condition on the pair, so it is quoted when it names these drugs
  const asPair=b=>{const p=pairOn(b,S.sel),alt=B[b].alt||"",n=p.map(drugName);
    return n.every(x=>alt.toLowerCase().includes(x.toLowerCase()))?esc(alt):`Given together on this card: ${n.map((x,i)=>esc(i?inline(x):x)).join(" with ")}.`};
  // "No gaps" needs at least one bug that can be judged: a site with nothing graded must not read as covered
  const judged=on.some(b=>["covered","pair","partner","test"].includes(standing(b,S.sel,S.site)));
  const clear=judged?`<div class="gl">${head("works",ico("works"),"No gaps")}<p>Among the bugs with data here.</p></div>`:`<div class="gl">${head("nodata",ico("ungraded"),"Not enough data")}<p>No bug can be judged for these drugs at this site.</p></div>`;
  return`<div class="gaps" aria-live="polite">${g.length?line(head("none",ico("none"),"Not covered"),g):clear}
  ${part.length?`<div class="gl">${head("pair",plus,"Only with a partner drug")}${part.map(b=>`<p>${jump(b)} <span class="need">Needs ${esc(want(b))}</span></p>`).join("")}</div>`:""}
  ${line(head("test",ico("test"),"Test first only"),by("test"))}
  ${by("pair").map(b=>`<p class="need two">${bugName(b)}: ${asPair(b)} Neither drug alone is cover.</p>`).join("")}
  ${two.map(b=>`<p class="need two">${bugName(b)}: covered by two active agents together. One alone is not enough.</p>`).join("")}</div>`;
}
function rowOf(b,wide){
  const bug=B[b],hide=masked(b),op=S.open===b&&!hide,n=S.sel.length;
  const at=siteName(S.site==="main"?bug.site:S.site);
  const cells=S.sel.map(d=>{const c=look(b,d,S.site),k=`c:${b}:${d}`;
    if(hide)return`<td><div class="v play" data-f="${k}" data-v="play"><span aria-label="In play">?</span></div></td>`;
    const need=c.p&&!partnerOk(c,S.sel,b,S.site)?"needs a partner drug":c.if?"has a condition":"";
    return`<td><button class="v ${c.v}" data-a="cell" data-x="${b}|${d}" data-k="x${b}${d}" data-f="${k}" data-v="${c.v}" data-i="${rowNo}" aria-expanded="${op&&S.cell===d}" aria-label="${esc(R[d].n)}, ${esc(bug.full)} ${esc(bug.t)}, ${at}: ${WORD[c.v].toLowerCase()}${need?", "+need:""}">${ico(c.v)}${need?"<u>+</u>":""}</button></td>`}).join("");
  rowNo++;
  const lab=`<th scope="row"><button class="rl${wide?" pic2":""}" data-a="open" data-x="${b}" data-k="r${b}" aria-expanded="${op&&!S.cell}" ${hide?"disabled":""}>${wide?`<span class="pic">${mic(b)}</span>`:""}<span data-f="b:${b}" data-i="${rowNo}" style="display:block"><i>${esc(bug.n)}</i><br><small>${esc(bug.t)}${S.site==="main"?`<br>${siteName(bug.site)}`:""}</small></span></button></th>`;
  return`<tr class="${b===S.pin?"now":""}" id="row-${b}">${lab}${cells}</tr>${op?`<tr><td colspan="${n+1}">${panel(b,wide)}</td></tr>`:""}`;
}
let rowNo=0;
function panel(b,wide){
  const bug=B[b],here=S.sel.map(d=>[d,look(b,d,S.site)]),site=siteName(S.site==="main"?bug.site:S.site);
  const also=D.drugs.filter(d=>!S.sel.includes(d.id)).map(d=>[d,look(b,d.id,S.site)]).filter(([,c])=>c.v==="first"||c.v==="works").sort((p,q)=>RANK[p[1].v]-RANK[q[1].v]);
  const nm=p=>R[p]?R[p].n:cap(p);
  if(S.cell&&S.sel.includes(S.cell)){const d=S.cell,c=look(b,d,S.site);
    return`<div class="panel" data-f="panel:${b}" data-open="1"><div><h3>${esc(R[d].n)}, <i>${esc(bug.n)}</i> ${esc(bug.t)}, ${site}</h3><p style="margin-top:4px"><b>${WORD[c.v]}.</b> ${c.v==="ungraded"?"This site has no card yet.":esc(c.r)}${terms(c)}</p></div>${srcs(c.src)}${c.v==="ungraded"?"":repBtn(b,d,S.site==="main"?bug.site:S.site)}</div>`}
  return`<div class="panel" data-f="panel:${b}" data-open="1"><div><h3>${esc(bug.full)}, ${site}</h3><p>${esc(bug.mech)}</p></div>
  <ul>${here.map(([d,c])=>`<li><b>${esc(R[d].n)}: ${WORD[c.v].toLowerCase()}.</b> ${c.v==="ungraded"?"This site has no card yet.":esc(c.r)}${terms(c)}</li>`).join("")}</ul>
  ${bug.pairs.length?`<div><h3>Given together</h3><p>${bug.pairs.map(p=>esc(p.map((x,i)=>i?inline(nm(x)):nm(x)).join(" with "))).join("; ")}.</p></div>`:""}
  ${also.length?`<div><h3>Also covers it</h3><div class="add">${also.map(([d,c])=>`<button class="pill" data-a="plus" data-x="${d.id}" data-k="p${d.id}">${esc(d.n)} <small>${WORD[c.v].toLowerCase()}</small></button>`).join("")}</div><p class="msg" id="pmsg"></p></div>`:""}
  ${srcs(here.flatMap(([,c])=>c.src))}</div>`;
}
let paneW=0;
function compare(){
  rowNo=0;const n=S.sel.length,wide=paneW>=176+n*190&&paneW>=700;
  let rows=gridBugs();
  const blank=rows.filter(b=>!masked(b)&&standing(b,S.sel,S.site)==="blank");
  if(S.diff&&n>1)rows=rows.filter(b=>masked(b)||b===S.pin||new Set(S.sel.map(d=>look(b,d,S.site).v)).size>1||S.sel.some(d=>look(b,d,S.site).v==="ungraded"));
  if(!S.unfold)rows=rows.filter(b=>!blank.includes(b)||b===S.pin);
  const pin=S.pin&&rows.includes(S.pin)?S.pin:null,groups=[...new Set(D.bugs.map(b=>b.g))];
  const head=(t,k)=>`<tr class="gh"><th colspan="${n+1}" scope="colgroup"><span data-f="gh:${k}" data-i="${rowNo}" style="display:inline-block">${t}</span></th></tr>`;
  const fold=(g,k,open)=>`<button class="fg" data-a="fold" data-x="${g}" data-k="f${k}" aria-expanded="${open}">${esc(g)} <small>${k}</small>${CHEV}</button>`;
  const body=(pin?head("This round","pin")+rowOf(pin,wide):"")+groups.map(g=>{const l=rows.filter(b=>B[b].g===g&&b!==pin),open=!S.shut.includes(g);
    return l.length?`<tr class="gh"><th colspan="${n+1}" scope="colgroup"><span data-f="gh:${g}" data-i="${rowNo}" style="display:block">${fold(g,l.length,open)}</span></th></tr>`+(open?l.map(b=>rowOf(b,wide)).join(""):""):""}).join("");
  const hidden=S.unfold?[]:blank.filter(b=>b!==pin);
  return`<section id="cmp" class="${n===1?"solo ":""}${wide?"wide":""}"><div class="ctop"><h2 id="ch" tabindex="-1">Compare antibiotics</h2>${n<MAX?`<button class="btn" data-a="pick" data-k="pick">Add antibiotic</button>`:`<button class="btn" data-a="pick" data-k="pick">Change drugs</button>`}
  <div class="sites" role="group" aria-label="Site">${SITES.map(([k,t])=>`<button data-a="site" data-x="${k}" data-k="st${k}" aria-pressed="${S.site===k}">${S.site===k?'<em data-f="sitemark" data-z="1"></em>':""}<span>${t}</span></button>`).join("")}</div>
  ${n>1?`<button class="tog" data-a="diff" data-k="diff" aria-pressed="${S.diff}"><span></span>Differences only</button>`:""}</div>
  ${D.decks.length>1?`<div class="decks left" role="group" aria-label="Which bugs">${[["all","All bugs"],...D.decks.map(d=>[d.id,d.n])].map(([k,t])=>`<button data-a="cdeck" data-x="${k}" data-k="cd${k}" aria-pressed="${S.cdeck===k}">${esc(t)}</button>`).join("")}</div>`:""}
  ${gapLines()}<p class="note" style="margin-bottom:4px">Tap a symbol or a bug to open it. Tap a drug to swap it.</p>
  <table><caption class="sr">Cover of the chosen antibiotics, bug by bug</caption><colgroup><col class="c0">${S.sel.map(()=>"<col>").join("")}</colgroup><thead><tr><th class="corner" scope="col">Bug</th>${S.sel.map((d,i)=>`<th scope="col"><button class="dh" data-a="swap" data-x="${d}" data-k="h${d}" aria-label="${esc(R[d].n)}, swap or remove"><span data-f="d:${d}" data-i="${i}" style="display:block">${wide||n===1?esc(R[d].n):R[d].s.map(esc).join("<br>")}${R[d].a?`<br><small style="display:block">${R[d].a}</small>`:""}</span></button></th>`).join("")}</tr></thead>
  <tbody>${body||`<tr><td colspan="${n+1}"><p class="fold">These drugs do not differ on any bug here.</p></td></tr>`}</tbody></table>
  <div data-f="gfoot">${keyRow('<span><b>+</b>Needs a partner or has a condition</span>')}
  ${hidden.length?`<p class="fold">${hidden.length} ${hidden.length>1?"bugs are":"bug is"} without data for ${n>1?"these drugs":"this drug"} at this site. <button class="link" data-a="unfold" data-k="unfold">Show ${hidden.length>1?"them":"it"}</button></p>`:""}
  <div class="acts">${["verdict","why"].includes(S.phase)?`<button class="btn p" data-a="again" data-k="again">${nextWord()}</button><button class="btn" data-a="game" data-k="game">Back to this bug</button>`:`<button class="btn p" data-a="game" data-k="game">${S.phase==="bet"?"Back to your bet":"Spin the wheel"}</button>`}</div>${swipeTip(isDone()?"Swipe left for the next spin":"")}</div></div></section>`;
}

/* ---------- picker ---------- */
// Drug classes as the cards name them, gathered into the shelves of the picker.
const SHELVES=[["Penicillins",["natural penicillin","aminopenicillin","antistaphylococcal penicillin"]],["β-lactam with an inhibitor",["β-lactam + inhibitor","β-lactam + enhancer"]],
  ["Cephalosporins",["cephalosporin","siderophore cephalosporin"]],["Carbapenems and aztreonam",["carbapenem","monobactam"]],["Aminoglycosides and polymyxins",["aminoglycoside","polymyxin"]],
  ["Gram-positive agents",["glycopeptide","lipopeptide","oxazolidinone","lincosamide"]],["Tetracyclines and tigecycline",["tetracycline","glycylcycline"]]];
const shelf=d=>(SHELVES.find(s=>s[1].includes(d.c))||["Other classes"])[0];
const found=d=>!S.q||`${d.n} ${d.c} ${d.a}`.toLowerCase().includes(S.q.trim().toLowerCase());
function picker(){
  if(!S.pick)return"";const sw=S.pick!=="add"?S.pick:null,groups=[...SHELVES.map(s=>s[0]),"Other classes"].map(g=>[g,D.drugs.filter(d=>shelf(d)===g)]).filter(x=>x[1].length);
  return`<div class="veil" data-a="close"><div class="sheet" role="dialog" aria-modal="true" aria-labelledby="ph"><h2 id="ph" tabindex="-1">${sw?`Swap ${esc(R[sw].n)}`:"Pick one to four"}</h2><p class="msg" id="msg" aria-live="polite"></p>
  ${sw?(S.sel.length>1?`<button class="btn" data-a="drop" data-x="${sw}" data-k="drop">Remove ${esc(R[sw].n)}</button>`:""):`<h3>Ready-made sets</h3><div class="g">${SETS.map(([t],i)=>`<button class="pill" data-a="set" data-x="${i}" data-k="set${i}">${t}</button>`).join("")}</div>`}
  <input class="find" id="find" data-k="find" type="search" autocomplete="off" placeholder="Find an antibiotic or class" aria-label="Find an antibiotic or class" value="${esc(S.q)}">
  ${groups.map(([g,l])=>`<section ${l.some(found)?"":"hidden"}><h3>${g}</h3><div class="g">${l.map(d=>`<button class="pill" data-a="tick" data-x="${d.id}" data-k="k${d.id}" aria-pressed="${S.sel.includes(d.id)}" ${found(d)?"":"hidden"}>${esc(d.n)}${d.a?` <small>${d.a}</small>`:""}</button>`).join("")}</div></section>`).join("")}
  <p class="note" id="none" ${D.drugs.some(found)?"hidden":""}>No antibiotic by that name.</p>
  <div class="foot"><button class="btn p" data-a="close" data-k="done">Done</button><span class="note">${S.sel.length} of ${MAX} picked</span></div></div></div>`;
}
// Hide what does not match without redrawing, so the box keeps its cursor.
function sift(e){
  if(e.target.id!=="find")return;S.q=e.target.value;
  for(const p of $$(".sheet .pill[data-a=tick]",over))p.hidden=!found(R[p.dataset.x]);
  for(const s of $$(".sheet section",over))s.hidden=!s.querySelector(".pill:not([hidden])");
  $("#none",over).hidden=D.drugs.some(found);
}
// The portal's one-letter shortcuts must not fire while someone types here.
const ownKeys=e=>{if(e.target.id==="find"&&!["Escape","Tab"].includes(e.key))e.stopPropagation()};
let back=null;
function openPick(v){const was=S.pick;setTimeout(()=>{if(!was&&S.pick)NAV?.(spot())});back=ROOT.activeElement?.dataset?.k;S.pick=v;S.q="";over.innerHTML=picker();app.inert=true;$("#ph")?.focus();
  if(!calm()&&over.animate)$(".sheet",over).animate([{transform:"translateY(40px)",opacity:0},{transform:"none",opacity:1}],{duration:260,easing:EASE})}
function shut(){const was=S.pick;setTimeout(()=>{if(was&&!S.pick&&ROOT)NAV?.(spot())});S.pick=null;over.innerHTML="";app.inert=false;flashNeed();($$("[data-k]",app).find(e=>e.dataset.k===back)||$('[data-a="pick"]',app))?.focus({preventScroll:true})}
const msg=t=>{const m=$("#msg")||$("#pmsg");if(m)m.textContent=t;say(t)};
const rePick=()=>{const k=ROOT.activeElement?.dataset?.k,y=$(".sheet",over)?.scrollTop;over.innerHTML=picker();const s=$(".sheet",over);if(s&&y)s.scrollTop=y;$$("[data-k]",over).find(e=>e.dataset.k===k)?.focus({preventScroll:true})};

/* ---------- draw ---------- */
const LEFT='<svg viewBox="0 0 22 22" fill="none" stroke="currentColor" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 5l-6 6 6 6"/></svg>';
function steps(){
  const p=S.phase,done=["verdict","why"].includes(p),cur=S.view==="compare"?4:{spin:0,spinning:0,landed:0,bet:1,verdict:2,why:3,sum:0}[p];
  const it=[["Spin","again",p==="bet"],["Bet","game",p!=="bet"],["Verdicts","verd",!done],["Why","why",!done],["Compare","tocmp",false]];
  return`<ol class="steps" aria-label="Steps">${it.map(([t,a,off],i)=>`<li><button data-a="${a}" data-k="step${i}" ${off&&i!==cur?"disabled":""} ${i===cur?'aria-current="step"':""}>${t}</button>${i===cur?'<em data-f="stepmark"></em>':""}</li>`).join("")}</ol>`;
}
function draw(){
  $("#strip").innerHTML=`<p>${D.bugs.every(b=>b.signed)?"Pilot.":`Pilot. ${(n=>`${n} card${n>1?"s":""}`)(D.bugs.filter(b=>!b.signed).length)} awaiting sign-off.`}</p><button class="rm" data-a="calm" data-k="calm" aria-pressed="${calm()}"><span></span>Less motion</button>`;
  topH=document.querySelector(".topbar")?.offsetHeight||0;
  app.parentNode.style.setProperty("--abx-top",topH+"px");app.style.setProperty("--head",(topH+45)+"px");
  paneW=app.clientWidth||Math.min(innerWidth,1240)-32;
  const round=["game","compare"].includes(S.view);
  const back=S.view==="home"?"":`<button class="back" data-a="${S.view==="bug"?"lib":"home"}" data-k="back">${LEFT}${S.view==="bug"?"Bug library":["dspin","fill"].includes(S.view)?"Home":"All decks"}</button>`;
  app.innerHTML=back+(round?steps():"")+`<div class="stage"><div class="pane flow${S.view==="compare"?" wideflow":""}">${screen()}</div></div>`;
  // the chosen deck chip sits mid-row, without moving the page
  for(const row of $$(".decks",app)){const on=$("[aria-pressed=true]",row);if(on)row.scrollLeft=on.offsetLeft-(row.clientWidth-on.offsetWidth)/2}
  flashNeed();NAV?.(spot());
}
// Flash the partner warnings when they appear or change: not on every redraw, and not while the picker covers them.
function flashNeed(){
  if(S.pick)return;
  const need=$$(".need",app),sig=need.map(e=>e.textContent).join("|");
  if(sig!==needSeen){needSeen=sig;if(!calm())need.forEach(e=>e.classList.add("flash"))}
}

/* ---------- actions ---------- */
const A={
  calm(){S.calm=!calm();draw();$('[data-k="calm"]')?.focus()},
  spin,show,again,cmp:toCompare,
  day(){const k=dayKey();
    if(S.day===k&&inHand()){go(()=>{S.view="game"},{top:true,focus:"#gh"});return}
    if(P.days[k])return;
    stop();S.day=k;S.bug=dayBug(k);S.view="game";S.phase="landed";S.ans=null;S.tip=null;deal()},
  home(){stop();go(()=>{if(["spinning","landed"].includes(S.phase))freshSpin();S.view="home"},{top:true,focus:"#gh"})},
  // A deck tile: the bug already in hand from that deck carries on, anything else starts at the wheel.
  odeck(x){go(()=>{const same=!S.day&&(S.phase==="sum"?S.deck===x:inHand()&&deckOf(S.bug)?.id===x);if(S.deck!==x)S.rot=0;S.deck=x;S.view="game";if(!same)freshSpin()},{top:true,focus:"#gh"})},
  deck(x){if(S.phase!=="spin")return;go(()=>{S.deck=x;S.rot=0},{say:deck().n})},
  lib(){go(()=>{S.view="lib";S.tip=null},{top:true,focus:"#gh"})},
  page(x){go(()=>{S.view="bug";S.page=x;S.tip=null},{top:true,focus:"#gh"})},
  brd(){go(()=>{S.view="brd"},{top:true,focus:"#gh"})},
  len(x){go(()=>{S.len=+x},{say:x+" spins"})},
  aim(x){if(S.view==="game"&&S.phase!=="spin")return;const d=deckOf(x);if(!d)return;
    go(()=>{if(d.id!==deck().id)S.rot=0;S.deck=d.id;S.view="game";freshSpin();S.due=[x,...(S.due||[]).filter(b=>b!==x)]});
    $("#gh")?.scrollIntoView({block:"start",behavior:calm()?"auto":"smooth"});spin()},
  wipe(){if(!wipe){go(()=>{wipe=true},{say:"Tap again to clear your scores"});later(()=>{wipe=false;const b=$('[data-a="wipe"]');if(b)b.textContent="Clear my scores"},4000);return}
    go(()=>{wipe=false;P={days:{},best:{},spin:{},fill:{},due:[]};S.due=[];try{localStorage.setItem(KEY,JSON.stringify(P))}catch{}clearTimeout(pushT);call(PROG,"PATCH",{reset:true}).then(()=>{sent=snap()},()=>{})},{say:"Scores cleared",focus:"#gh"})},
  modeD(){stop();go(()=>{S.view="dspin";dspinStart()},{top:true,focus:"#gh"})},
  modeF(){stop();go(()=>{S.view="fill";fillStart()},{top:true,focus:"#gh"})},
  roll:dspinRoll,
  dmark(x){go(()=>{const m=S.dsp.marks;S.dsp.marks=m.includes(x)?m.filter(b=>b!==x):[...m,x]})},
  dshow(){const s=S.dsp,t=dspinScore(),had=P.spin[s.d]||0;
    go(()=>{s.phase="verdict";s.gain=t>=PASS8&&had<PASS8?1:0;P.spin[s.d]=Math.max(had,t);S.tip=null;keep()},{top:true,focus:"#gh",say:`${t} out of ${N8}`})},
  dnext(){go(()=>{dspinStart()},{top:true,focus:"#gh"})},
  fcur(x){go(()=>{S.fill.cur=S.fill.cur===x?null:x});toCur()},
  fset(x){const f=S.fill,name=R[f.cur].n;go(()=>{f.ans[f.cur]=x;f.cur=f.opts.find(d=>!f.ans[d])||null},{say:`${name}: ${WORD[x]}`});toCur()},
  fcheck(){const f=S.fill;
    if(Object.keys(f.ans).length<N8){say("Give every drug a verdict first");const h=$("#hint");if(h)h.textContent="Give every drug a verdict first.";return}
    const t=fillScore(),had=P.fill[f.bug]||0;
    go(()=>{f.done=true;f.cur=null;f.gain=t>=PASS8&&had<PASS8?1:0;P.fill[f.bug]=Math.max(had,t);S.tip=null;keep()},{top:true,focus:"#gh",say:`${t} out of ${N8}`})},
  fnext(){go(()=>{fillStart()},{top:true,focus:"#gh"})},
  rep(x){const[b,d,s]=x.split("|");if(REPORTED.has(x))return;
    call("/api/redefined/abx/report","POST",{bug:b,drug:d,site:s}).then(()=>{REPORTED.add(x);go(()=>{},{say:"Reported. Thank you."})},()=>{say("The report did not send. Try again.")})},
  reports(){go(()=>{S.view="reports"},{top:true,focus:"#gh"});loadReps().then(()=>{if(ROOT&&S.view==="reports")draw()})},
  repst(i){const r=REPS[+i];if(!r)return;const status=r.status==="open"?"closed":"open";
    call("/api/redefined/abx/reports/status","POST",{key:r.key,status}).then(()=>{r.status=status;go(()=>{},{say:status==="closed"?"Report closed":"Report reopened"})},()=>say("That did not save. Try again."))},
  tocmp(){if(["spinning","landed"].includes(S.phase)){stop();S.phase="spin";S.bug=null;S.day=""}
    go(doCompare,{top:true,focus:"#ch"})},
  game(){go(()=>{S.view="game"},{top:true,focus:"#gh"})},
  mark(x){go(()=>{if(S.marks.includes(x)){S.marks=S.marks.filter(d=>d!==x);if(S.star===x)S.star=null}else S.marks=[...S.marks,x]})},
  star(x){go(()=>{S.star=S.star===x?null:x})},
  why(){go(()=>{S.view="game";S.phase="why"},{top:true,focus:"#gh"})},
  verd(){go(()=>{S.view="game";S.phase="verdict"},{top:true,focus:"#gh"})},
  back(){A.verd()},
  ans(x){if(S.ans!=null)return;const w=B[S.bug].why;go(()=>{S.ans=+x},{say:+x===w.k?"Correct":`The answer is ${w.o[w.k]}`})},
  end(){stop();go(()=>{S.day="";S.view="game";S.phase="sum"},{top:true,focus:"#gh"})},
  fresh(){const miss=S.hist.filter(h=>h.t<7);go(()=>{S.hist=[];S.phase="spin";S.bug=null;S.pin=null;S.due=miss.map(h=>h.b)},{top:true,focus:"#gh"})},
  site(x){go(()=>{S.site=x;S.unfold=false},{say:SITES.find(s=>s[0]===x)[1]})},
  diff(){go(()=>{S.diff=!S.diff})},
  open(x){go(()=>{const same=S.open===x&&!S.cell;S.open=same?null:x;S.cell=null})},
  cell(x){const[b,d]=x.split("|");go(()=>{const same=S.open===b&&S.cell===d;S.open=same?null:b;S.cell=same?null:d})},
  tip(x){go(()=>{S.tip=S.tip===x?null:x})},
  cdeck(x){go(()=>{S.cdeck=x;S.unfold=false;S.open=null;S.cell=null})},
  fold(x){go(()=>{S.shut=S.shut.includes(x)?S.shut.filter(g=>g!==x):[...S.shut,x]})},
  jump(x){go(()=>{S.diff=false;S.open=x;S.cell=null;S.shut=S.shut.filter(g=>g!==B[x].g)});const e=$("#row-"+x);e?.scrollIntoView({block:"center",behavior:calm()?"auto":"smooth"})},
  unfold(){go(()=>{S.unfold=true})},
  plus(x){if(S.sel.length>=MAX){msg("Four at most. Tap a drug name above to swap one out.");return}go(()=>{S.sel=[...S.sel,x]},{say:R[x].n+" added"})},
  pick(){openPick("add")},swap(x){openPick(x)},
  drop(x){shut();go(()=>{S.sel=S.sel.filter(d=>d!==x)},{say:R[x].n+" removed",focus:'[data-a="pick"]'})},
  set(x){shut();go(()=>{S.sel=[...SETS[x][1]]},{say:SETS[x][0]})},
  tick(x){const sw=S.pick!=="add"?S.pick:null;
    if(sw){if(x===sw){shut();return}if(S.sel.includes(x)){msg(`${R[x].n} is already in the grid.`);return}
      back="h"+x;shut();go(()=>{S.sel=S.sel.map(d=>d===sw?x:d)},{say:`${R[sw].n} swapped for ${R[x].n}`,focus:`[data-k="h${x}"]`});return}
    if(S.sel.includes(x)){if(S.sel.length===1){msg("Keep at least one.");return}go(()=>{S.sel=S.sel.filter(d=>d!==x)})}
    else{if(S.sel.length>=MAX){msg("Four at most. Take one out first.");return}go(()=>{S.sel=[...S.sel,x]})}
    rePick()},
  close(){shut()}
};
/* ---------- the portal mounts this under its own header and takes it down on leaving ---------- */
const onClick=e=>{if(Date.now()<noTap&&e.detail){noTap=0;return}const t=e.target.closest?.("[data-a]");
  if(S.phase==="spinning"&&(!t||["spin","aim","len","wipe","deck"].includes(t.dataset.a))){spinNow?.();return}
  if(!t||t.disabled)return;
  if(t.classList.contains("veil")&&e.target!==t)return;
  A[t.dataset.a]?.(t.dataset.x)};
// Keys belong to the portal while one of its own panels is open or a text box has focus.
const portalBusy=()=>!!document.querySelector("#palette.on,#modal.on,#reader.on,#drawer.on,#acctMenu.on")||document.documentElement.classList.contains("calc-open")||/INPUT|TEXTAREA|SELECT/.test(document.activeElement?.tagName||"");
const onKey=e=>{if(portalBusy())return;
  if(!S.pick&&!sw&&["ArrowRight","ArrowLeft"].includes(e.key)&&!e.altKey&&!e.metaKey&&!e.ctrlKey&&!e.shiftKey){const h=hop(e.key==="ArrowRight"?1:-1);if(h){e.preventDefault();turn(h)}return}
  if(!S.pick)return;
  if(e.key==="Escape"){shut();return}
  if(e.key==="Tab"){const f=$$("button:not([hidden]),input",over),a=f[0],z=f[f.length-1],on=ROOT.activeElement;if(!on||on===(e.shiftKey?a:z)||on.id==="ph"){(e.shiftKey?z:a).focus();e.preventDefault()}}};
let rw=0;const onResize=()=>{if(innerWidth!==rw&&S.phase!=="spinning"){rw=innerWidth;draw()}};
const WINDOW=[["pointermove",swMove],["pointerup",swEnd],["pointercancel",swEnd],["keydown",onKey],["resize",onResize]];
const SHELL=css=>`<link rel="stylesheet" href="${css}"><div class="abx"><div class="strip" id="strip"></div><div id="app"></div><div class="sr" id="live" aria-live="polite"></div><div id="over"></div><p class="caveat">For learning, not prescribing. Confirm with local protocol.</p></div>`;
function unmount(){
  if(!ROOT)return;
  flush();gen++;stop();sw=null;wipe=false;noTap=0;
  if(["spinning","landed"].includes(S.phase)){S.phase="spin";S.bug=null;S.day=""}
  S.pick=null;S.tip=null;
  WINDOW.forEach(([t,f])=>removeEventListener(t,f));
  ROOT=app=live=over=NAV=null;
}
// Put a screen back (Back, Forward, reload). One whose round is gone falls back to the deck rack.
function place_(at){
  const[v,x]=String(at||"home").replace("+pick","").split(":");
  if(["spinning","landed"].includes(S.phase))freshSpin();
  S.tip=null;
  if(v==="bug"&&B[x]){S.view="bug";S.page=x}
  else S.view=["game","compare","lib","brd"].includes(v)||(v==="dspin"&&S.dsp)||(v==="fill"&&S.fill)||(v==="reports"&&ADMIN)?v:"home";
}
function show_(at){if(!ROOT)return;if(S.pick)shut();stop();go(()=>place_(at),{top:true})}
function mount(host,data,css,opts){
  unmount();ADMIN=!!(opts&&opts.admin);
  NAV=opts?.nav||null;D=data;B={};R={};D.bugs.forEach(b=>B[b.id]=b);D.drugs.forEach(x=>R[x.id]=x);recall();
  // Anything left from before must still exist in the cards just loaded.
  if((S.bug&&!B[S.bug])||![...S.sel,...S.opts,...S.marks].every(x=>R[x])||!S.hist.every(h=>B[h.b])){S={...S,view:"game",phase:"spin",bug:null,opts:[],marks:[],star:null,ans:null,hist:[],pin:null,open:null,cell:null,day:"",due:[],sel:["meropenem","piperacillin-tazobactam","ceftazidime-avibactam"].filter(x=>R[x])}}
  if(!S.sel.length)S.sel=["ampicillin-sulbactam","piperacillin-tazobactam","ceftriaxone"].filter(d=>R[d]);
  if(!D.decks.some(d=>d.id===S.deck)){S.deck=D.decks[0].id;S.rot=0}
  const used=new Set(Object.values(D.cells).flatMap(c=>Object.values(c).flat().flatMap(r=>[r.s,...r.in])));
  SITES=[["main","Main site"],...Object.keys(SITE).filter(k=>used.has(k)).map(k=>[k,SITE[k]])];
  if(!SITES.some(s=>s[0]===S.site))S.site="main";
  if(S.cdeck!=="all"&&!D.decks.some(d=>d.id===S.cdeck))S.cdeck="all";
  S.view="home";S.page=null;S.dsp=null;S.fill=null;place_(opts?.at);
  ROOT=host.shadowRoot||host.attachShadow({mode:"open"});
  ROOT.innerHTML=SHELL(css);
  app=$("#app");live=$("#live");over=$("#over");rw=innerWidth;
  ROOT.addEventListener("click",onClick);ROOT.addEventListener("pointerdown",swStart);ROOT.addEventListener("input",sift);ROOT.addEventListener("keydown",ownKeys);
  WINDOW.forEach(([t,f])=>addEventListener(t,f));
  const mine=gen,sheet=$("link");let done=false;
  pull(mine);if(ADMIN)loadReps();
  const ready=()=>{if(done||mine!==gen)return;done=true;draw()};
  sheet.onload=sheet.onerror=ready;setTimeout(ready,1500);
}
return{mount,unmount,show:show_};
})();
