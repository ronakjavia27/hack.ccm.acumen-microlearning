import os; HERE=os.path.dirname(os.path.abspath(__file__)); DATA=os.path.dirname(HERE)+'/'
from base import *
X={}   # pilot bug -> {new drug code: cell}
nb=lambda e:("N",f"Broken down by {e}.",["idsa26:section 1"])
def fam(e,src,codes,why=None): return {c:("N",why or f"Broken down by {e}.",src) for c in codes.split()}
gnn={k:v for k,v in gn().items() if k in NEW}
FOSK=("P","Klebsiella carries fosA, which can inactivate it.",["idsa26:Q1.1"])
GENS=lambda e:("T",f"{e} does not touch it. Use on a susceptible report.",["m-ag","idsa26"])
X["eco-esbl"]={**gnn,**fam("ESBL",["idsa26:section 1","m-ceph"],"CFZ CAZ CPT"),"AMP":("N","Broken down by ESBL.",["m-pen","m-ecoli"]),"ATM":("N","Broken down by ESBL.",["m-atm"]),
"AMC":("P","Not suggested for ESBL bacteraemia, even as oral step-down.",["idsa26:Q1.3"]),"CSL":("P","Sulbactam does not reliably block ESBL, whatever the report says.",["m-pen"]),
"IPM":("F","Stable to ESBL, and preferred with meropenem in the critically ill.",["idsa26:Q1.3"]),"IMR":("W","Imipenem alone does the job. Kept for carbapenem-resistant bugs.",["idsa26:Q1.7"]),
"FPE":("W","Enmetazobactam shields cefepime from ESBL. The listed alternative to a carbapenem.",["idsa26:Q1.3","fpe25"]),"FPZ":FZB,"GEN":GENS("ESBL"),"CST":UW("your ruling"),
"FOS":UW("your ruling"),"CIP":("T","ESBL does not touch it. Suits oral step-down once the patient is stable and the bug is susceptible.",["idsa26:Q1.3"])}
O48="the ESBL that travels with OXA-48"
X["kpn-oxa48"]={**gnn,**fam(O48,["boyd22"],"CFZ CAZ CPT ATM"),"AMP":("N","Klebsiella is born resistant, and OXA-48 breaks it too.",["clsi-tab","pitout19"]),"AMC":("N","Clavulanate does not block OXA-48.",["pitout19"]),
"CSL":("N","Broken down by the ESBL that travels with OXA-48, and sulbactam does not block OXA-48.",["boyd22","m-pen"]),"IPM":("P","The MIC can read susceptible, yet cure on a carbapenem alone ranged from 0 to 66%.",["boyd22"]),
"IMR":("P","Relebactam blocks OXA-48 poorly. Avoid it even when it tests susceptible.",["idsa26:Q3.6","ed26"]),"FPE":("T","Resistance ran from about 1 to 13% in most lab series, with one at 67%.",["fpe25"]),"FPZ":FZB,
"GEN":("T","OXA-48 does not touch it, but 16S rRNA methylases can. Use on a susceptible report.",["boyd22","doi16"]),"CST":CSTC,"FOS":FOSK,"CIP":("T","OXA-48 does not touch it. Use on a susceptible report.",["idsa26:section 3"])}
NDMF=fam("NDM",["idsa26:Q3.5"],"CFZ CAZ CPT IPM AMP")
X["kpn-ndm"]={**gnn,**NDMF,"AMC":("N","Broken down by NDM, and clavulanate does not block it.",["idsa26:Q3.5","m-pen"]),"CSL":("N","Broken down by NDM, and sulbactam does not block it.",["idsa26:Q3.5","m-pen"]),
"ATM":("P","NDM cannot break it, but the ESBL that travels with NDM does. It needs avibactam.",["idsa26:Q3.5","m-atm"]),"IMR":("N","Relebactam does not block NDM.",["m-carb"]),"FPE":("N","Enmetazobactam does not block NDM. Resistance was 99% in one lab series.",["fpe25"]),
"FPZ":("T","Cured 95.6% of NDM infections in an uncontrolled Indian study. Licensed use is complicated UTI alone.",["fpz26"],["your ruling"]),
"GEN":("T","NDM does not touch it, but 16S rRNA methylases such as ArmA often travel with NDM and block all common aminoglycosides.",["arma19","doi16"]),"CST":CSTC,"FOS":FOSK,"CIP":("T","NDM does not touch it. Use on a susceptible report.",["idsa26:section 3"])}
X["kpn-kpc"]={**gnn,**fam("KPC",["idsa26:Q3.4","inhib20"],"CFZ CAZ CPT IPM AMP"),"ATM":("N","Broken down by KPC.",["m-atm"]),"AMC":("N","KPC breaks amoxicillin, and clavulanate does not block it.",["m-pen"]),"CSL":("N","KPC breaks cefoperazone, and sulbactam does not block it.",["m-pen"]),
"IMR":("F","Relebactam blocks KPC. Third in the panel's order after meropenem-vaborbactam and ceftazidime-avibactam.",["idsa26:Q3.4"]),"FPE":("P","Resistance was 37 to 58% in KPC producers.",["fpe25"]),"FPZ":FZB,"GEN":GENS("KPC"),"CST":CSTC,"FOS":FOSK,"CIP":("T","KPC does not touch it. Use on a susceptible report.",["idsa26:section 3"])}
X["ecl-ampc"]={**gnn,"AMP":("N","Broken down even at resting AmpC levels.",["idsa26:Q2.1"]),"AMC":("N","Broken down even at resting AmpC levels.",["idsa26:Q2.1"]),"CFZ":("N","Broken down even at resting AmpC levels.",["idsa26:section 2"]),
"CAZ":("P","Resistance emerges in roughly 20% of infections on a third-generation cephalosporin.",["idsa26:section 2"]),"CPT":UW("source"),"CSL":("P","Sulbactam does not reliably block AmpC, whatever the report says.",["m-pen"]),
"ATM":("P","AmpC breaks it once switched on.",["m-atm"]),"IPM":("W","A strong inducer that stays stable to AmpC. Keep it for cefepime failure or a co-produced ESBL.",["idsa26:section 2"]),"IMR":("W","Active, but kept for carbapenem-resistant bugs.",["idsa26:Q2.6"]),
"FPE":("W","No resistance in 85 AmpC producers. Cefepime alone usually does the job.",["fpe25"]),"FPZ":FZB,"GEN":("T","Neither induces AmpC nor is broken down by it. Use on a susceptible report.",["idsa26:section 2"]),"CST":UW("your ruling"),"FOS":UW("source"),"CIP":("T","Neither induces AmpC nor is broken down by it. Use on a susceptible report.",["idsa26:section 2"])}
X["sma-wt"]={**gnn,"AMP":PAN_ if False else ("N","Intrinsically resistant.",["clsi-tab"]),"AMC":("N","Intrinsically resistant.",["clsi-tab"]),"CFZ":("N","Intrinsically resistant.",["clsi-tab"]),"CAZ":("T","A low-risk AmpC species, so a susceptible report can be trusted.",["idsa26:Q2.2"]),
"CPT":UW("source"),"CSL":UW("source"),"ATM":UW("source"),"IPM":("W","Active, but broader than needed.",["idsa26:section 2"]),"IMR":UW("source"),"FPE":UW("source"),"FPZ":UW("source"),"GEN":("T","Use on a susceptible report.",["idsa26:Q2.2","m-ag"]),
"CST":("N","Lipid A carries a permanent positive charge that repels the drug.",["poirel17","m-poly"]),"FOS":UW("source"),"CIP":("T","Use on a susceptible report.",["idsa26:Q2.2"]),"NIT":NITN,"DOX":("N","Intrinsically resistant.",["benac19"])}
nf={**gnn,"NIT":NITN,"DOX":UW("eucast-clsi"),"MIN":UW("idsa26-nonferm")}
PAN=("N","Intrinsically resistant.",["clsi-tab"])
AG=("P","Can test susceptible, but it enters lung secretions poorly. Never the only drug for pneumonia.",["m-ag"])
pa=dict(PEN=GNP,AMP=PAN,CLX=GNP,AMC=PAN,CFZ=("N","No first-generation cephalosporin covers Pseudomonas.",["m-ceph"]),CPT=("N","The cephalosporin that covers MRSA misses Pseudomonas.",["m-ceph"]),MIN=("N","Intrinsically resistant.",["clsi-tab"]),DOX=("N","Intrinsically resistant.",["clsi-tab"]),NIT=NITN)
X["pae-wt"]={**nf,**pa,"CAZ":("F","Active, and preferred over a carbapenem when both test susceptible.",["idsa22:P. aeruginosa Q1"]),"CSL":UW("source"),"IPM":("W","Active, but kept for bugs that need a carbapenem. Loss of OprD ends it.",["idsa22:P. aeruginosa Q1","pa23"]),
"ATM":("F","Active, and one of the four non-carbapenem β-lactams preferred when susceptible.",["idsa22:P. aeruginosa Q1"]),"IMR":("W","Active, but kept for resistant Pseudomonas.",["idsa22:P. aeruginosa Q1","ed26"]),"FPE":("W","Cefepime alone does the same job.",["m-ceph"]),"FPZ":UW("source"),
"GEN":AG,"CST":UW("your ruling"),"FOS":("P","No agreed breakpoint exists for Pseudomonas, so a report means little.",["m-fos"]),"CIP":("T","The fluoroquinolone most active against Pseudomonas. Use on a susceptible report.",["m-fq"])}
DTR=("N","Resistant by the definition of DTR.",["idsa22:DTR definition"])
X["pae-dtr"]={**nf,**pa,"CAZ":DTR,"CSL":("N","Cefoperazone falls to the same AmpC and pumps as ceftazidime.",["pa23"]),"IPM":DTR,"ATM":DTR,"CIP":DTR,"IMR":("W","Active when susceptible. Named with ceftolozane-tazobactam and ceftazidime-avibactam.",["ed26"]),
"FPE":("N","Cefepime is lost in DTR, and enmetazobactam blocks ESBL rather than pumps or porin loss.",["idsa22:DTR definition","fpe25"]),"FPZ":UW("source"),"GEN":AG,"CST":("T","A last resort beside a β-lactam. Polymyxin B is preferred outside the urine.",["idsa22:DTR section","isccm26"]),"FOS":("P","No agreed breakpoint exists for Pseudomonas, so a report means little.",["m-fos"])}
AC=("N","OXA-23 and the bug's own cephalosporinase defeat it.",["amar25"])
X["aba-oxa23"]={**nf,"AMP":PAN,"AMC":PAN,"CFZ":AC,"CAZ":AC,"CPT":AC,"CSL":("T","Sulbactam does the killing. Pooled cure was about 70%, from small unblinded studies with no agreed breakpoint.",["csl23"]),"IPM":("N","Broken down by OXA-23. It is given only as the partner of sulbactam-durlobactam.",["ed26","amar25"]),
"ATM":PAN,"IMR":("N","Relebactam does not block OXA-23.",["yahav20"]),"FPE":UW("source"),"FPZ":UW("source"),"GEN":("P","Resistance genes are common, and it enters lung secretions poorly even when susceptible.",["amar25","m-ag"]),
"CST":("W","Active, as the second agent beside sulbactam. Polymyxin B is preferred.",["ed26","m-acin"]),"FOS":PAN,"MIN":("W","Active. An alternative within a combination.",["ed26"]),"DOX":("N","Intrinsically resistant, unlike minocycline.",["benac19"]),"CIP":UW("source")}
L=("N","Broken down by L1 and L2.",["mojica22"])
X["stm-wt"]={**nf,"AMP":L,"AMC":L,"CFZ":L,"CAZ":("P","A susceptible report misleads. L1 and L2 break it, and it is no longer advised.",["mojica22","steno21"]),"CPT":L,"CSL":L,"IPM":("N","Broken down by L1, a zinc enzyme.",["mojica22","m-carb"]),"ATM":("N","L1 spares it, but L2 breaks it. It needs avibactam.",["mojica22"]),
"IMR":("N","Relebactam does not block L1.",["mojica22","m-carb"]),"FPE":UW("source"),"FPZ":UW("source"),"GEN":("N","Intrinsic enzymes and pumps defeat aminoglycosides.",["mojica22","clsi-tab"]),"CST":("P","Lab results vary widely and the test is unreliable.",["steno21"]),"FOS":UW("eucast-clsi"),
"MIN":("W","More than 95% susceptible in surveys. Pair it with a second agent.",["ed26","mojica22","steno21"]),"DOX":("N","Intrinsically resistant, unlike minocycline.",["benac19"]),"CIP":UW("source")}
gpx={k:v for k,v in GP.items() if k in NEW}
B2=("N","Cannot bind PBP2a.",["pbp2a19","m-staph"])
X["sau-mrsa"]={**gpx,"PEN":B2,"AMP":B2,"CLX":("N","Defines the bug. PBP2a does not bind it.",["m-staph","pbp2a19"]),"AMC":("N","Clavulanate blocks penicillinase, but amoxicillin cannot bind PBP2a.",["m-staph","pbp2a19"]),"CFZ":B2,"CAZ":B2,"CSL":B2,
"CPT":("T","Binds PBP2a with high affinity. Susceptibility varies by region.",["pbp2a19","m-ceph"]),"IPM":("N","Cannot bind PBP2a.",["m-carb"]),"IMR":("N","Cannot bind PBP2a, and relebactam does not change that.",["m-carb"]),"FPE":("N","Cannot bind PBP2a, and enmetazobactam does not change that.",["m-ceph"]),"FPZ":("N","Cannot bind PBP2a, and zidebactam does not change that.",["m-ceph"],["source"]),
"GEN":("P","May read susceptible, but it enters lung secretions poorly and is used only as an add-on.",["m-ag","m-staph"]),"FOS":UW("source"),"MIN":("T","Often active in community strains. Use on a susceptible report.",["m-staph","m-tet"]),"DOX":("T","Often active in community strains. Use on a susceptible report.",["m-staph","m-tet"]),
"CIP":("P","Hospital MRSA is usually resistant.",["m-fq"]),"TEC":("W","Binds D-Ala-D-Ala. Listed with a weaker grade than vancomycin or linezolid.",["isccm24:R3.12"]),"CLI":("T","Needs a susceptible report and a negative D-test.",["m-cli"]),"AZM":("P","MRSA is often resistant to macrolides.",["m-mac"]),"NIT":NITB}
EC=P.EC;E5=P.E5
X["efm-vana"]={**gpx,"PEN":E5,"AMP":("N","Low-affinity PBP5 shuts it out.",["ent12"]),"CLX":("N","Enterococci are intrinsically resistant to antistaphylococcal penicillins.",["vre23"]),"AMC":("N","The fault is the target, so clavulanate does not help.",["ent12"]),"CFZ":EC,"CAZ":EC,"CSL":EC,"CPT":EC,"IPM":("N","E. faecium is resistant to carbapenems.",["m-carb"]),"IMR":("N","E. faecium is resistant to carbapenems.",["m-carb"]),"FPE":EC,"FPZ":EC,
"GEN":("N","Works only for synergy with a cell-wall drug, and vanA leaves none.",["ent12","m-ag"]),"FOS":UW("source"),"MIN":UW("source"),"DOX":UW("source"),"CIP":("P","Quinolone resistance is common in E. faecium.",["ent12"]),"TEC":("N","vanA defeats teicoplanin too. Only vanB spares it.",["ent12"]),"CLI":("N","Enterococci are resistant.",["m-cli"]),"AZM":("N","Most enterococci are resistant.",["m-mac"]),"NIT":("P","May clear cystitis. It does nothing in the blood.",["m-nit"])}
for b,d in X.items():
    miss=set(NEW)-set(d); extra=set(d)-set(NEW)
    assert not miss and not extra,(b,miss,extra)
