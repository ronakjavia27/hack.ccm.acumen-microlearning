import os; HERE=os.path.dirname(os.path.abspath(__file__)); DATA=os.path.dirname(HERE)+'/'
import sys,json,re;sys.path.insert(0,HERE)
from data import *
B=json.load(open(HERE+'/blind-pilot.json'))
# the blind check of 24 Dec 2026 also graded the site rows of the pilot cards: {bug: {drug: {site: answer}}}
S4={}
for _f in('blind-batch3.json','blind-batch4.json'):
    for _b,_d in json.load(open(HERE+'/'+_f)).items():
        for _k,_s in _d.items(): S4.setdefault(_b,{}).setdefault(_k,{}).update(_s)
# rows of that check the owner ruled on the same day
RUL4={("sau-mrsa","SXT","blood"),("sau-mrsa","CLI","blood"),("sau-mssa","CLI","blood"),("eco-esbl","PTZ","urine")}
def sp4(bug,drug,site,v,code):
    y=S4.get(bug,{}).get(drug,{}).get(site)
    if not y: return {"result":"not in second pass","verdict":None,"reason":None,"ruling":None}
    ruled=(bug,code,site) in RUL4
    return {"result":"agree" if y['v']==v else "differs","verdict":y['v'],"reason":y['r'],"ruling":"24-dec-blind" if ruled else None,"ruled_on":"2026-12-24" if ruled else None}
RUL={}
def r(n,bug,*ks):
    for k in ks: RUL[(bug,k)]=n
r(1,'sma-wt','PTZ','CRO','LVX','SXT')
r(2,'pae-wt','AMK');r(2,'pae-dtr','AMK');r(2,'aba-oxa23','AMK')
r(3,'kpn-ndm','CZA');r(3,'aba-oxa23','MEM');r(3,'stm-wt','CZA')
r(4,'kpn-oxa48','ETP');r(5,'pae-wt','LVX');r(6,'pae-dtr','PMB');r(7,'efm-vana','LVX')
R23={('eco-esbl','PMB'):"open-2",('ecl-ampc','PMB'):"open-2",('pae-wt','PMB'):"open-2",('kpn-oxa48','PMB'):"open-6",('kpn-ndm','PMB'):"open-6",('kpn-kpc','PMB'):"open-6",('pae-dtr','PMB'):"open-6",
('pae-wt','AZA'):"blank",('aba-oxa23','LVX'):"blank",('sau-mrsa','AMK'):"blank",('sau-mrsa','LVX'):"blank",('sau-mrsa','SXT'):"blank"}
RUL.update(R23)
PART={('aba-oxa23','AS'):["polymyxin-b","minocycline","cefiderocol"],('aba-oxa23','PMB'):["ampicillin-sulbactam","minocycline","cefiderocol"],('aba-oxa23','FDC'):["ampicillin-sulbactam","minocycline","polymyxin-b"],('aba-oxa23','SUD'):["imipenem","meropenem"],
('stm-wt','AZA'):["second active agent"],('stm-wt','LVX'):["second active agent"],('stm-wt','SXT'):["second active agent"]}
ONLY={('ecl-ampc','FEP'):"MIC 8 µg/mL or less and no ESBL gene",('eco-esbl','PTZ','urine'):"not critically ill and no bacteraemia"}
PAIR={'kpn-ndm':[["ceftazidime-avibactam","aztreonam"]],'stm-wt':[["ceftazidime-avibactam","aztreonam"]],'aba-oxa23':[["sulbactam-durlobactam","meropenem"],["sulbactam-durlobactam","imipenem"],["ampicillin-sulbactam","polymyxin-b"]]}
cells=[];cards=[];dis=set()
def src(s): return [{"id":x.split(':')[0],"at":x.split(':')[1] if ':' in x else None,"checked":"2026-12-24" if x.startswith(("mrsa11","brown21")) else "2026-12-23" if x.startswith(("idsa26","icmr25","clsi34")) else CHK} for x in s]
for c in CARDS:
    for k,(v,why,s) in c['c'].items():
        b=B[c['id']][SH[k]]; ag=V[v]==b['v']
        if v!='U' and not ag:
            dis.add((c['id'],k)); assert (c['id'],k) in RUL,(c['id'],k)
        site='any' if v=='N' else c['site']
        cells.append(dict(bug=c['id'],drug=SH[k],site=site,sites_checked=["blood","lung","urine"] if v=='N' else ([c['site']] if v!='U' else []),
          verdict=V[v],reason=why or None,src=src(s),needs_partner=PART.get((c['id'],k)),only_if=ONLY.get((c['id'],k)),
          second_pass={"result":"ruled" if (c['id'],k) in R23 else "not graded in first pass" if v=='U' else "agree" if ag else "differs","verdict":b['v'],"reason":b['r'],"ruling":RUL.get((c['id'],k)),"ruled_on":("2026-12-23" if (c['id'],k) in R23 else "2026-12-22") if (c['id'],k) in RUL else None}))
    for k,st,v,why,s in c['o']:
        cells.append(dict(bug=c['id'],drug=SH[k],site=st,sites_checked=[st],verdict=V[v],reason=why,src=src(s),needs_partner=None,only_if=ONLY.get((c['id'],k,st)),second_pass=sp4(c['id'],SH[k],st,V[v],k)))
    pk=lambda t: None if not c[t] else {"text":c[t][0],"src":src(c[t][1])}
    cards.append(dict(id=c['id'],organism=c['organism'],short=c['short'],group=c['group'],resistance=c['resistance'],lead_site=c['site'],sites=c['sites'],mechanism=c['mech'],lab_clue=pk('lab'),india=pk('india'),if_unavailable=pk('ifun'),pairs=PAIR.get(c['id'],[]),
      why={"stem":c['q'][0],"options":c['q'][1],"key":c['q'][2],"src":src(c['q'][3])},take_home=c['home'],links={"notes":[],"pearls":[],"guidelines":[]},signoff={"by":None,"on":None,"review_by":None}))
assert set(RUL)-dis-set(R23)=={("pae-wt","AMK"),("pae-dtr","AMK"),("aba-oxa23","AMK")} and not dis-set(RUL)
O=DATA
J=lambda n,o: json.dump(o,open(O+n,'w'),ensure_ascii=False,indent=1)
# What the portal shows in the grid and on the wheel: the row label and tag, and the column name in two lines.
LABEL={"eco-esbl":("E. coli","ESBL"),"kpn-oxa48":("K. pneumoniae","OXA-48-like"),"kpn-ndm":("K. pneumoniae","NDM"),
"kpn-kpc":("K. pneumoniae","KPC"),"ecl-ampc":("E. cloacae","AmpC"),"sma-wt":("S. marcescens","Wild type"),
"pae-wt":("P. aeruginosa","Susceptible"),"pae-dtr":("P. aeruginosa","DTR"),"aba-oxa23":("A. baumannii","OXA-23"),
"stm-wt":("S. maltophilia","L1 and L2"),"sau-mrsa":("S. aureus","MRSA"),"efm-vana":("E. faecium","vanA VRE")}
COLUMN={"ampicillin-sulbactam":"Amp-|sulb","piperacillin-tazobactam":"Pip-|taz","ceftriaxone":"Ceftri-|axone",
"cefepime":"Cef-|epime","ertapenem":"Erta-|penem","meropenem":"Mero-|penem","ceftazidime-avibactam":"Ceftaz-|avi",
"aztreonam-avibactam":"Aztreo-|avi","ceftolozane-tazobactam":"Ceftol-|tazo","cefiderocol":"Cefide-|rocol",
"sulbactam-durlobactam":"Sulb-|durlo","meropenem-vaborbactam":"Mero-|vabor","amikacin":"Ami-|kacin",
"polymyxin-b":"Poly-|myxin B","tigecycline":"Tige-|cycline","levofloxacin":"Levo-|floxacin",
"co-trimoxazole":"Co-tri-|moxazole","vancomycin":"Vanco-|mycin","linezolid":"Line-|zolid","daptomycin":"Dapto-|mycin"}
for c in cards: c['label'],c['tag']=LABEL[c['id']]
J('bugs.json',cards);J('cells.json',cells);J('drugs.json',[dict(id=a,name=b,**{"class":c_},target=t,aware=w,column=COLUMN[a].split("|")) for a,b,c_,t,w in D]);J('sources.json',{k:{"title":a,"url":b or None} for k,(a,b) in SRC.items()})
NM={d[0]:d[1] for d in D};SY=dict(F="● First choice",W="○ Works",T="◐ Test first",P="▲ Trap",N="✕ No cover")
SS={"lt22":"Le Terrier 2022","mrsa11":"IDSA MRSA 2011","m-tgc":"Merck","brown21":"UK MRSA 2021","m-ag":"Merck","m-acin":"Merck","m-fq":"Merck","m-staph":"Merck","m-sxt":"Merck","idsa26":"IDSA 2026","ed26":"Editorial 2026","idsa22":"IDSA 2022","isccm26":"ISCCM 2026","isccm24":"ISCCM 2024","merino":"MERINO","ct-cza26":"CID 2026","boyd22":"Boyd 2022","pitout19":"Pitout 2019","inhib20":"Inhibitor review 2020","yahav20":"Yahav 2020","doi16":"Doi 2016","arma19":"India 2015 series","amar25":"Puducherry 2025","sfeir19":"Sfeir 2019","poirel17":"Poirel 2017","dean03":"Dean 2003","kohler96":"Köhler 1996","pa23":"Antibiotics 2023","mojica22":"Mojica 2022","steno21":"Steno review 2021","clsi-tab":"CLSI table","benac19":"Belgian committee 2019","m-pen":"Merck","m-ceph":"Merck","m-carb":"Merck","m-poly":"Merck","m-dap":"Merck","m-ent":"Merck","xacduro":"US label","tygacil":"US label","pbp2a19":"AAC 2019","vre23":"CMR 2023","ent12":"Virulence 2012","icmr-press":"ICMR 2025 via press","icmr25":"ICMR 2025","clsi34":"CLSI M100 Ed34"}
def ss(s):
    o=[]
    for x in s:
        a,_,q=x.partition(':');q=q if q[:1] in 'QRT' and q else ''
        z=(SS[a]+' '+q).strip()
        if z not in o:o.append(z)
    t=', '.join(o); return re.sub(r'(IDSA 2026 Q[\d.]+), IDSA 2026 (Q[\d.]+)',r'\1 and \2',t)
PT={'kpn-ndm': '- **Working pair:** ceftazidime-avibactam with aztreonam. Avibactam protects aztreonam, which NDM cannot break. (IDSA 2026 Q3.5)', 'aba-oxa23': '- **Working pairs:** sulbactam-durlobactam with meropenem or imipenem, and high-dose ampicillin-sulbactam with polymyxin B. (IDSA 2026 Q5.1 and Q5.2, ISCCM 2026)', 'stm-wt': '- **Working pair:** ceftazidime-avibactam with aztreonam. Avibactam blocks L2, and L1 cannot break aztreonam. (IDSA 2026 Q6.2, Mojica 2022)'}
def md(c,n):
    L=[f"## {n}. {c['short']}, {c['scene']}","",c['mech'],"","| Drug | Verdict | Reason | Source |","| --- | --- | --- | --- |"]
    rows={}
    for v in 'FWTPN':
        for k,(vv,why,s) in c['c'].items():
            if vv==v: rows.setdefault((v,why if k not in('VAN','LZD','DAP') or c['group']=='gram-positive' else 'Gram-negatives are intrinsically resistant.',ss(s),None),[]).append(k)
    for (v,why,s,ru),ks in rows.items():
        nm=', '.join([NM[SH[ks[0]]]]+[NM[SH[k]].lower().replace('polymyxin b','polymyxin B') for k in ks[1:]])
        L.append(f"| {nm} | {SY[v]}{f' (ruling {ru})' if ru else ''} | {why} | {s} |")
    L.append("")
    if c['id'] in PT: L.append(PT[c['id']])
    for k,st,v,why,s in c['o']: L.append(f"- **In {'the '+st if st=='abdomen' else st}:** {NM[SH[k]].lower() if k!='' else ''} {SY[v]}. {why} ({ss(s)})")
    un=[NM[SH[k]] for k,x in c['c'].items() if x[0]=='U']
    if un: L.append(f"- **Not graded, left out of play:** {', '.join([un[0]]+[u.lower().replace('polymyxin b','polymyxin B') for u in un[1:]])}.")
    L.append(f"- **Lab clue:** {c['lab'][0]} ({ss(c['lab'][1])})")
    if c['ifun']: L.append(f"- **If not available:** {c['ifun'][0]} ({ss(c['ifun'][1])})")
    if c['india']: L.append(f"- **India:** {c['india'][0]} ({ss(c['india'][1])})")
    q=c['q'];key=q[1][q[2]]
    L.append(f"- **Why question:** {q[0]} *{' / '.join(q[1])}.* Key: {key}.")
    L.append(f"- **Take home:** {c['home']}")
    L+=["",f"- [ ] I sign off this card","",]
    return '\n'.join(L)
M=[md(c,i+1) for i,c in enumerate(CARDS)]
open(HERE+'/cards.md','w').write('# The 12 bug cards\n\n'+'\n'.join(M))
print(len(cells),len(dis))

seen=[]
for c in CARDS:
    for x in [y for v in c['c'].values() for y in v[2]]+[y for o in c['o'] for y in o[4]]+[y for t in('lab','india','ifun') if c[t] for y in c[t][1]]+c['q'][3]:
        a=x.split(':')[0]
        if a not in seen: seen.append(a)
print('unused',set(SRC)-set(seen))
print('\n'.join(f"- **{SS[a]}:** "+(f"[{SRC[a][0]}]({SRC[a][1]})" if SRC[a][1] else SRC[a][0]) for a in SRC if a in seen))
