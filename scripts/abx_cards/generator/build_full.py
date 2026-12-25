import os; HERE=os.path.dirname(os.path.abspath(__file__)); DATA=os.path.dirname(HERE)+'/'
import json,re,collections,sys
sys.path.insert(0,HERE)
import pilotext as PX
from newbugs2 import N
from base import *
CHK="2026-12-22"
SRC["m-lzd"]=("Merck Manual, linezolid",B+"linezolid-and-tedizolid"); SRC["aware"]=("WHO AWaRe list","https://aware.essentialmeds.org/list"); SRC["who-res"]=("WHO definitions for reserve antibiotics, 2025","https://pmc.ncbi.nlm.nih.gov/articles/PMC12706710/")
V=dict(F="first",W="works",T="test",P="trap",N="none",U="ungraded")
by={b['id']:b for b in N}
by['aba-ndm']['c']["CST"]=("W","Active. Polymyxin B is the one named among the last options.",["m-acin","ed26"])
by['pae-mbl']['c']["PMB"]=("T","A last resort. ISCCM favours a non-polymyxin regimen.",["isccm26","ed26"])
by['pae-mbl']['c']["CST"]=("T","A last resort. Polymyxin B is preferred outside the urine.",["idsa22:DTR section","isccm26"])
SRC["cro26"]=("Ceftriaxone for MSSA bloodstream infection, meta-analysis, Ann Med 2026","https://doi.org/10.1080/07853890.2026.2667672")
by['sau-mssa']['c']["CRO"]=("U","",["cro26"],["your ruling"])
RULING4=dict(bug="sau-mssa",drug="ceftriaxone",suggested="trap",reason="In pooled studies, 30-day deaths were higher than on cefazolin or an antistaphylococcal penicillin.",src=["cro26"])
by['bps-wt']['c']["SXT"]=("P","The drug for the eradication phase. It does not treat the acute phase alone.",["cdc-mel","m-mel"])
by['kpn-esbl']['c']["PMB"]=UW("your ruling")
for i in('bps-wt','lep-wt'): by[i]['resistance']=['wild-type']
# --- site overrides, sourced; blood cards only
LUNGAG=("P","Enters lung secretions poorly. Never the only drug for pneumonia.",["m-ag"])
TGCL=("P","In VAP it cured fewer patients with more deaths.",["tygacil"]); TGCU=("P","Urine levels are too low.",["idsa26:Q3.7"])
PMBU=("P","Little reaches the urine.",["idsa26:Q3.1"]); DAPL=("P","Lung surfactant inactivates it.",["m-dap"])
def ov(x,site,t): return (x,site)+t
CRE=["eco-ndm","kpn-ndm-oxa48","kpn-cre-pmbr","kpn-ncp"]; ESB=["kpn-esbl"]
for i in CRE+ESB+["eco-wt"]:
    L=by[i]['o']
    if i!="kpn-cre-pmbr" and i!="eco-wt": L+=[ov("PMB","urine",PMBU)]
    if i!="eco-wt": L+=[ov("TGC","lung",TGCL),ov("TGC","urine",TGCU)]
    L+=[ov("AMK","lung",LUNGAG),ov("GEN","lung",LUNGAG)]
def esbl_urine(kleb):
    Q=["idsa26:Q1.2"]; c=("F","First choice in complicated UTI when no oral drug will do.",Q)
    o=[ov(k,"urine",c) for k in("ETP","IPM","MEM","FPE")]+[ov(k,"urine",("T","The preferred oral route in complicated UTI, on a susceptible report.",Q)) for k in("CIP","LVX","SXT")]
    o+=[ov("AMK","urine",("W","A listed alternative in complicated UTI.",Q)),ov("GEN","urine",("W","A listed alternative in complicated UTI.",Q))]
    o+=[ov("FOS","urine",("P","Klebsiella carries fosA, which can inactivate it.",["idsa26:Q1.1","idsa26:Q1.2"]) if kleb else ("W","A listed alternative in complicated UTI, for E. coli only.",Q))]
    return o
by['kpn-esbl']['o']+=esbl_urine(True)+[ov(k,"bladder",("F","A single dose is a preferred choice for cystitis.",["idsa26:Q1.1"])) for k in("AMK","GEN")]+[ov("NIT","bladder",("T","A preferred choice for cystitis, on a susceptible report.",["idsa26:Q1.1"]))]
for i in("sau-mssa","cns-mr","efa-wt"): by[i]['o']+=[ov("DAP","lung",DAPL)]
SITEP={"eco-esbl":esbl_urine(False)+[ov("PMB","urine",PMBU),ov("TGC","lung",TGCL),ov("TGC","urine",TGCU),ov("AMK","lung",LUNGAG),ov("GEN","lung",LUNGAG)],"efm-vana":[ov("DAP","lung",DAPL)]}
for i in("kpn-oxa48","kpn-ndm","kpn-kpc"): SITEP[i]=[ov("PMB","urine",PMBU),ov("TGC","lung",TGCL),ov("TGC","urine",TGCU),ov("AMK","lung",LUNGAG),ov("GEN","lung",LUNGAG)]
SITEP["ecl-ampc"]=[ov("TGC","lung",TGCL),ov("AMK","lung",LUNGAG),ov("GEN","lung",LUNGAG)]; SITEP["sma-wt"]=[ov("AMK","lung",LUNGAG),ov("GEN","lung",LUNGAG)]
SITEP["eco-esbl"].append(ov("NIT","bladder",("F","A preferred choice for cystitis.",["idsa26:Q1.1","m-nit"])))
SITEP["eco-esbl"]+=[ov(k,"bladder",("F","A single dose is a preferred choice for cystitis.",["idsa26:Q1.1"])) for k in("AMK","GEN")]
SITEP["eco-esbl"].append(ov("SXT","bladder",("T","A preferred choice for cystitis, on a susceptible report.",["idsa26:Q1.1"])))
# --- IDSA 2026 full text, 23 Dec 2026
SRC["idsa26"]=("IDSA 2026 guidance on resistant Gram-negative infections, Clin Infect Dis 2026","https://doi.org/10.1093/cid/ciag481")
NB=lambda i:by[i]['c']; XX=PX.X
XX["pae-wt"].update(CAZ=("F","Active, and preferred over a carbapenem when both test susceptible.",["idsa26:Q4.1"]),ATM=("F","Active, and preferred over a carbapenem when both test susceptible.",["idsa26:Q4.1"]),
 IPM=("W","Active, but kept back. Resistance emerged in 27% within 30 days, the most of the four drugs compared.",["idsa26:Q4.1"]),IMR=("W","Active, but kept for resistant Pseudomonas.",["idsa26:Q4.1"]),GEN=("P","Enters lung secretions poorly. Never the only drug for pneumonia.",["m-ag"]))
XX["pae-dtr"].update({k:("N","Resistant by the definition of DTR.",["idsa26:section 4"]) for k in("CAZ","IPM","ATM","CIP")},
 IMR=("W","A preferred agent outside the urine, but ceftolozane-tazobactam is the pick in pneumonia.",["idsa26:Q4.3"],["your ruling"]),CST=("T","A last resort. Polymyxin B is preferred outside the urine.",["idsa26:Q4.6","isccm26"],["your ruling"]),
 FPE=("N","Cefepime is lost in DTR, and enmetazobactam blocks ESBL rather than pumps or porin loss.",["idsa26:section 4","fpe25"]))
XX["pae-dtr"]["CST"]=XX["pae-dtr"]["CST"]
COLL=("P","IDSA names polymyxin B, not colistin. It reaches the lung poorly and lost to sulbactam-durlobactam in the trial.",["idsa26:Q5.5"])
XX["aba-oxa23"].update(CST=COLL,MIN=("W","An alternative within a combination, and the tetracycline to choose. Under half of isolates are susceptible.",["idsa26:Q5.4"]),IPM=("N","Broken down by OXA-23. It is given only as the partner of sulbactam-durlobactam.",["idsa26:Q5.1","amar25"]))
XX["stm-wt"].update(CAZ=("P","A susceptible report misleads. L1 and L2 break it, and its breakpoint has been withdrawn.",["idsa26:Q6.6"]),MIN=("W","About 90% are susceptible. Give it as part of a combination.",["idsa26:Q6.4"]))
for b in("eco-esbl","ecl-ampc"): pass
XX["ecl-ampc"].update(CFZ=("N","Broken down even at resting AmpC levels.",["idsa26:Q2.1"]),CAZ=("P","Resistance emerges in roughly 20% of infections on a third-generation cephalosporin.",["idsa26:Q2.4"]),IPM=("W","A strong inducer that stays stable to AmpC. Keep it for cefepime failure or a co-produced ESBL.",["idsa26:Q2.2"]),FPE=("W","Active, but kept for ESBL or for bugs that make both enzymes.",["idsa26:Q2.3"]),
 GEN=("T","Neither induces AmpC nor is broken down by it. Use on a susceptible report.",["idsa26:Q2.7"]),CIP=("T","Neither induces AmpC nor is broken down by it. Use on a susceptible report.",["idsa26:Q2.7"]))
XX["sma-wt"].update(AMP=("N","Broken down even at resting AmpC levels.",["idsa26:Q2.2"]),CFZ=("N","Broken down even at resting AmpC levels.",["idsa26:Q2.2"]),ATM=("T","A low-risk AmpC species, so a susceptible report can be trusted.",["idsa26:Q2.2"]),IPM=("W","Active, but broader than needed.",["idsa26:Q2.2"]))
for b in("kpn-oxa48","kpn-ndm","kpn-kpc"): XX[b]["CIP"]=XX[b]["CIP"][:2]+(["idsa26:Q3.2"],)
NB("pmp-wt")["ATM"]=("T","Significant AmpC occurs in under 5%, so a susceptible report can be trusted.",["idsa26:Q2.2"])
NB("pmp-wt")["FEP"]=("W","Stable to low-level AmpC.",["idsa26:Q2.2"]); NB("pmp-wt")["IPM"]=("P","Binds the penicillin-binding proteins of this group weakly. Choose meropenem.",["idsa26:section 3","m-carb"])
NB("pmp-wt")["IMR"]=("P","Imipenem is the weak half here.",["idsa26:section 3","m-carb"])
c=NB("pae-mbl"); c.update(CT=("N","Tazobactam does not block metallo-β-lactamases.",["idsa26:Q4.4"]),CZA=("N","Avibactam does not block metallo-β-lactamases.",["idsa26:Q4.4"]),IMR=("N","Relebactam does not block metallo-β-lactamases.",["idsa26:Q4.4"]),FDC=("F","The preferred drug. Resistance is reported, so test it.",["idsa26:Q4.4"]),
 AZA=("T","A listed option when cefiderocol cannot be used, on a susceptible report only. Evidence is limited.",["horca25","awmf26","lt22"]),ATM=("P","The enzyme spares it, but pumps and AmpC usually do not.",["idsa26:Q4.4","m-atm"]),PMB=("T","A last resort. ISCCM favours a non-polymyxin regimen.",["isccm26","idsa26:Q4.6"],["your ruling"]),CST=("T","A last resort. Polymyxin B is preferred outside the urine.",["idsa26:Q4.6","isccm26"],["your ruling"]))
b=by["pae-mbl"]; b['lab']=("Resistant to ceftazidime-avibactam, ceftolozane-tazobactam and imipenem-relebactam together.",["idsa26:Q4.4"]); b['ifun']=("Ceftazidime-avibactam plus aztreonam, only when resistance rules out cefiderocol.",["idsa26:Q4.4"]); b['pairs']=[["ceftazidime-avibactam","aztreonam"]]; b['q']=(b['q'][0],b['q'][1],b['q'][2],["idsa26:Q4.4"])
b['home']="If all three newer inhibitor combinations fail together, think of a metallo-β-lactamase."
for k in("PTZ","CAZ","FEP","MEM","IPM"): c[k]=("N","Broken down by the metallo-β-lactamase.",["idsa26:Q4.4","pa23"])
for i in("aba-wt",):
    for k in("PTZ","CAZ"): NB(i)[k]=UW("source")
    NB(i)["CST"]=("P","Active, but toxic, slow to reach the lung and needless when a β-lactam works.",["m-acin","idsa26:Q5.5"]); NB(i)["PMB"]=("P","Active, but toxic, slow to reach the lung and needless when a β-lactam works.",["m-acin","idsa26:Q5.5"])
c=NB("aba-ndm"); c.update(SUD=("N","Durlobactam does not block NDM.",["idsa26:Q5.1"]),AS=("N","NDM breaks sulbactam, so it adds nothing.",["idsa26:Q5.1"]),FDC=("W","One of four options left, in a combination. Only about 60% stay susceptible.",["idsa26:Q5.1","idsa26:Q5.3"]),MIN=("W","One of four options left. Use it in a combination.",["idsa26:Q5.1"]),PMB=("W","One of four options left. It reaches the lung poorly, so never alone.",["idsa26:Q5.1","idsa26:Q5.5"]),CST=("P","IDSA names polymyxin B, not colistin, and it reaches the lung poorly.",["idsa26:Q5.5"]),
 TGC=("P","Named among the last options, but in VAP it cured fewer patients with more deaths.",["idsa26:Q5.1","tygacil"],["your ruling"]),MEM=("N","Broken down by NDM.",["idsa26:Q5.1"]),IPM=("N","Broken down by NDM.",["idsa26:Q5.1"]))
by["aba-ndm"]['ifun']=("Two of cefiderocol, minocycline and polymyxin B, chosen by the report.",["idsa26:Q5.1"]); by["aba-ndm"]['lab']=("Carbapenem-resistant with a sulbactam-durlobactam MIC of 16/4 µg/mL or more. Ask for the NDM gene.",["idsa26:Q5.1"])
by["aba-ndm"]['q']=by["aba-ndm"]['q'][:3]+(["idsa26:Q5.1","xacduro"],)
for i in("kpn-ndm-oxa48","kpn-cre-pmbr","eco-ndm"):
    for k in("CIP","LVX","SXT"): NB(i)[k]=NB(i)[k][:2]+(["idsa26:Q3.2"],)
NB("eco-ndm")["AZA"]=("F","NDM cannot break aztreonam. PBP3 insertions, found in about 30% in one US region, can raise the MIC. Confirm susceptibility.",["idsa26:Q3.5"])
NB("kpn-esbl")["FEP"]=("P","Avoid it even when the MIC reads susceptible.",["idsa26:Q1.5"])
by["kpn-esbl"]['o']=[x for x in by["kpn-esbl"]['o'] if not(x[0]=="FOS" and x[1]=="urine")]+[ov("FOS","urine",("T","fosA can inactivate it, yet 25 of 27 were cured in one trial. Use on a susceptible report.",["idsa26:Q1.2"]))]
by["kpn-esbl"]['o']=[x if not(x[0]=="PTZ" and x[1]=="urine") else ov("PTZ","urine",("W",x[3],["idsa26:Q1.4"])) for x in by["kpn-esbl"]['o']]
# tigecycline in the lung for CRE: IDSA lists it, the US label warns
TGCR=("P","In VAP it cured fewer patients with more deaths. IDSA lists high-dose use when no β-lactam works.",["tygacil","idsa26:Q3.7"],["your ruling"])
for L in [by[i]['o'] for i in CRE]+[SITEP[i] for i in("kpn-oxa48","kpn-ndm","kpn-kpc")]:
    for n,x in enumerate(L):
        if x[0]=="TGC" and x[1]=="lung": L[n]=ov("TGC","lung",TGCR)
# urine rows for CRE and DTR
U2=["idsa26:Q3.2"]
def cre_urine(coli): return [ov(k,"urine",("W","A listed alternative in complicated UTI, once a day.",U2)) for k in("AMK","GEN")]+[ov(k,"urine",("T","A preferred choice in complicated UTI, but few isolates are susceptible.",U2)) for k in("CIP","LVX","SXT")]+[ov("FOS","urine",("T","About half of isolates are susceptible. Best kept for E. coli.",U2)),ov("CST","bladder",("W","An alternative in cystitis, because it turns active in the urine. Kidney injury in about 30%.",["idsa26:Q3.1"]))]
for i in CRE: by[i]['o']+=[x for x in cre_urine(i[:3]=="eco") if not(i=="kpn-cre-pmbr" and x[0]=="CST")]
for i in("kpn-oxa48","kpn-ndm","kpn-kpc"): SITEP[i]+=cre_urine(False)
U4=["idsa26:Q4.2"]
SITEP["pae-dtr"]=[ov(k,"urine",("F","A preferred choice in complicated UTI.",U4)) for k in("FDC","CZA","CT","IMR")]+[ov("AMK","urine",("W","An alternative in complicated UTI, once a day.",U4)),ov("PMB","urine",("P","Little reaches the urine.",U4)),ov("CST","bladder",("W","An option in cystitis, because it turns active in the urine.",U4))]
for i in CRE: 
    for k in("PMB","CST"):
        t=NB(i)[k]
        if t[0]=="T": NB(i)[k]=t[:3]+(["your ruling"],)
for i in("kpn-oxa48","kpn-ndm","kpn-kpc"): XX[i]["CST"]=XX[i]["CST"][:2]+(["isccm26","idsa26:Q4.6"],["your ruling"])
for i in CRE:
    if NB(i)["CST"][0]=="T": NB(i)["CST"]=NB(i)["CST"][:2]+(["isccm26","idsa26:Q4.6"],["your ruling"])
NB("aba-ndm")["CSL"]=NB("aba-ndm")["CSL"][:2]+(["xacduro","idsa26:Q5.1"],); XX["kpn-oxa48"]["IMR"]=XX["kpn-oxa48"]["IMR"][:2]+(["idsa26:Q3.6"],)
XX["stm-wt"]["FPE"]=("N","L1 breaks cefepime, and enmetazobactam does not block L1.",["idsa26:Q6.2","m-carb"])
I25=["icmr25:highlights"]
for i in("eco-wt","kpn-esbl","aba-wt","sau-mssa"): by[i]['india']=(by[i]['india'][0],I25)
by["efa-wt"]['india']=("4.4% of E. faecalis were vancomycin-resistant in 2025, against 33% of E. faecium.",I25)
by["pae-mbl"]['india']=("Among 419 isolates tested for enzymes in 2025, 22 carried NDM and 10 carried VIM.",I25)
by["cns-mr"]['india']=("About 79% were methicillin-resistant in 2025, and linezolid resistance reached 5.4%.",I25)
by["spn-r"]['india']=("Only 7 of 29 isolates from CSF were susceptible to penicillin in 2025.",I25)
XX["aba-oxa23"]["MIN"]=("W","An alternative within a combination, and the tetracycline to choose. In India 57.4% of isolates were susceptible in 2025.",["idsa26:Q5.4","icmr25:Table 3.4"])
from clsi_table import R as CR
import clsipatch; clsipatch.apply(XX,by,SITEP,SRC,CODES,NEW,ID,UW,CR)

# ---- Rulings of 23 Dec 2026 ("All as suggested") on the later cards
_PM="Active, but toxic and needless when a β-lactam works."
_PM6="No lab report can call it susceptible, and ISCCM strongly favours a non-polymyxin regimen."
_BL={"eco-wt","eco-esbl","kpn-esbl","ecl-ampc","pae-wt"}; _CRP={"kpn-oxa48","kpn-ndm","kpn-kpc","eco-ndm","kpn-ndm-oxa48","kpn-ncp","kpn-cre-pmbr","pae-dtr","pae-mbl"}
def _rule(bug,k,t):
    d=ID[k]; t=tuple(t[:3])+((([x for x in t[3] if x!="your ruling"],)) if len(t)>3 else ())
    if d in("colistin","polymyxin-b") and bug in _BL and t[0]=="U": return ("P",_PM,["m-poly"])
    if d in("colistin","polymyxin-b") and bug in _CRP and t[0]=="T": return ("P",_PM6,["isccm26","icmr25:Table 2.3"]) if not bug.startswith("pae") else ("P","No lab report can call it susceptible. At most a last resort beside a β-lactam.",["idsa26:Q4.6","icmr25:Table 3.1"])
    if d=="fosfomycin-iv" and bug in("eco-wt","eco-esbl","eco-ndm") and t[0]=="U": return ("P","Kept for complicated UTI. In bacteraemic UTI it cured 59% against 71% on meropenem.",["idsa26:Q1.2"])
    if d=="ceftriaxone" and bug=="sau-mssa" and t[0]=="U": return ("P",RULING4["reason"],["cro26"])
    return t
for _bug,_d in [(b,XX[b]) for b in XX]+[(b['id'],b['c']) for b in by.values()]:
    for _k in list(_d): _d[_k]=_rule(_bug,_k,_d[_k])
for _L in [b['o'] for b in by.values()]+list(SITEP.values()):
    for _n,_x in enumerate(_L):
        _t=_x[2:]
        if len(_t)>3: _L[_n]=_x[:2]+_t[:3]+([y for y in _t[3] if y!="your ruling"],)
by['aba-wt']['india']=("Only 12.8% of A. baumannii were susceptible to meropenem in 2025, so this card is the minority.",["icmr25:Table 3.4"])
# --- rulings of 23 Dec 2026 on the two partner wordings
for _k,_r in (("FDC"," Choose the partner by the report."),("PMB"," Choose the partner by the report."),("MIN"," Choose the partner by the report.")):
    _t=NB("aba-ndm")[_k]; NB("aba-ndm")[_k]=(_t[0],_t[1]+_r)+_t[2:]
# --- batch 1 (common bugs): gaps, lung and bladder rows, India lines and two question fixes. Sources checked 23 Dec 2026; several only as abstracts or search extracts.
SRC.update({
 "aspect-np":("Ceftolozane-tazobactam ASPECT-NP trial protocol, NCT02070757","https://cdn.clinicaltrials.gov/large-docs/57/NCT02070757/Prot_SAP_000.pdf"),
 "markowitz92":("Co-trimoxazole against vancomycin for S. aureus, randomised trial, Ann Intern Med 1992","https://doi.org/10.7326/0003-4819-117-5-390"),
 "hale18":("Oral antibiotics for bloodstream infections, narrative review, J Hosp Med 2018","https://doi.org/10.12788/jhm.2949"),
 "aac20":("Tedizolid and linezolid against 332 anaerobes, Antimicrob Agents Chemother 2020","https://doi.org/10.1128/AAC.01088-20"),
 "ats16":("IDSA and ATS guideline on hospital and ventilator pneumonia, 2016","https://doi.org/10.1093/cid/ciw353"),
 "idsa-cyst":("IDSA and ESCMID guideline on acute cystitis, 2011","https://academic.oup.com/cid/article/52/5/e103/388285"),
 "heil16":("Review of CLSI breakpoint changes, J Clin Microbiol 2016","https://pmc.ncbi.nlm.nih.gov/articles/PMC4809933"),
})
NB("sau-mssa")["CT"]=("P","Its activity against staphylococci is too weak to rely on.",["aspect-np"])
NB("sau-mssa")["SXT"]=("P","In a randomised trial it cured fewer than vancomycin, and every failure was MSSA.",["markowitz92"])
NB("efa-wt")["LVX"]=("P","Its activity against enterococci is modest, a poor choice in the blood.",["hale18"])
NB("spn-s")["TGC"]=("P","Licensed for this pneumonia, but its label warns of higher mortality and keeps it for when nothing else suits.",["tygacil"])
NB("bfr-wt")["LZD"]=("P","Active in the lab, but clinical experience is limited to case reports.",["aac20"])
_EMP=("W","Listed to cover MSSA before the report. Switch to cefazolin or an antistaphylococcal penicillin once it is proven.",["ats16"])
by["sau-mssa"]['o']+=[ov("CFZ","lung",("F","A preferred drug for proven MSSA pneumonia.",["ats16"])),
 ov("CLX","lung",("F","An antistaphylococcal penicillin, the group preferred for proven MSSA pneumonia.",["ats16"]))]+[ov(k,"lung",_EMP) for k in("PTZ","FEP","IPM","MEM")]+[ov("LVX","lung",("T","Listed to cover MSSA, but only 32.2% of MSSA were ciprofloxacin-susceptible in India in 2025. Needs a susceptible report.",["ats16","icmr25:Table 6.1"]))]
by["eco-wt"]['o']+=[ov("SXT","bladder",("T","A preferred choice for cystitis, on a susceptible report.",["idsa-cyst"])),
 ov("LVX","bladder",("T","Very effective in cystitis on a susceptible report, but best kept for other uses.",["idsa-cyst"]))]
by["efa-wt"]['o']+=[ov("AMP","bladder",("F","The usual single drug for enterococcal cystitis.",["m-ent"]))]
by["eco-wt"]['lab']=("Ceftriaxone MIC of 1 µg/mL or less.",["heil16"])
by["eco-wt"]['india']=("In tertiary hospitals, 18.4% of E. coli from sites other than urine and faeces tested susceptible to cefotaxime in 2025, so this card is the minority.",["icmr25:Table 2.1"])
by["sau-mssa"]['india']=("56.8% of S. aureus in tertiary hospitals was MRSA in 2025. The rest is this card.",["icmr25:Table 6.1"])
by["efa-wt"]['india']=("4.4% of E. faecalis from specimens other than urine were vancomycin-resistant in 2025, against 33% of E. faecium.",["icmr25:Table 6.12"])
by["spn-s"]['india']=("All 66 invasive isolates from outside the meninges were susceptible to penicillin in 2025.",["icmr25:Table 8.3"])
by["efa-wt"]['q']=("Which of these β-lactams covers ampicillin-susceptible E. faecalis?",["Cefazolin","Ceftriaxone","Ertapenem","Imipenem"],3,["m-carb","clsi34:Appendix B4"])
# --- rulings of 23 Dec 2026 on the batch 1 blind check
for _b,_k in(("sau-mssa","PEN"),("spn-s","SXT")): NB(_b)[_k]=("T",)+NB(_b)[_k][1:]
for _k in("IPM","MEM"): NB("bfr-wt")[_k]=("W","Reliable cover, kept back to spare carbapenems.")+NB("bfr-wt")[_k][2:]
# --- batch 2 (resistant Gram-negatives): five gaps and two India lines, against the ICMR tables, 23 Dec 2026
NB("aba-wt")["PTZ"]=NB("aba-wt")["CAZ"]=("T","Use on a susceptible report.",["m-acin"])
_FQ=("P","Listed only for strains that are not multidrug-resistant.",["m-acin","idsa26:section 5"])
NB("aba-ndm")["CIP"]=_FQ; XX["aba-oxa23"]["CIP"]=_FQ
NB("efa-wt")["CIP"]=("P","Its activity against enterococci is modest, a poor choice in the blood.",["hale18"])
by["kpn-esbl"]['india']=("29.2% of K. pneumoniae from sites other than urine and faeces were susceptible to piperacillin-tazobactam in 2025.",["icmr25:Table 2.1"])
by["pae-mbl"]['india']=(by["pae-mbl"]['india'][0],["icmr25:Table 3.10"])
by["aba-ndm"]['india']=("NDM was found in at least 179 of the 360 A. baumannii isolates tested for genes in 2025, usually with OXA-23.",["icmr25:Table 3.11"])
# lung rows for ESBL Klebsiella: the three carbapenems IDSA prefers outside the urinary tract (the pilot ESBL E. coli
# card's own site rows wait in pilot-proposals.json for the owner's yes)
_LUNG=[ov("MEM","lung",("F","Stable to ESBL, and preferred over ertapenem in the critically ill.",["idsa26:Q1.3"])),
       ov("IPM","lung",("F","Stable to ESBL, and preferred with meropenem in the critically ill.",["idsa26:Q1.3"])),
       ov("ETP","lung",("W","Stable to ESBL. Meropenem is preferred in critical illness or low albumin.",["idsa26:Q1.3"]))]
by["kpn-esbl"]['o']+=_LUNG
# questions rewritten: two answers could be read off the bug's tag (it stays on screen), one off the verdict ladder
SRC["mcleod24"]=("Sulbactam-durlobactam review, Future Microbiol 2024","https://doi.org/10.2217/fmb-2023-0248")
by["aba-ndm"]['q']=("Durlobactam blocks β-lactamases of which Ambler classes?",["A only","A and C only","A, C and D","A, B and C"],2,["mcleod24","idsa26:Q5.1"])
by["kpn-ncp"]['q']=("This Klebsiella resists ertapenem but is mCIM negative. Along with porin loss, what breaks the drug?",["KPC","NDM","OXA-48-like","ESBL or AmpC"],3,["idsa26","sfeir19"])
by["pae-mbl"]['q']=("A metallo-β-lactamase cannot break aztreonam. What usually defeats it in this Pseudomonas?",["Loss of OprD","AmpC and efflux pumps","An OXA-48-like enzyme","A 16S rRNA methylase"],1,["idsa26:Q4.4"])
# --- batch 3 (ICU Gram-positives, meningitis and C. difficile): gaps, bloodstream rows, questions; 24 Dec 2026
SRC["escmid16m"]=("ESCMID guideline on acute bacterial meningitis, Clin Microbiol Infect 2016","https://doi.org/10.1016/j.cmi.2016.01.007")
SRC["cdc-mening"]=("CDC, meningococcal disease clinical guidance","https://www.cdc.gov/meningococcal/hcp/clinical-guidance/index.html")
SRC["cdc-mrisk"]=("CDC, meningococcal disease risk factors","https://www.cdc.gov/meningococcal/risk-factors/")
SRC["cdc-hand"]=("CDC, hand hygiene for healthcare workers","https://www.cdc.gov/clean-hands/hcp/clinical-safety/index.html")
SRC["brown21"]=("UK guidelines on treating MRSA, JAC Antimicrob Resist 2021","https://doi.org/10.1093/jacamr/dlaa114")
SRC["nelson17"]=("Antibiotics for C. difficile diarrhoea, Cochrane review 2017","https://doi.org/10.1002/14651858.CD004610.pub5")
SRC["escmid21cd"]=("ESCMID guidance on C. difficile infection, Clin Microbiol Infect 2021","https://doi.org/10.1016/j.cmi.2021.09.038")
SRC["burnett16"]=("Ceftaroline as salvage therapy in MRSA bacteraemia, Ann Pharmacother 2016","https://doi.org/10.1177/1060028016664361")
SRC["kempf24"]=("Ceftaroline against bloodstream isolates, Infect Drug Resist 2024","https://doi.org/10.2147/IDR.S423004")
SRC["eucast-dap"]=("EUCAST rationale document, daptomycin","https://www.eucast.org/fileadmin/eucast/pdf/rationale_documents/bacteria/Daptomycin_Rationale_Document_2.0_20210512.pdf")
SRC["babu11"]=("Staphylococcus lugdunensis, Expert Rev Anti Infect Ther 2011","https://doi.org/10.1586/eri.11.110")
SRC["stevens93"]=("Penicillin-binding proteins and the inoculum effect, J Infect Dis 1993","https://doi.org/10.1093/infdis/167.6.1401")
_T61="icmr25:Table 6.1"; _T83="icmr25:Table 8.3"
NB("cns-mr").update(CPT=("T","Active against most bloodstream isolates in surveillance. Use on a susceptible report.",["kempf24"]),
    SXT=("T","About a third of staphylococci other than S. aureus were resistant in India in 2025. Use on a susceptible report.",[_T61]),
    MIN=("T","Most staphylococci other than S. aureus were tetracycline susceptible in India in 2025. Use on a susceptible report.",[_T61]),
    LVX=("P","Hospital strains are often resistant to fluoroquinolones.",["cons21",_T61]))
NB("spn-r").update(MEM=("T","A listed alternative only when the strain tests susceptible to ceftriaxone.",["escmid16m"]),
    FEP=("T","A listed alternative only when the strain tests susceptible to ceftriaxone.",["escmid16m","m-ceph"]),
    LZD=("W","A listed alternative when the strain resists ceftriaxone.",["escmid16m"]))
NB("spy-wt").update(TEC=("W","Active, and covers MRSA when that is possible.",["smpc-tec"]),
    DAP=("W","Licensed for streptococcal skin infection. Penicillin is the better drug.",["eucast-dap"]),
    TGC=("P","Serum levels are low and it carries a mortality warning. Not for septic shock.",["m-tgc","tygacil"]),
    CAZ=("P","Weak against streptococci.",["m-ceph"]))
NB("nme-wt")["CIP"]=("T","Listed as an alternative when the strain resists penicillin. Resistance is reported, so use it on a susceptible report.",["escmid16m","m-nme"])  # owner ruling 24 Dec 2026
NB("nme-wt")["AMP"]=("T","Only once the report shows it is penicillin susceptible.",["cdc-mening"])
NB("cdi-wt").update(TGC=("W","ESCMID allows it in the vein beside oral therapy in severe-complicated disease.",["escmid21cd"]))
NB("efa-wt")["TEC"]=("W","Active like vancomycin, for when ampicillin cannot be used.",["smpc-tec"])
by["spn-r"]['o']+=[ov("PEN","blood",("W","Outside the meninges it still works. All 66 such isolates were susceptible in India in 2025.",[_T83])),
    ov("CRO","blood",("W","Reliable outside the meninges. Every such isolate was susceptible to cefotaxime in India in 2025.",[_T83]))]
by["spy-wt"]['o']+=[ov("PEN","blood",("F","No clinical resistance has ever been reported.",["m-strep"])),
    ov("AMP","blood",("W","Active wherever penicillin is.",["m-strep","m-pen"])),ov("CRO","blood",("W","Active, but broader than penicillin.",["m-ceph"]))]
by["lmo-wt"]['o']+=[ov("AMP","blood",("F","The drug of choice, usually with gentamicin.",["m-list"])),
    ov("PEN","blood",("W","An alternative to ampicillin.",["m-list"])),ov("SXT","blood",("W","The choice in penicillin allergy.",["m-list"]))]
by["nme-wt"]['o']+=[ov("CRO","blood",("F","The first choice before and after the report.",["cdc-mening"])),
    ov("PEN","blood",("T","Only once the report shows it is susceptible.",["cdc-mening"])),
    ov("AMP","blood",("T","Only once the report shows it is susceptible.",["cdc-mening"]))]
SITEP.setdefault("sau-mrsa",[]).extend([ov("TEC","blood",("W","An alternative when first-line agents cannot be used.",["brown21"])),
    ov("CLI","blood",("T","Needs a susceptible report and a negative D-test. Not the drug for blood.",["m-staph","m-cli"])),
    ov("CPT","blood",("T","A salvage option for persistent bacteraemia, on a susceptible report.",["burnett16"]))])
by["spn-r"]['india']=("In 2025, 7 of 29 meningeal isolates were susceptible to penicillin and 22 of 29 to cefotaxime.",[_T83])
by["cns-mr"]['india']=("Among staphylococci other than S. aureus in 2025, about 79% were methicillin-resistant and 5.4% linezolid-resistant.",[_T61])
by["cdi-wt"]['ifun']=None
# the drafted questions gave their answer away on the verdict screen
by["cns-mr"]['q']=("Which coagulase-negative staphylococcus behaves like S. aureus and is treated as seriously?",["S. epidermidis","S. haemolyticus","S. lugdunensis","S. hominis"],2,["babu11"])
by["spy-wt"]['q']=("Why can penicillin fail when group A streptococci are very many and have stopped dividing?",["They start making a β-lactamase","They express fewer penicillin-binding proteins","Their penicillin-binding proteins mutate","They pump penicillin out"],1,["stevens93"])
by["lmo-wt"]['q']=("Which patient with meningitis most needs cover for Listeria?",["A 40-year-old with otitis media","A 62-year-old on long-term steroids","A 25-year-old with a petechial rash","A 35-year-old with a skull base fracture"],1,["m-list","m-men"])
by["cdi-wt"]['q']=("Which measure best removes C. difficile spores from hands?",["Alcohol hand rub","Chlorhexidine hand rub","Povidone iodine rub","Soap and water"],3,["cdc-hand"])
by["nme-wt"]['q']=("A patient has a second episode of meningococcal disease. Which deficiency should you look for?",["Terminal complement components","Immunoglobulin A","Neutrophil oxidative burst","CD4 T cells"],0,["cdc-mrisk"])
# --- batch 4 (atypical and tropical): wording and scene fixes, a leptospirosis trial, new questions; 24 Dec 2026
SRC["sup04"]=("Penicillin, doxycycline and cefotaxime in severe leptospirosis, randomised trial, Clin Infect Dis 2004","https://doi.org/10.1086/425001")
NB("lep-wt").update(DOX=("W","A satisfactory alternative to penicillin G in a randomised trial of severe disease.",["sup04","m-lepto"]),
    CRO=("F","A listed choice for severe disease, given once a day. Cefotaxime did as well as penicillin G in a randomised trial.",["m-lepto","sup04"]),
    AZM=UW("source"))
NB("leg-wt")["DOX"]=("P","Can work in mild pneumonia, but is not relied on in severe disease.",["m-leg"])
NB("sty-cipr")["AZM"]=("W","100% of Indian isolates were susceptible, though MICs are creeping up. An alternative to ceftriaxone.",["sefi24","m-typh"])
NB("ots-wt").update(DOX=("F","The core drug. In severe disease, beside azithromycin, treatment failure fell from 47% to 33%.",["intrest","m-scrub"]),
    AZM=("F","In severe disease, beside doxycycline. The choice in pregnancy.",["intrest","m-scrub"]))
NB("mpn-wt")["DAP"]=("P","Lung surfactant inactivates it, whatever the organism.",["m-dap"])
NB("noc-spp")["TGC"]=("T","An alternative on a susceptible report.",["m-noc"])
by["mpn-wt"]['ifun']=None
by["bps-wt"]['o']+=[ov("CAZ","lung",("F","First choice for the intravenous phase, for at least 10 to 14 days.",["cdc-mel","m-mel"])),
    ov("MEM","lung",("F","The choice in critical illness or brain infection.",["cdc-mel"])),ov("IPM","lung",("W","An accepted substitute for ceftazidime.",["m-mel"]))]
by["pmp-wt"]['q']=("Which enzyme of Proteus raises urine pH and builds struvite stones?",["Urease","Catalase","Coagulase","Oxidase"],0,["m-prot"])
by["sty-cipr"]['q']=("Mutations in which target make Salmonella Typhi non-susceptible to ciprofloxacin?",["DNA gyrase","Penicillin-binding protein 3","The 30S ribosome","RNA polymerase"],0,["m-typh"])
by["bcc-wt"]['q']=("What change in the cell envelope of B. cepacia complex blocks the polymyxins?",["Altered lipid A","Loss of the OprD porin","A thicker peptidoglycan wall","Loss of the capsule"],0,["m-poly"])
by["bps-wt"]['q']=("At least how long should the oral eradication phase of melioidosis last?",["2 weeks","6 weeks","3 months","12 months"],2,["cdc-mel"])
by["mpn-wt"]['q']=("How is Mycoplasma pneumonia best confirmed when Gram stain shows nothing?",["Gram stain of sputum","PCR","Blood culture at 48 hours","Urine antigen"],1,["cdc-myco"])
by["ots-wt"]['q']=("Which finding on examination is most characteristic of scrub typhus?",["An eschar","Koplik spots","Rose spots","Janeway lesions"],0,["m-scrub"])
by["lep-wt"]['q']=("In the randomised trial of severe leptospirosis, doxycycline beat penicillin G in patients with which other infection?",["Rickettsial infection","Dengue","Typhoid","Malaria"],0,["sup04"])
by["noc-spp"]['q']=("Which investigation should follow a diagnosis of pulmonary nocardiosis?",["Imaging of the brain","An echocardiogram","A bone scan","A colonoscopy"],0,["m-noc"])
# every row the two graders differed on, or only the second one graded: the owner has ruled on each
RULED1={("sau-mssa",k,"blood") for k in("PEN","AMP","CAZ","CZA","CRO","AMK","LVX")}|{("spn-s",k,"lung") for k in("SXT","TGC","NIT","AMP","CFZ","CLX","CT")}|\
 {("bfr-wt",k,"abdomen") for k in("IPM","MEM","LVX")}|{("efm-vana",k,"blood") for k in("AMP","PEN","AMC")}|\
 {("efa-wt","CRO","blood"),("efa-wt","NIT","bladder"),("eco-wt","AMK","blood"),("sma-wt","CAZ","blood")}
RULED=dict.fromkeys(RULED1,"batch-1")
# rows the owner's earlier answers already settle (open rulings 1, 3, 6, 7 and the Serratia ruling)
RULED.update({(b,"FPZ","blood"):"open-1" for b in("eco-esbl","kpn-oxa48","kpn-ndm","kpn-kpc","ecl-ampc","eco-ndm","kpn-esbl","kpn-ndm-oxa48","kpn-ncp","kpn-cre-pmbr")})
RULED.update({("eco-ndm","FOS","blood"):"open-3",("eco-ndm","PMB","blood"):"open-6",("eco-ndm","CST","blood"):"open-6",("pae-dtr","IMR","lung"):"open-7",("sma-wt","ATM","blood"):"serratia"})
# rows of the 24 Dec check that the owner's earlier answers already settle (open rulings 8, 1 and 3)
# the owner ruled on 2026-12-25 after a literature check: aztreonam-avibactam for MBL Pseudomonas is Test first
RULED[("pae-mbl","AZA","lung")]="25-dec-lit"
RULED.update({(b,"TGC","lung"):"open-8" for b in("eco-ndm","kpn-ndm-oxa48","kpn-ncp","kpn-cre-pmbr")})
RULED.update({("eco-wt","FPZ","blood"):"open-1",("eco-wt","FOS","blood"):"open-3"})
# every other difference recorded by 24 Dec: the owner ruled on the review sheets ("do all of that"); [bug, drug id, site]
_C={v:k for k,v in ID.items()}
RULED.update({(b,_C[d],s):"24-dec" for b,d,s in json.load(open(HERE+'/rulings-24dec.json'))})
# --- partners
PART={('aba-ndm',k):["second active agent"] for k in("FDC","PMB","MIN")}
PART.update({('spn-r','CRO'):["vancomycin"],('spn-r','VAN'):["ceftriaxone"],('cdi-wt','MTZ'):["vancomycin"],('cdi-wt','TGC'):["vancomycin"],('aba-wt','LVX'):["second active agent"],('aba-wt','CIP'):["second active agent"],
 ('aba-oxa23','MIN'):["second active agent"],('stm-wt','MIN'):["second active agent"]})
# necrotising fasciitis: every cell-wall agent goes with clindamycin; clindamycin goes with any one of them
for k in "PEN AMP CLX AMC AS PTZ CFZ CRO FEP CPT ETP IPM MEM VAN TEC DAP".split(): PART[('spy-wt',k)]=["clindamycin"]
PART[('spy-wt','CLI')]=["second active agent"]
for k in("IPM","MEM","AMK","LZD"): PART[('noc-spp',k)]=["co-trimoxazole"]
NF={"pae-wt","pae-dtr","aba-oxa23","stm-wt","pae-mbl","aba-wt","aba-ndm"}
WN={"source":"another open source","your ruling":"your ruling","eucast-clsi":"EUCAST and CLSI tables","clsi-breakpoints":"CLSI breakpoint tables","icmr-treatment":"ICMR treatment guideline","icmr25":"ICMR 2025 report"}
def waits(bug,t):
    w=list(t[3]) if len(t)>3 else []
    ids={x.split(':')[0] for x in t[2]}
    if t[0] not in "U" and ids and ids&{"clsi-tab","benac19"}: w.append("eucast-clsi")
    return sorted(set(w))
def src(s): return [{"id":x.split(':')[0],"at":x.split(':')[1] if ':' in x else None,"checked":"2026-12-24" if x.startswith(("sup04","mrsa11","escmid","cdc-","brown21","nelson17","burnett16","kempf24","eucast-dap","babu11","stevens93")) else "2026-12-23" if x.startswith(("idsa26","icmr25","clsi34","lzd-pi","smpc-tec","aspect-np","markowitz92","hale18","aac20","ats16","idsa-cyst","heil16","mcleod24")) else CHK} for x in s]
S2=json.load(open(HERE+'/blind-new.json'))
S3={}  # per-site blind checks of batches 1 and 2: {bug: {drug: {site: answer}}}, site rows included
for _f in('blind-batch1.json','blind-batch2.json','blind-batch3.json','blind-batch4.json'):
    for _b,_d in json.load(open(HERE+'/'+_f)).items():
        for _k,_s in _d.items(): S3.setdefault(_b,{}).setdefault(_k,{}).update(_s)
def sp(bug,k,v,site,lead):
    y=S3.get(bug,{}).get(ID[k],{}).get(site or lead) or (None if site else S2.get(bug,{}).get(ID[k]))
    if not y: return {"result":"not done","verdict":None,"reason":None,"ruling":None,"ruled_on":None}
    ruled=RULED.get((bug,k,site or lead))
    return {"result":"not graded in first pass" if v=="U" else "agree" if y["v"]==V[v] else "differs","verdict":y["v"],"reason":y["r"],"ruling":ruled,"ruled_on":{"serratia":"2026-12-22","24-dec":"2026-12-24","24-dec-blind":"2026-12-24","25-dec-lit":"2026-12-25"}.get(ruled,"2026-12-23") if ruled else None}
ONLYIF={("kpn-esbl","PTZ","urine"):"not critically ill and no bacteraemia",("cdi-wt","VAN",None):"given by mouth, tube or enema"}
def cell(bug,lead,k,t,site=None):
    v=t[0]
    return dict(bug=bug,drug=ID[k],site=site or("any" if v=="N" else lead),sites_checked=[site] if site else (["blood","lung","urine"] if v=="N" and lead in("blood","lung") else [] if v=="U" else [lead]),
      verdict=V[v],reason=t[1] or None,src=src(t[2]),needs_partner=PART.get((bug,k)) if not site else None,only_if=ONLYIF.get((bug,k,site)),
      second_pass=sp(bug,k,v,site,lead),waits_for=waits(bug,t))
LEAD={c['id']:c['site'] for c in P.CARDS}
cells=[]
for b,d in PX.X.items():
    for k in NEW: cells.append(cell(b,LEAD[b],k,d[k]))
prop_site=[]
# SITEP holds the site rows. Those of the pilot drugs waited as proposals until the owner said yes on 24 Dec 2026;
# they load with the later cards, except the ones the pilot files already carry.
PILOT={(c['bug'],c['drug'],c['site']) for c in json.load(open(DATA+'cells.json'))}
for b,o in SITEP.items():
    for x in o:
        z=cell(b,None,x[0],x[2:],x[1])
        if (b,z['drug'],z['site']) not in PILOT: cells.append(z)
for b in N:
    for k in CODES: cells.append(cell(b['id'],b['site'],k,b['c'][k]))
    for x in b['o']: cells.append(cell(b['id'],b['site'],x[0],x[2:],x[1]))
# --- the owner's rulings of 24 Dec 2026 that change a card: aminoglycosides in urine and gentamicin for cystitis need a
# susceptible report; a carbapenem or ampicillin-sulbactam is first choice for susceptible A. baumannii
_CR="A listed alternative in complicated UTI, once a day, on a susceptible report."
_ESB="A listed alternative in complicated UTI, on a susceptible report."
_CYS="A single dose treats cystitis. Use on a susceptible report."
_AB="A preferred choice for pneumonia on a susceptible report."
OWNER={(b,k,"urine"):("T",_CR,[]) for b in("eco-ndm","kpn-cre-pmbr","kpn-kpc","kpn-ncp","kpn-ndm","kpn-ndm-oxa48","kpn-oxa48") for k in("AMK","GEN")}
OWNER.update({(b,"GEN","urine"):("T",_ESB,[]) for b in("eco-esbl","kpn-esbl")})
OWNER.update({(b,"GEN","bladder"):("T",_CYS,[]) for b in("eco-esbl","kpn-esbl")})
OWNER.update({("pae-dtr","AMK","urine"):("T","An alternative in complicated UTI, once a day, on a susceptible report.",[]),
    ("aba-wt","AS","lung"):("F","The sulbactam does the killing. A preferred choice on a susceptible report.",["ats16"]),
    ("aba-wt","MEM","lung"):("F",_AB,["ats16"]),("aba-wt","IPM","lung"):("F",_AB,["ats16"])})
# --- the owner's rulings of 24 Dec 2026 on the blind check of batches 3 and 4
_NOTB="Not among the drugs listed for a bloodstream infection with this bug."
OWNER.update({(b,k,"blood"):("P",_NOTB,["crbsi09"]) for b,k in
    (("sau-mrsa","CLI"),("sau-mssa","CLI"),("cns-mr","GEN"),("cns-mr","MIN"),("cns-mr","CLI"),("cns-mr","SXT"))})
OWNER.update({("lmo-wt","PEN","csf"):("F","Penicillin G or ampicillin is the drug of choice, usually with gentamicin.",["m-list","m-men"]),
    ("lmo-wt","PEN","blood"):("F","Penicillin G or ampicillin is the drug of choice.",["m-list"]),
    ("bcc-wt","SUD","blood"):("N","Built and licensed for Acinetobacter alone.",["xacduro"]),
    ("bps-wt","IPM","blood"):("F","One of the three intravenous drugs for the intensive phase.",["cdc-mel","m-mel"]),
    ("bps-wt","IPM","lung"):("F","One of the three intravenous drugs for the intensive phase.",["cdc-mel","m-mel"])})
RULED.update({(b,k,s):"24-dec-blind" for b,k,s in OWNER if (b,k,s) not in RULED and (b,k,s) in
    {(x,y,"blood") for x,y in (("sau-mrsa","CLI"),("sau-mrsa","SXT"),("sau-mssa","CLI"),("cns-mr","GEN"),("cns-mr","MIN"),("cns-mr","CLI"),("cns-mr","SXT"),("lmo-wt","PEN"),("bcc-wt","SUD"),("bps-wt","IPM"))}
    | {("lmo-wt","PEN","csf"),("bps-wt","IPM","lung")}})
_LEADS={**LEAD,**{b['id']:b['site'] for b in N}}
_done=set()
for c in cells:
    bug,k=c['bug'],_C[c['drug']]; key=(bug,k,c['site'])
    if key not in OWNER: continue
    v,why,more=OWNER[key]; _done.add(key)
    c['verdict'],c['reason']=V[v],why
    c['src']+=[x for x in src(more) if x['id'] not in {y['id'] for y in c['src']}]
    c['second_pass']=sp(bug,k,v,None if c['site']==_LEADS[bug] else c['site'],_LEADS[bug])
assert _done==set(OWNER),set(OWNER)-_done
# Listeria resists every cephalosporin wherever it sits, so those rows stand for blood too
for c in cells:
    if c['bug']=="lmo-wt" and c['verdict']=="none" and _C[c['drug']] in("CFZ","CRO","CAZ","FEP","CPT"): c['sites_checked']=["csf","blood"]
LIBRARY_ONLY={"bcc-wt","bps-wt","ots-wt","lep-wt"}  # fewer than eight drugs graded at the bug's own site that are not obvious wrong answers: in Compare and the library, not on the wheel
TAG={"eco-wt":("E. coli","Susceptible"),"eco-ndm":("E. coli","NDM"),"kpn-esbl":("K. pneumoniae","ESBL"),"kpn-ndm-oxa48":("K. pneumoniae","NDM and OXA-48"),"kpn-ncp":("K. pneumoniae","Porin loss"),"kpn-cre-pmbr":("K. pneumoniae","NDM, polymyxin R"),"pmp-wt":("Proteus group","Wild type"),"sty-cipr":("S. Typhi","Cipro R"),"pae-mbl":("P. aeruginosa","MBL"),"aba-wt":("A. baumannii","Susceptible"),"aba-ndm":("A. baumannii","NDM"),"bcc-wt":("B. cepacia","Complex"),"bps-wt":("B. pseudomallei","Melioidosis"),"sau-mssa":("S. aureus","MSSA"),"cns-mr":("CoNS","Methicillin R"),"efa-wt":("E. faecalis","Ampicillin S"),"spn-s":("Pneumococcus","Penicillin S"),"spn-r":("Pneumococcus","Reduced β-lactam"),"spy-wt":("S. pyogenes","Group A"),"lmo-wt":("Listeria","Meningitis"),"bfr-wt":("B. fragilis","Anaerobe"),"cdi-wt":("C. difficile","Colitis"),"nme-wt":("Meningococcus","Meningitis"),"leg-wt":("Legionella","Pneumonia"),"mpn-wt":("Mycoplasma","Pneumonia"),"ots-wt":("Scrub typhus","Orientia"),"lep-wt":("Leptospira","Severe disease"),"noc-spp":("Nocardia","By species")}
name2={v:k for k,v in ID.items()}
bugs=[]
for b in N:
    pk=lambda t: None if not b[t] else {"text":b[t][0],"src":src(b[t][1]),"waits_for":sorted(set(list(b[t][2]) if len(b[t])>2 else [])|({"icmr25"} if "icmr-press" in b[t][1] else set()))}
    for p in b.get('pairs',[]): assert all(x in name2 for x in p),p
    g=b['group']
    sites=[b['site']]+[s for s in dict.fromkeys(x[1] for x in b['o']) if s!=b['site']]
    bugs.append(dict(id=b['id'],organism=b['organism'],short=b['short'],label=TAG[b['id']][0],tag=TAG[b['id']][1],group=g,resistance=b['resistance'],lead_site=b['site'],sites=sites,scene=b['scene'],mechanism=b['mech'],lab_clue=pk('lab'),india=pk('india'),if_unavailable=pk('ifun'),pairs=b.get('pairs',[]),
      why={"stem":b['q'][0],"options":b['q'][1],"key":b['q'][2],"src":src(b['q'][3])},take_home=b['home'],playable=b['id'] not in LIBRARY_ONLY,links={"notes":[],"pearls":[],"guidelines":[]},signoff={"by":None,"on":None,"review_by":None}))
# --- drugs
AW={}
for k in "AMP AMC PEN CFZ CLI CLX DOX GEN MTZ NIT".split(): AW[k]="Access"
for k in "AZM CAZ CIP IPM TEC".split(): AW[k]="Watch"
for k in "ATM CPT CST FOS IMR MIN".split(): AW[k]="Reserve"
AW["CSL"]="Not recommended"
SHORT=dict(PEN="Benzyl-|penicillin",AMP="Ampi-|cillin",CLX="Cloxa-|cillin",AMC="Amox-|clav",CFZ="Cefa-|zolin",CAZ="Ceftaz-|idime",CSL="Cefop-|sulb",CPT="Cefta-|roline",IPM="Imi-|penem",ATM="Aztre-|onam",IMR="Imi-|rele",FPE="Cefep-|enmeta",FPZ="Cefep-|zideb",GEN="Genta-|micin",CST="Colistin|",FOS="Fosfo-|mycin",MIN="Mino-|cycline",DOX="Doxy-|cycline",CIP="Cipro-|floxacin",TEC="Teico-|planin",CLI="Clinda-|mycin",AZM="Azithro-|mycin",MTZ="Metro-|nidazole",NIT="Nitro-|furantoin")
T_="Time above the MIC"; Cx="Peak against the MIC"; A_="AUC against the MIC"
KT=(T_,["m-over"]);KC=(Cx,["m-over"]);KA=(A_,["m-over"]);K0=(None,[])
TOX={}
def tx(codes,k,t,s):
    for c in codes.split(): TOX[c]=(k,t,s)
tx("PEN AMP CLX AMC AS PTZ",KT,"Allergy. Seizures at high dose, above all when the kidneys fail.",["m-pen"])
tx("CFZ CAZ CSL FEP CPT CZA CT FDC FPE FPZ",KT,"Allergy, and C. difficile colitis.",["m-ceph","m-cli"])
tx("CRO",KT,"Never in the same line as calcium, because the two precipitate.",["m-ceph"])
tx("ETP MEM MVB",KT,None,[]); tx("IPM IMR",KT,"Seizures, above all at high dose or when the kidneys fail.",["m-carb"])
tx("ATM AZA",KT,"Safe in β-lactam allergy, except to ceftazidime or cefiderocol.",["m-atm"]); tx("SUD",KT,None,[])
tx("AMK GEN",KC,"Kidney injury, permanent hearing or balance loss, and neuromuscular block.",["m-ag"])
tx("PMB",K0,"Kidney injury that rises with dose, and nerve toxicity.",["m-poly"]); tx("CST",K0,"A prodrug that injures the kidney in about 30%.",["m-poly","idsa26:Q3.1"])
tx("VAN",KA,"Kidney injury, and an infusion reaction when run too fast.",["m-van"]); tx("TEC",K0,"Kidney injury and low platelets, so check levels and blood counts.",["smpc-tec"])
tx("DAP",KC,"Muscle injury, so check CK weekly. Eosinophilic pneumonia is rare.",["m-dap"]); tx("LZD",K0,"Low platelets after two weeks, serotonin syndrome, lactic acidosis and neuropathy.",["m-lzd"])
tx("CIP LVX",KC,"Tendon rupture, QT prolongation, neuropathy and aortic aneurysm.",["m-fq"]); tx("CLI",KA,"The classic cause of C. difficile colitis.",["m-cli"])
tx("SXT",K0,"High potassium, rash, and a creatinine rise.",["m-sxt"]); tx("TGC",KA,"A boxed warning for higher mortality.",["m-tgc","tygacil"]); tx("MIN",KA,"Dizziness from its effect on the inner ear is common.",["m-tet"]); tx("DOX",KA,"Oesophageal erosions if taken without water, and photosensitivity.",["m-tet"])
tx("AZM",K0,"QT prolongation.",["m-mac"]); tx("MTZ",K0,"Neuropathy with long courses, and a metallic taste.",["m-mtz"]); tx("NIT",K0,"Lung injury with long courses. The US label rules it out below a creatinine clearance of 60 mL/min.",["m-nit"]); tx("FOS",K0,None,[])
PN={v:k for k,v in ID.items()}
drugs=[]
for a,n,cl,tg,_ in D2:
    k=PN[a]; kk,t,s=TOX[k]
    drugs.append(dict(id=a,name=n,**{"class":cl},target=tg,aware=AW.get(k),column=SHORT[k].strip("|").split("|"),pkpd={"text":kk[0],"src":src(kk[1])} if kk[0] else None,toxicity={"text":t,"src":src(s)} if t else None))
pil=json.load(open(DATA+'drugs.json'))
prof=[dict(id=d['id'],pkpd=(lambda z:{"text":z[0][0],"src":src(z[0][1])} if z[0][0] else None)(TOX[PN[d['id']]]),toxicity=(lambda z:{"text":z[1],"src":src(z[2])} if z[1] else None)(TOX[PN[d['id']]])) for d in pil]
# --- mechanisms
def me(i,n,d,l,s,ids,new=False): return dict(id=i,name=n,defeats=d,lab_clue=l,src=src(s),resistance_ids=ids.split(),added=new)
MECH=[me("esbl","ESBL (CTX-M)","Penicillins, cephalosporins and aztreonam.","Ceftriaxone MIC of 4 µg/mL or more.",["idsa26:section 1"],"esbl-ctx-m"),
me("ampc","AmpC","Third-generation cephalosporins and piperacillin-tazobactam.","The species name. Suspect it even when ceftriaxone reads susceptible.",["idsa26:Q2.1"],"ampc-inducible ampc-derepressed"),
me("kpc","KPC","Carbapenems and most older β-lactams.","mCIM positive, eCIM negative.",["sfeir19","idsa26:Q3.4"],"kpc"),
me("oxa48","OXA-48-like","Carbapenems, often at a low MIC.","mCIM positive, eCIM negative. The meropenem MIC can still read low.",["sfeir19","boyd22"],"oxa-48-like"),
me("mbl","NDM, VIM and IMP","Every β-lactam except aztreonam.","mCIM and eCIM both positive.",["sfeir19","idsa26:Q3.5"],"mbl-ndm mbl-vim-imp-ndm"),
me("oxa23","OXA-23","Carbapenems in Acinetobacter.","Meropenem and imipenem both resistant.",["amar25"],"oxa-23"),
me("l1l2","L1 and L2","Carbapenems and most β-lactams in Stenotrophomonas.","Resists meropenem by nature.",["mojica22","clsi34:Table B2"],"l1-mbl l2-serine"),
me("porin","Porin loss","Carbapenems, ertapenem first.","Ertapenem resistant, mCIM negative.",["idsa26:Q3.3","sfeir19"],"porin-loss oprd-loss"),
me("efflux","Efflux pumps","Several classes together.","Resistance across unrelated classes in one isolate.",["pa23"],"efflux-mex efflux-rnd dtr"),
me("pbp","Altered PBP","β-lactams in MRSA, E. faecium and some pneumococci.","Oxacillin resistant, with mecA or PBP2a detected.",["pbp2a19","m-spn"],"pbp2a-meca pbp5 pbp-altered penicillin-reduced"),
me("van","D-Ala-D-Lac (vanA, vanB)","Vancomycin. vanA also defeats teicoplanin.","Teicoplanin separates vanA from vanB.",["ent12"],"vana-d-ala-d-lac"),
me("lipida","Lipid A change","Polymyxins.","Needs broth microdilution. A disc test cannot show it.",["poirel17"],"lipid-a polymyxin-intrinsic"),
me("ribosome","Ribosome change (erm)","Macrolides and clindamycin.","A positive D-test shows inducible clindamycin resistance.",["m-cli","m-mac"],""),
me("gyrase","Gyrase and topoisomerase change","Fluoroquinolones.","Test ciprofloxacin itself in Salmonella Typhi.",["m-typh","m-fq"],"gyrase"),
me("ame","Aminoglycoside-modifying enzymes","Gentamicin and tobramycin, often sparing amikacin.","Gentamicin resistant, amikacin susceptible.",["doi16","m-ag"],""),
me("rmt","16S rRNA methylases (ArmA, Rmt)","Gentamicin, tobramycin and amikacin together. Often travels with NDM.","All three aminoglycosides highly resistant.",["doi16","arma19"],"",True),
me("pbp3","PBP3 insertion","Lowers aztreonam-avibactam and cefiderocol activity in E. coli with NDM.","A raised aztreonam-avibactam MIC in an NDM E. coli.",["idsa26:Q3.5"],"pbp3-insertion",True)]
# --- pilot proposals
def pr(b,k,v,r,s): return dict(kind="fill an ungraded pair",bug=b,drug=ID[k],site=LEAD[b],now="ungraded",suggested=V[v],reason=r,src=src(s))
PROP=[]
STAY=[("sma-wt","CZA"),("sma-wt","AZA"),("sma-wt","CT"),("sma-wt","FDC"),("sma-wt","MVB"),("aba-oxa23","SXT")]
RULING4["src"]=src(RULING4["src"])
props=dict(rulings_with_text=[],note="Nothing here is applied to the pilot files. Each line waits for a yes.",ungraded=PROP,still_open=[dict(bug=b,drug=ID[k]) for b,k in STAY],site_checks=prop_site,aware=[dict(drug="vancomycin",suggested="Watch",src=src(["who-res"]))],drug_profiles=prof)
# --- checks
ps=json.load(open(DATA+'cells.json')); un={(c['bug'],c['drug']) for c in ps if c['verdict']=="ungraded"}
assert un=={(p['bug'],p['drug']) for p in PROP}|{(b,ID[k]) for b,k in STAY}
full={(c['bug'],c['drug']) for c in ps}|{(c['bug'],c['drug']) for c in cells}; assert len(full)==1760,len(full)
seen=collections.Counter((c['bug'],c['drug'],c['site']) for c in cells); assert max(seen.values())==1,[k for k,v in seen.items() if v>1]
used=set()
def walk(o):
    if isinstance(o,dict):
        if 'id' in o and 'checked' in o: used.add(o['id'])
        for z in o.values(): walk(z)
    elif isinstance(o,list):
        for z in o: walk(z)
for o in(cells,bugs,drugs,MECH,props): walk(o)
assert used<=set(SRC),used-set(SRC)
for c in cells+PROP+prop_site:
    v=c.get('verdict') or c['suggested']
    if v!="ungraded": assert c['reason'] and c['src'],c
txt=json.dumps([cells,bugs,drugs,MECH,props],ensure_ascii=False)
assert not re.search(r"—|–|verify|probabl|\bmaybe\b|\bmight\b|appears|\blikely\b",txt)
for b in bugs:
    q=b['why']; assert len(set(q['options']))==4 and 0<=q['key']<4
    assert all(r in {x for m in MECH for x in m['resistance_ids']}|{"wild-type","penicillinase","biofilm","cephalosporin-intrinsic","beta-lactamase-cepa","aminoglycoside-uptake","spores","intracellular","no-cell-wall","species-dependent"} for r in b['resistance']),b['id']
sources={k:{"title":SRC[k][0],"url":SRC[k][1] or None} for k in SRC if k in used}
if __name__=="__main__":
    O=DATA
    for n,o in(("bugs-new.json",bugs),("cells-new.json",cells),("drugs-new.json",drugs),("sources-new.json",sources),("mechanisms.json",MECH),("pilot-proposals.json",props)): json.dump(o,open(O+n,'w'),ensure_ascii=False,indent=1)
    c=collections.Counter(x['verdict'] for x in cells); print(len(bugs),len(drugs),len(cells),c,len(sources),len(prop_site))
    w=collections.Counter((y,x['verdict']=="ungraded") for x in cells for y in x['waits_for']); print(w)
    print(collections.Counter(q['why']['key'] for q in bugs))
    print({b['id']:sum(x['verdict']=='ungraded' for x in cells if x['bug']==b['id']) for b in bugs})
