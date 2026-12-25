import json,os; HERE=os.path.dirname(os.path.abspath(__file__)); DATA=os.path.dirname(HERE)+'/'
CHK="2026-12-22"
SRC={
"idsa26":("IDSA 2026 guidance, resistant Gram-negative infections","https://www.idsociety.org/practice-guideline/amr-guidance/"),
"ed26":("Editorial on the IDSA 2026 changes, Infect Dis Rep 2026","https://doi.org/10.3390/idr18060127"),
"idsa22":("IDSA 2022 guidance (DTR definition, stable points)","https://pmc.ncbi.nlm.nih.gov/articles/PMC9890506"),
"isccm26":("ISCCM 2026 guideline, CRE, CRAB and CRPA","https://doi.org/10.5005/jp-journals-10071-25216"),
"isccm24":("ISCCM 2024 antibiotic guideline (portal library copy)",""),
"merino":("MERINO trial, JAMA 2018","https://doi.org/10.1001/jama.2018.12163"),
"ct-cza26":("Ceftolozane-tazobactam against ceftazidime-avibactam, meta-analysis, Clin Infect Dis 2026","https://doi.org/10.1093/cid/ciag194"),
"boyd22":("OXA-48-like enzymes, Antimicrob Agents Chemother 2022","https://pmc.ncbi.nlm.nih.gov/articles/PMC9380527"),
"pitout19":("OXA-48-like carbapenemases, Clin Microbiol Rev 2019","https://pmc.ncbi.nlm.nih.gov/articles/PMC6860007"),
"inhib20":("β-lactamase inhibitor review 2020","https://pmc.ncbi.nlm.nih.gov/articles/PMC7731173"),
"yahav20":("New β-lactam and inhibitor combinations, Clin Microbiol Rev 2020","https://pmc.ncbi.nlm.nih.gov/articles/PMC7667665"),
"doi16":("16S rRNA methylases review 2016","https://pmc.ncbi.nlm.nih.gov/articles/PMC4878400"),
"arma19":("Amikacin-resistant K. pneumoniae in India (117 isolates, 2015)","https://pmc.ncbi.nlm.nih.gov/articles/PMC6943864"),
"amar25":("133 A. baumannii isolates, Puducherry, Curr Microbiol 2025","https://doi.org/10.1007/s00284-025-04097-1"),
"sfeir19":("mCIM and eCIM, J Clin Microbiol 2019","https://pmc.ncbi.nlm.nih.gov/articles/PMC6498035"),
"poirel17":("Polymyxin review, Clin Microbiol Rev 2017","https://pmc.ncbi.nlm.nih.gov/articles/PMC5355641"),
"dean03":("Tigecycline efflux in P. aeruginosa, Antimicrob Agents Chemother 2003","https://journals.asm.org/doi/full/10.1128/aac.47.3.972-978.2003"),
"kohler96":("Co-trimoxazole efflux in P. aeruginosa, Antimicrob Agents Chemother 1996","https://journals.asm.org/doi/10.1128/aac.40.10.2288"),
"pa23":("P. aeruginosa resistance review, Antibiotics 2023","https://mdpi.com/2079-6382/12/11/1621"),
"mojica22":("S. maltophilia update, JAC-AMR 2022","https://academic.oup.com/jacamr/article/4/3/dlac040/6580717"),
"steno21":("S. maltophilia review 2021","https://pmc.ncbi.nlm.nih.gov/articles/PMC8532924"),
"clsi-tab":("CLSI M100 intrinsic resistance table, as reproduced by Microbe Online","https://microbeonline.com/lists-bacterial-pathogens-intrinsic-antibiotic-resistance/"),
"benac19":("Belgian National Antibiogram Committee 2019, adapted from EUCAST","https://sbimc-bvikm.be/uploads/file/files/Natural-and-exceptional-resistance-in-bacterial-pathogens.pdf"),
"m-pen":("Merck Manual, penicillins","https://www.merckmanuals.com/professional/infectious-diseases/bacteria-and-antibacterial-medications/penicillins"),
"m-ceph":("Merck Manual, cephalosporins","https://www.merckmanuals.com/professional/infectious-diseases/bacteria-and-antibacterial-medications/cephalosporins"),
"m-carb":("Merck Manual, carbapenems","https://www.merckmanuals.com/professional/infectious-diseases/bacteria-and-antibacterial-medications/carbapenems"),
"m-poly":("Merck Manual, polymyxins","https://www.merckmanuals.com/professional/infectious-diseases/bacteria-and-antibacterial-medications/polypeptide-antibiotics-bacitracin-colistin-polymyxin-b"),
"m-ag":("Merck Manual, aminoglycosides","https://www.merckmanuals.com/professional/infectious-diseases/bacteria-and-antibacterial-medications/aminoglycosides"),
"m-dap":("Merck Manual, daptomycin","https://www.merckmanuals.com/professional/infectious-diseases/bacteria-and-antibacterial-medications/daptomycin"),
"m-ent":("Merck Manual, enterococcal infections","https://www.merckmanuals.com/professional/infectious-diseases/gram-positive-cocci/enterococcal-infections"),
"xacduro":("Sulbactam-durlobactam US label","https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=c0167aec-a89d-4e96-afe5-2ccf3e89fe72"),
"tygacil":("Tigecycline US label","https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=2ccdb48e-c14a-4eeb-348c-4920ccfd7465"),
"pbp2a19":("MRSA and newer agents, Antimicrob Agents Chemother 2019","https://pmc.ncbi.nlm.nih.gov/articles/PMC6879266"),
"vre23":("Vancomycin-resistant enterococci, Clin Microbiol Rev 2023","https://pmc.ncbi.nlm.nih.gov/articles/PMC10283489"),
"ent12":("Resistance in enterococci, Virulence 2012","https://pmc.ncbi.nlm.nih.gov/articles/PMC3485979"),
"icmr-press":("ICMR 2025 figures, via The South First","https://thesouthfirst.com/health/several-antibiotics-fail-against-common-infections-as-drug-resistance-spreads-icmr-report-finds/"),
}
D=[("ampicillin-sulbactam","Ampicillin-sulbactam","β-lactam + inhibitor","PBP","Access"),
("piperacillin-tazobactam","Piperacillin-tazobactam","β-lactam + inhibitor","PBP","Watch"),
("ceftriaxone","Ceftriaxone","cephalosporin","PBP","Watch"),
("cefepime","Cefepime","cephalosporin","PBP","Watch"),
("ertapenem","Ertapenem","carbapenem","PBP","Watch"),
("meropenem","Meropenem","carbapenem","PBP","Watch"),
("ceftazidime-avibactam","Ceftazidime-avibactam","β-lactam + inhibitor","PBP","Reserve"),
("aztreonam-avibactam","Aztreonam-avibactam","β-lactam + inhibitor","PBP","Reserve"),
("ceftolozane-tazobactam","Ceftolozane-tazobactam","β-lactam + inhibitor","PBP","Reserve"),
("cefiderocol","Cefiderocol","siderophore cephalosporin","PBP","Reserve"),
("sulbactam-durlobactam","Sulbactam-durlobactam","β-lactam + inhibitor","PBP",None),
("meropenem-vaborbactam","Meropenem-vaborbactam","β-lactam + inhibitor","PBP","Reserve"),
("amikacin","Amikacin","aminoglycoside","ribosome-30s","Access"),
("polymyxin-b","Polymyxin B","polymyxin","lipid-a","Reserve"),
("tigecycline","Tigecycline","glycylcycline","ribosome-30s",None),
("levofloxacin","Levofloxacin","fluoroquinolone","dna-gyrase","Watch"),
("co-trimoxazole","Co-trimoxazole","folate inhibitor","folate",None),
("vancomycin","Vancomycin","glycopeptide","d-ala-d-ala",None),
("linezolid","Linezolid","oxazolidinone","ribosome-50s","Reserve"),
("daptomycin","Daptomycin","lipopeptide","cell-membrane","Reserve")]
K=[d[0] for d in D]
SH=dict(zip("AS PTZ CRO FEP ETP MEM CZA AZA CT FDC SUD MVB AMK PMB TGC LVX SXT VAN LZD DAP".split(),K))
V=dict(F="first",W="works",T="test",P="trap",N="none",U="ungraded")
GPN={ # Gram-negative cards
"VAN":("N","Too large to cross the Gram-negative outer membrane.",["benac19"]),
"LZD":("N","Gram-negatives are intrinsically resistant.",["benac19"]),
"DAP":("N","Gram-negatives are intrinsically resistant.",["benac19"])}
SUDN=("N","Sulbactam kills Acinetobacter. This drug is built and licensed for that bug alone.",["xacduro"])
TGB=("P","Tissue levels are good but serum levels are too low for a bloodstream infection.",["idsa26:Q3.7"])
TGL=("P","In VAP it cured fewer patients (47.9% against 70.1%) with more deaths.",["tygacil"])
CARDS=[]
def card(**k): CARDS.append(k)
card(id="eco-esbl",organism="Escherichia coli",short="E. coli, ESBL",group="enterobacterales",resistance=["esbl-ctx-m"],site="blood",sites=["blood","urine"],scene="bloodstream, ICU patient",
mech="CTX-M enzymes break penicillins, cephalosporins and aztreonam. Carbapenems survive.",
lab=("Ceftriaxone MIC of 4 µg/mL or more.",["idsa26:section 1"]),
india=("18.4% of E. coli tested susceptible to cefotaxime in 2025.",["icmr-press"]),
ifun=None,
q=("At what ceftriaxone MIC is ESBL production presumed in E. coli?",["1 µg/mL","2 µg/mL","4 µg/mL","8 µg/mL"],2,["idsa26:section 1"]),
home="A susceptible piperacillin-tazobactam report does not make it safe in ESBL bacteraemia.",
c={"AS":("P","Sulbactam does not reliably block ESBL, whatever the report says.",["m-pen"]),
"PTZ":("P","In MERINO, 30-day deaths were 12.3% against 3.7% with meropenem.",["merino","idsa26:Q1.3"]),
"CRO":("N","Broken down by ESBL.",["idsa26:section 1"]),
"FEP":("P","Avoid it even when the MIC reads susceptible.",["idsa26:section 1"]),
"ETP":("W","Stable to ESBL. Meropenem is preferred in critical illness or low albumin.",["idsa26:Q1.3"]),
"MEM":("F","Stable to ESBL, and preferred over ertapenem in the critically ill.",["idsa26:Q1.3"]),
"CZA":("W","Active, but kept for carbapenem-resistant bugs.",["idsa26:Q1.7"]),
"AZA":("W","Active, but kept for carbapenem-resistant bugs.",["idsa26:Q1.7"]),
"CT":("W","Active, but kept for resistant Pseudomonas.",["idsa26:Q1.7","m-ceph"]),
"FDC":("W","Active, but kept for carbapenem-resistant bugs.",["idsa26:Q1.7"]),
"SUD":SUDN,
"MVB":("W","Meropenem alone does the job. The inhibitor adds nothing here.",["idsa26:Q1.7"]),
"AMK":("T","ESBL does not touch it. Use on a susceptible report.",["idsa26:section 1"]),
"PMB":("U","",[]),"TGC":TGB,
"LVX":("T","ESBL does not touch it. Suits oral step-down once the patient is stable and the bug is susceptible.",["idsa26:Q1.3"]),
"SXT":("T","ESBL does not touch it. Suits oral step-down once the patient is stable and the bug is susceptible.",["idsa26:Q1.3"]),**GPN},
o=[("PTZ","urine","W","Only in complicated UTI, when the patient is not critically ill and has no bacteraemia.",["idsa26:section 1"])])
card(id="kpn-oxa48",organism="Klebsiella pneumoniae",short="K. pneumoniae, OXA-48-like",group="enterobacterales",resistance=["oxa-48-like","esbl-ctx-m"],site="blood",sites=["blood","abdomen"],scene="bloodstream",
mech="OXA-48-like enzymes break carbapenems slowly and resist the older inhibitors. An ESBL usually travels with them and takes out the cephalosporins.",
lab=("mCIM positive, eCIM negative. The meropenem MIC can still read low.",["sfeir19","boyd22"]),
india=("OXA-48-like enzymes account for 24 to 34% of carbapenem-resistant isolates.",["isccm26"]),
ifun=("Cefiderocol or aztreonam-avibactam.",["idsa26:Q3.6"]),
q=("Which inhibitor blocks OXA-48?",["Avibactam","Relebactam","Tazobactam","Vaborbactam"],0,["inhib20","ed26"]),
home="In OXA-48, a susceptible meropenem or meropenem-vaborbactam report is not a green light.",
c={"AS":("N","OXA-48 breaks ampicillin, and sulbactam does not block it.",["pitout19","m-pen"]),
"PTZ":("N","High-level resistance is the rule, with an MIC above 64 mg/L.",["boyd22"]),
"CRO":("N","Broken down by the ESBL that travels with OXA-48.",["boyd22"]),
"FEP":("N","Broken down by the ESBL that travels with OXA-48.",["boyd22"]),
"ETP":("P","OXA-48 breaks it slowly, so the MIC can look better than the drug performs.",["boyd22","pitout19"]),
"MEM":("P","The MIC can read susceptible, yet cure on a carbapenem alone ranged from 0 to 66%.",["boyd22"]),
"CZA":("F","Avibactam blocks OXA-48. This is the preferred drug.",["idsa26:Q3.6"]),
"AZA":("W","Active. The alternative to ceftazidime-avibactam.",["idsa26:Q3.6"]),
"CT":("N","Tazobactam does not block OXA-48.",["inhib20"]),
"FDC":("W","Stable to OXA-48. The alternative to ceftazidime-avibactam.",["idsa26:Q3.6"]),
"SUD":SUDN,
"MVB":("P","Vaborbactam blocks OXA-48 poorly. Avoid it even when it tests susceptible.",["idsa26:Q3.6","ed26"]),
"AMK":("T","OXA-48 does not touch it, but 16S rRNA methylases can. Use on a susceptible report.",["boyd22","doi16"]),
"PMB":("T","Often active in the lab. ISCCM strongly favours a non-polymyxin regimen.",["boyd22","isccm26"]),
"TGC":TGB,
"LVX":("T","OXA-48 does not touch it. Use on a susceptible report.",["idsa26:section 3"]),
"SXT":("T","OXA-48 does not touch it. Use on a susceptible report.",["idsa26:section 3"]),**GPN},
o=[("TGC","abdomen","W","Tissue levels are good there.",["idsa26:Q3.6","tygacil"])])
card(id="kpn-ndm",organism="Klebsiella pneumoniae",short="K. pneumoniae, NDM",group="enterobacterales",resistance=["mbl-ndm"],site="blood",sites=["blood","abdomen"],scene="bloodstream",
mech="NDM is a metallo-β-lactamase. It uses zinc to break every traditional β-lactam except aztreonam.",
lab=("mCIM positive, eCIM positive.",["sfeir19"]),
india=("NDM accounts for 32.5 to 56% of carbapenem-resistant isolates.",["isccm26"]),
ifun=("Ceftazidime-avibactam plus aztreonam, given together.",["idsa26:Q3.5"]),
q=("Which feature of NDM lets it escape avibactam?",["Loss of the OmpK36 porin","Serine-based active site","Zinc-dependent active site","Altered PBP3 target"],2,["inhib20"]),
home="Ask the lab which carbapenemase it is before you choose the β-lactam.",
c={"AS":("N","Broken down by NDM, and sulbactam does not block it.",["idsa26:Q3.5"]),
"PTZ":("N","Broken down by NDM, and tazobactam does not block it.",["idsa26:Q3.5"]),
"CRO":("N","Broken down by NDM.",["idsa26:Q3.5"]),"FEP":("N","Broken down by NDM.",["idsa26:Q3.5"]),
"ETP":("N","Broken down by NDM.",["idsa26:Q3.5"]),"MEM":("N","Broken down by NDM.",["idsa26:Q3.5"]),
"CZA":("N","Avibactam does not block NDM, so ceftazidime is broken down. It needs aztreonam beside it.",["idsa26:Q3.5","inhib20"]),
"AZA":("F","NDM cannot break aztreonam. Avibactam shields it from the ESBL and AmpC that travel with NDM.",["idsa26:Q3.5"]),
"CT":("N","Broken down by NDM, and tazobactam does not block it.",["idsa26:Q3.5","inhib20"]),
"FDC":("F","Named with aztreonam-avibactam as preferred.",["idsa26:Q3.5"]),
"SUD":("N","Durlobactam does not block NDM, and the drug is licensed for Acinetobacter alone.",["xacduro"]),
"MVB":("N","Vaborbactam does not block NDM.",["inhib20","m-carb"]),
"AMK":("T","NDM does not touch it, but 16S rRNA methylases such as ArmA often travel with NDM and block all common aminoglycosides.",["arma19","doi16"]),
"PMB":("T","Often active in the lab. ISCCM strongly favours a non-polymyxin regimen.",["isccm26"]),
"TGC":TGB,
"LVX":("T","NDM does not touch it. Use on a susceptible report.",["idsa26:section 3"]),
"SXT":("T","NDM does not touch it. Use on a susceptible report.",["idsa26:section 3"]),**GPN},
o=[("TGC","abdomen","W","Tissue levels are good there.",["idsa26:Q3.5","tygacil"])])
card(id="kpn-kpc",organism="Klebsiella pneumoniae",short="K. pneumoniae, KPC",group="enterobacterales",resistance=["kpc"],site="blood",sites=["blood","abdomen"],scene="bloodstream",
mech="KPC is a serine carbapenemase. The newer inhibitors block it, and that rescues the β-lactam.",
lab=("mCIM positive, eCIM negative. A gene test separates KPC from OXA-48-like.",["sfeir19"]),
india=("NDM and OXA-48-like are the two commonest carbapenemases in India, ahead of KPC.",["boyd22"]),
ifun=("Aztreonam-avibactam or cefiderocol.",["idsa26:Q3.4"]),
q=("KPC belongs to which Ambler class?",["Class A","Class B","Class C","Class D"],0,["inhib20"]),
home="For KPC choose meropenem-vaborbactam or ceftazidime-avibactam, and recheck susceptibility if the patient relapses.",
c={"AS":("N","KPC breaks ampicillin, and sulbactam does not block it.",["m-pen"]),
"PTZ":("N","KPC breaks piperacillin, and tazobactam does not block it.",["m-pen"]),
"CRO":("N","Broken down by KPC.",["idsa26:Q3.4","inhib20"]),"FEP":("N","Broken down by KPC.",["idsa26:Q3.4","inhib20"]),
"ETP":("N","Broken down by KPC.",["idsa26:Q3.4","inhib20"]),"MEM":("N","Broken down by KPC. It needs vaborbactam.",["idsa26:Q3.4","inhib20"]),
"CZA":("F","Avibactam blocks KPC. Resistance emerges in about 10% on treatment.",["idsa26:Q3.4"]),
"AZA":("W","Active. The alternative to the preferred drugs.",["idsa26:Q3.4"]),
"CT":("N","Tazobactam does not block KPC.",["inhib20"]),
"FDC":("W","Active. The alternative to the preferred drugs.",["idsa26:Q3.4"]),
"SUD":SUDN,
"MVB":("F","Vaborbactam was built to block KPC. Resistance emerges in under 3% on treatment.",["idsa26:Q3.4","inhib20"]),
"AMK":("T","KPC does not touch it. Use on a susceptible report.",["idsa26:section 3"]),
"PMB":("T","Often active in the lab. ISCCM strongly favours a non-polymyxin regimen.",["isccm26"]),
"TGC":TGB,
"LVX":("T","KPC does not touch it. Use on a susceptible report.",["idsa26:section 3"]),
"SXT":("T","KPC does not touch it. Use on a susceptible report.",["idsa26:section 3"]),**GPN},
o=[("TGC","abdomen","W","Tissue levels are good there.",["idsa26:Q3.4","tygacil"])])
card(id="ecl-ampc",organism="Enterobacter cloacae complex",short="E. cloacae complex, AmpC",group="enterobacterales",resistance=["ampc-inducible"],site="blood",sites=["blood"],scene="bloodstream",
mech="AmpC sits on the chromosome and switches on when certain β-lactams are present. A susceptible report on day 1 can turn resistant during treatment.",
lab=("The species name is the clue. Suspect AmpC even when ceftriaxone reads susceptible.",["idsa26:Q2.1"]),
india=None,ifun=None,
q=("Which drug strongly induces AmpC yet stays stable to it?",["Cefepime","Ceftriaxone","Imipenem","Piperacillin-tazobactam"],2,["idsa26:section 2"]),
home="Four organisms carry the moderate risk: E. cloacae complex, K. aerogenes, C. freundii and Hafnia alvei.",
c={"AS":("N","Broken down even at resting AmpC levels.",["idsa26:Q2.1"]),
"PTZ":("P","Not suggested for invasive infection, even if susceptible.",["idsa26:section 2"]),
"CRO":("P","Resistance emerges in roughly 20% of infections on treatment.",["idsa26:section 2"]),
"FEP":("F","A weak inducer that AmpC breaks down poorly.",["idsa26:section 2"]),
"ETP":("W","Stable to AmpC. Keep it for cefepime failure or a co-produced ESBL.",["idsa26:section 2"]),
"MEM":("W","Stable to AmpC. Keep it for cefepime failure or a co-produced ESBL.",["idsa26:section 2"]),
"CZA":("W","Avibactam blocks AmpC. Kept for carbapenem-resistant bugs.",["idsa26:section 2"]),
"AZA":("W","Avibactam blocks AmpC. Kept for carbapenem-resistant bugs.",["idsa26:section 2"]),
"CT":("P","Not suggested for AmpC producers.",["idsa26:section 2"]),
"FDC":("W","Stable to AmpC. Kept for carbapenem-resistant bugs.",["idsa26:section 2"]),
"SUD":SUDN,
"MVB":("W","Active, but meropenem alone is already stable to AmpC.",["idsa26:section 2"]),
"AMK":("T","Neither induces AmpC nor is broken down by it. Use on a susceptible report.",["idsa26:section 2"]),
"PMB":("U","",[]),"TGC":TGB,
"LVX":("T","Neither induces AmpC nor is broken down by it. Use on a susceptible report.",["idsa26:section 2"]),
"SXT":("T","Neither induces AmpC nor is broken down by it. Use on a susceptible report.",["idsa26:section 2"]),**GPN},o=[])
card(id="sma-wt",organism="Serratia marcescens",short="Serratia marcescens",group="enterobacterales",resistance=["polymyxin-intrinsic"],site="blood",sites=["blood"],scene="bloodstream",
mech="Serratia is born resistant to polymyxins. Its AmpC rarely matters in practice.",
lab=("Resistant to colistin and polymyxin B, while ceftriaxone reads susceptible.",["poirel17","idsa26:Q2.1"]),
india=None,ifun=None,
q=("Why does polymyxin B fail against Serratia?",["Modified lipid A","Porin loss","Drug hydrolysis","AcrAB-TolC efflux"],0,["poirel17"]),
home="Proteus, Providencia, Morganella, Serratia and Burkholderia are intrinsically polymyxin-resistant.",
c={"AS":("N","Intrinsically resistant.",["clsi-tab"]),
"PTZ":("T","Serratia is a low-risk AmpC species, so a susceptible report can be trusted.",["idsa26:Q2.2"]),
"CRO":("T","Clinically significant AmpC production occurs in under 5%, so a susceptible report can be trusted.",["idsa26:Q2.1"]),
"FEP":("W","Stable to low-level AmpC.",["idsa26:section 2"]),
"ETP":("W","Active, but broader than needed.",["idsa26:section 2"]),
"MEM":("W","Active, but broader than needed.",["idsa26:section 2"]),
"CZA":("U","",[]),"AZA":("U","",[]),"CT":("U","",[]),"FDC":("U","",[]),"SUD":SUDN,"MVB":("U","",[]),
"AMK":("T","Use on a susceptible report.",["idsa26:Q2.2"]),
"PMB":("N","Lipid A carries a permanent positive charge that repels the drug.",["poirel17","m-poly"]),
"TGC":TGB,
"LVX":("T","Use on a susceptible report.",["idsa26:Q2.2"]),
"SXT":("T","Use on a susceptible report.",["idsa26:Q2.2"]),**GPN},o=[])
PAN=("N","Intrinsically resistant.",["clsi-tab"])
card(id="pae-wt",organism="Pseudomonas aeruginosa",short="P. aeruginosa, susceptible",group="non-fermenters",resistance=["wild-type"],site="lung",sites=["lung"],scene="ventilator-associated pneumonia",
mech="Efflux pumps, a tight outer membrane and its own AmpC keep many common drugs out before any resistance is acquired.",
lab=("Susceptible to piperacillin-tazobactam, ceftazidime, cefepime and meropenem.",["idsa22:DTR definition"]),
india=None,ifun=None,
q=("Which pump makes P. aeruginosa intrinsically resistant to tigecycline?",["AcrAB-TolC","MexAB-OprM","MexCD-OprJ","MexXY-OprM"],3,["dean03"]),
home="Ertapenem and ceftriaxone miss Pseudomonas, even the susceptible kind.",
c={"AS":PAN,"PTZ":("F","Active, and preferred over a carbapenem when both test susceptible.",["idsa22:P. aeruginosa Q1"]),
"CRO":("N","Intrinsically resistant. Ceftazidime is the third-generation cephalosporin that covers it.",["clsi-tab","m-ceph"]),
"FEP":("F","Active, and preferred over a carbapenem when both test susceptible.",["idsa22:P. aeruginosa Q1"]),
"ETP":("N","The carbapenem that misses Pseudomonas.",["clsi-tab","m-carb"]),
"MEM":("W","Active, but kept for bugs that need a carbapenem.",["idsa22:P. aeruginosa Q1"]),
"CZA":("W","Active, but kept for resistant Pseudomonas.",["idsa22:P. aeruginosa Q1","ed26"]),
"AZA":("U","",[]),
"CT":("W","Active, but kept for resistant Pseudomonas.",["idsa22:P. aeruginosa Q1","ed26"]),
"FDC":("W","Active, but kept for resistant Pseudomonas.",["idsa22:P. aeruginosa Q1","m-ceph"]),
"SUD":SUDN,
"MVB":("W","Vaborbactam adds nothing against Pseudomonas, so meropenem alone does the same job.",["yahav20"]),
"AMK":("P","Can test susceptible, but it enters lung secretions poorly. Never the only drug for pneumonia.",["m-ag"]),
"PMB":("U","",[]),
"TGC":("N","Pumped out by MexXY-OprM.",["dean03","clsi-tab"]),
"LVX":("T","Active when susceptible. Resistance comes from pumps and target mutations.",["pa23"]),
"SXT":("N","Pumped out by MexAB-OprM.",["kohler96","clsi-tab"]),**GPN},o=[])
card(id="pae-dtr",organism="Pseudomonas aeruginosa",short="P. aeruginosa, DTR",group="non-fermenters",resistance=["dtr","ampc-derepressed","oprd-loss","efflux-mex"],site="lung",sites=["lung"],scene="ventilator-associated pneumonia",
mech="AmpC overproduction, loss of the OprD porin and efflux pumps add up until every first-line drug fails.",
lab=("Non-susceptible to piperacillin-tazobactam, ceftazidime, cefepime, aztreonam, meropenem, imipenem, ciprofloxacin and levofloxacin.",["idsa22:DTR definition"]),
india=None,
ifun=("Ceftazidime-avibactam or cefiderocol, on a susceptible report.",["ed26"]),
q=("Loss of which outer membrane protein drives imipenem resistance in P. aeruginosa?",["OmpK36","OprD","OprJ","OprM"],1,["pa23"]),
home="Ceftolozane-tazobactam leads in DTR Pseudomonas pneumonia, unless the bug carries a metallo-β-lactamase.",
c={"AS":PAN,"PTZ":("N","Resistant by the definition of DTR.",["idsa22:DTR definition"]),
"CRO":PAN,"FEP":("N","Resistant by the definition of DTR.",["idsa22:DTR definition"]),
"ETP":("N","The carbapenem that misses Pseudomonas.",["clsi-tab","m-carb"]),
"MEM":("N","Resistant by the definition of DTR.",["idsa22:DTR definition"]),
"CZA":("W","Active when susceptible. In pneumonia, clinical cure was higher with ceftolozane-tazobactam.",["ed26","ct-cza26"]),
"AZA":("P","Aztreonam is already lost in DTR, and avibactam restores it in only some isolates.",["ed26","idsa22:DTR definition","lt22"]),
"CT":("F","Stable to Pseudomonas AmpC and unaffected by OprD loss. Favoured in pneumonia.",["ed26","ct-cza26"]),
"FDC":("W","Enters through iron transport. The choice when a metallo-β-lactamase is present.",["ed26","pa23"]),
"SUD":SUDN,
"MVB":("N","Vaborbactam adds nothing against Pseudomonas, so it fails with meropenem.",["yahav20"]),
"AMK":("P","Can test susceptible, but it enters lung secretions poorly. Never the only drug for pneumonia.",["m-ag"]),
"PMB":("T","A last resort beside a β-lactam. ISCCM favours a non-polymyxin regimen.",["idsa22:DTR section","isccm26"]),
"TGC":("N","Pumped out by MexXY-OprM.",["dean03","clsi-tab"]),
"LVX":("N","Resistant by the definition of DTR.",["idsa22:DTR definition"]),
"SXT":("N","Pumped out by MexAB-OprM.",["kohler96","clsi-tab"]),**GPN},o=[])
ACN=("N","OXA-23 and the bug's own cephalosporinase defeat it.",["amar25"])
card(id="aba-oxa23",organism="Acinetobacter baumannii",short="A. baumannii, OXA-23 (CRAB)",group="non-fermenters",resistance=["oxa-23"],site="lung",sites=["lung"],scene="ventilator-associated pneumonia",
mech="OXA-23 breaks carbapenems. Sulbactam kills Acinetobacter directly, and durlobactam protects it.",
lab=("Meropenem and imipenem both resistant. OXA-23 was found in 91.7% of 133 Indian isolates.",["amar25"]),
india=("91.1% of A. baumannii were carbapenem-resistant in 2025. ISCCM strongly recommends a sulbactam-based regimen.",["icmr-press","isccm26"]),
ifun=("High-dose ampicillin-sulbactam plus polymyxin B or minocycline.",["ed26","isccm26"]),
q=("What does sulbactam bind to kill Acinetobacter?",["PBP1 and PBP3","PBP2a","Lipid A","The 30S ribosome"],0,["xacduro"]),
home="In CRAB, sulbactam is the antibiotic and not just the inhibitor.",
c={"AS":("W","The sulbactam does the killing. Give high doses with a second agent.",["ed26","isccm26"]),
"PTZ":ACN,"CRO":ACN,"FEP":ACN,
"ETP":("N","Acinetobacter is intrinsically resistant to ertapenem.",["clsi-tab"]),
"MEM":("N","Broken down by OXA-23. It is given only as the partner of sulbactam-durlobactam.",["ed26","amar25"]),
"CZA":("N","Avibactam does not block OXA-23.",["inhib20","yahav20"]),
"AZA":("N","Avibactam does not block OXA-23, and Acinetobacter is intrinsically resistant to aztreonam.",["inhib20","clsi-tab"]),
"CT":("N","Tazobactam does not block OXA-23.",["yahav20"]),
"FDC":("W","Active. An alternative within a combination.",["ed26"]),
"SUD":("F","Given with imipenem or meropenem. Cure was 61.9% against 39.7% with colistin, with less kidney injury.",["ed26","isccm26"]),
"MVB":("N","Vaborbactam does not block OXA-23.",["inhib20","yahav20"]),
"AMK":("P","Resistance genes are common, and it enters lung secretions poorly even when susceptible.",["amar25","m-ag"]),
"PMB":("W","Active, as the second agent beside sulbactam.",["ed26","isccm26"]),
"TGC":TGL,
"LVX":("U","",[]),"SXT":("U","",[]),**GPN},o=[])
card(id="stm-wt",organism="Stenotrophomonas maltophilia",short="S. maltophilia",group="non-fermenters",resistance=["l1-mbl","l2-serine"],site="lung",sites=["lung"],scene="ventilator-associated pneumonia",
mech="Two chromosomal enzymes, L1 and L2, take out carbapenems and most other β-lactams from birth.",
lab=("A non-fermenter that resists meropenem but reads susceptible to co-trimoxazole.",["mojica22","clsi-tab"]),
india=None,
ifun=("Co-trimoxazole with levofloxacin or minocycline.",["ed26"]),
q=("Which enzyme lets S. maltophilia destroy meropenem?",["L1","L2","OXA-23","SmQnr"],0,["mojica22","steno21"]),
home="Meropenem never covers Stenotrophomonas. Think of it when a non-fermenter grows on a carbapenem.",
c={"AS":("N","Broken down by L1 and L2.",["mojica22"]),"PTZ":("N","Broken down by L1 and L2.",["mojica22"]),
"CRO":("N","Broken down by L1 and L2.",["mojica22"]),"FEP":("N","Broken down by L1 and L2.",["mojica22"]),
"ETP":("N","Broken down by L1.",["mojica22","m-carb"]),"MEM":("N","Broken down by L1, a zinc enzyme.",["mojica22","m-carb"]),
"CZA":("N","Avibactam blocks L2 but not L1, and L1 breaks ceftazidime.",["mojica22","steno21"]),
"AZA":("W","L1 cannot break aztreonam, and avibactam blocks L2. Pair it with a second agent.",["ed26","mojica22"]),
"CT":("N","Tazobactam does not block L1.",["mojica22","inhib20"]),
"FDC":("F","Stable to L1 and L2, and enters through iron transport.",["ed26","mojica22"]),
"SUD":SUDN,
"MVB":("N","Vaborbactam does not block L1.",["mojica22","m-carb"]),
"AMK":("N","Intrinsic enzymes and pumps defeat aminoglycosides.",["mojica22","clsi-tab"]),
"PMB":("P","Lab results vary widely and the test is unreliable.",["steno21"]),
"TGC":TGL,
"LVX":("W","Active when susceptible. Resistance emerges on single-drug treatment, so pair it.",["ed26","mojica22"]),
"SXT":("W","The long-standing drug. Now an alternative, usually in combination.",["ed26","mojica22"]),**GPN},o=[])
P2=("N","Cannot bind PBP2a.",["pbp2a19","m-ceph"]); P2C=("N","Cannot bind PBP2a.",["pbp2a19","m-carb"])
card(id="sau-mrsa",organism="Staphylococcus aureus",short="MRSA",group="gram-positive",resistance=["pbp2a-meca"],site="lung",sites=["lung","blood"],scene="ventilator-associated pneumonia",
mech="mecA makes PBP2a, a target that ordinary β-lactams cannot bind.",
lab=("Oxacillin-resistant, with mecA or PBP2a detected.",["pbp2a19"]),
india=("56.8% of S. aureus in tertiary hospitals was MRSA in 2025.",["icmr-press"]),
ifun=None,
q=("What lets ceftaroline work where ceftriaxone fails?",["Binding to D-Ala-D-Ala","High affinity for PBP2a","Inhibition of MurA","Stability to penicillinase"],1,["pbp2a19"]),
home="Daptomycin is an option for MRSA in blood and never for MRSA in lung.",
c={"AS":("N","Sulbactam blocks penicillinase, but ampicillin cannot bind PBP2a.",["m-pen","pbp2a19"]),
"PTZ":("N","Cannot bind PBP2a.",["pbp2a19"]),"CRO":P2,"FEP":P2,"ETP":P2C,"MEM":P2C,
"CZA":("N","Cannot bind PBP2a, and ceftazidime is weak against staphylococci in any case.",["m-ceph"]),
"AZA":("N","Aztreonam has no Gram-positive activity.",["benac19"]),
"CT":P2,"FDC":("N","Has no Gram-positive activity.",["m-ceph"]),
"SUD":SUDN,"MVB":("N","Cannot bind PBP2a, and vaborbactam does not change that.",["pbp2a19","m-carb"]),
"AMK":("U","",[]),
"PMB":("N","Needs lipid A, which Gram-positives do not have.",["m-poly","benac19"]),
"TGC":("P","Tests susceptible, but in VAP it cured fewer patients (47.9% against 70.1%) with more deaths.",["tygacil"]),
"LVX":("U","",[]),"SXT":("U","",[]),
"VAN":("F","Binds D-Ala-D-Ala, so PBP2a does not matter.",["isccm24:R3.12"]),
"LZD":("F","Works at the ribosome. Preferred with renal failure or vancomycin intolerance.",["isccm24:R3.12"]),
"DAP":("P","Tests susceptible, but lung surfactant binds and inactivates it.",["m-dap"])},
o=[("DAP","blood","W","There is no surfactant in blood.",["m-dap"])])
EC=("N","E. faecium is intrinsically resistant to cephalosporins.",["ent12","vre23"])
E5=("N","Low-affinity PBP5 shuts it out.",["ent12","vre23"])
card(id="efm-vana",organism="Enterococcus faecium",short="E. faecium, vanA (VRE)",group="gram-positive",resistance=["vana-d-ala-d-lac","pbp5"],site="blood",sites=["blood"],scene="bloodstream",
mech="vanA rebuilds the vancomycin target as D-Ala-D-Lac, and PBP5 already shuts out the β-lactams.",
lab=("Vancomycin, teicoplanin and ampicillin resistant. With vanB, teicoplanin stays susceptible.",["ent12","vre23"]),
india=("20% of enterococci were vancomycin-resistant in 2025.",["icmr-press"]),
ifun=None,
q=("What does vanA place at the end of the cell-wall precursor?",["D-Ala-D-Ala","D-Ala-D-Glu","D-Ala-D-Lac","D-Ala-D-Ser"],2,["ent12"]),
home="For VRE in blood, choose between linezolid and high-dose daptomycin.",
c={"AS":("N","Low-affinity PBP5 shuts out ampicillin, and sulbactam does not help.",["ent12"]),
"PTZ":E5,"CRO":EC,"FEP":EC,
"ETP":("N","E. faecium is resistant to carbapenems.",["m-carb"]),"MEM":("N","E. faecium is resistant to carbapenems.",["m-carb"]),
"CZA":EC,"AZA":("N","Aztreonam has no Gram-positive activity.",["benac19"]),"CT":EC,
"FDC":("N","Has no Gram-positive activity.",["m-ceph"]),"SUD":SUDN,
"MVB":("N","E. faecium is resistant to carbapenems, and vaborbactam does not change that.",["m-carb"]),
"AMK":("N","Low-level aminoglycoside resistance is built into enterococci, so it cannot treat them alone.",["clsi-tab","vre23"]),
"PMB":("N","Needs lipid A, which Gram-positives do not have.",["m-poly","benac19"]),
"TGC":("P","Active in the lab, but serum levels are low and deaths are higher when it is used alone.",["vre23"]),
"LVX":("P","Quinolone resistance is common in E. faecium.",["ent12"]),
"SXT":("P","Can read susceptible, but enterococci take up ready-made folate and survive.",["ent12","m-ent"]),
"VAN":("N","Binds D-Ala-D-Lac about 1,000 times less tightly.",["ent12"]),
"LZD":("F","Works at the ribosome, untouched by vanA. The approved agent for VRE bacteraemia.",["vre23","m-ent"]),
"DAP":("F","Acts on the membrane, untouched by vanA. Needs high dosing and a susceptible report.",["vre23","m-ent"])},o=[])

# ---- IDSA 2026 full text (DOI 10.1093/cid/ciag481), checked 23 Dec 2026. No verdict changes.
SRC["horca25"]=("How do I manage difficult-to-treat Pseudomonas aeruginosa infections? Clin Microbiol Infect 2025","https://doi.org/10.1016/j.cmi.2025.08.018")
SRC["awmf26"]=("Antibiotic treatment of severe infections with multiresistant bacteria, AWMF guideline, Dtsch Arztebl Int 2026","https://doi.org/10.3238/arztebl.m2026.0154")
SRC["lt22"]=("Aztreonam with new inhibitors against MBL-producing Enterobacterales and P. aeruginosa, J Antimicrob Chemother 2022","https://doi.org/10.1093/jac/dkac360")
SRC["idsa26"]=("IDSA 2026 guidance on resistant Gram-negative infections, Clin Infect Dis 2026","https://doi.org/10.1093/cid/ciag481")
_by={c['id']:c for c in CARDS}
def _s(b,k,src,why=None):
    v,w,_=_by[b]['c'][k]; _by[b]['c'][k]=(v,why or w,src)
G=lambda q:["idsa26:"+q]
# 1 ESBL
_s('eco-esbl','FEP',G('Q1.5')); _s('eco-esbl','PTZ',["merino"]+G('Q1.4'))
_by['eco-esbl']['o']=[(k,st,v,w,G('Q1.4') if k=='PTZ' and st=='urine' else s) for k,st,v,w,s in _by['eco-esbl']['o']]
# 2 to 4 CRE
_s('kpn-oxa48','MVB',G('Q3.6'))
for b in('kpn-oxa48','kpn-ndm','kpn-kpc'):
    for k in('LVX','SXT'): _s(b,k,G('Q3.2'))
_by['kpn-oxa48']['q']=_by['kpn-oxa48']['q'][:3]+(["idsa26:Q3.6","inhib20"],) if isinstance(_by['kpn-oxa48']['q'],tuple) else _by['kpn-oxa48']['q']
# 5 AmpC
for k,q in dict(PTZ='Q2.5',CRO='Q2.4',FEP='Q2.3',ETP='Q2.2',MEM='Q2.2',CZA='Q2.6',AZA='Q2.6',CT='Q2.6',FDC='Q2.6',MVB='Q2.6',AMK='Q2.7',LVX='Q2.7',SXT='Q2.7').items(): _s('ecl-ampc',k,G(q))
_by['ecl-ampc']['q']=_by['ecl-ampc']['q'][:3]+(G('Q2.2'),)
# 6 Serratia
for k in('FEP','ETP','MEM'): _s('sma-wt',k,G('Q2.2'))
# 7 Pseudomonas, susceptible
for k in('PTZ','FEP','MEM','CZA','CT','FDC'): _s('pae-wt',k,G('Q4.1'))
AMKP="The Pseudomonas breakpoint is for urine alone, and the drug enters lung secretions poorly. Never the only drug for pneumonia."
_s('pae-wt','AMK',["m-ag"]+G('Table 2'),AMKP)
_by['pae-wt']['lab']=(_by['pae-wt']['lab'][0],G('Q4.1'))
# 8 DTR
for k in('PTZ','FEP','MEM','LVX'): _s('pae-dtr',k,G('section 4'))
_s('pae-dtr','CZA',G('Q4.3')+["ct-cza26"],"A preferred agent when susceptible, but in pneumonia clinical cure was higher with ceftolozane-tazobactam.")
_s('pae-dtr','CT',G('Q4.3')+["ct-cza26"]); _s('pae-dtr','AZA',G('section 4')+G('Q4.4')+["lt22"])
_s('pae-dtr','FDC',G('Q4.3')+G('Q4.4'),"The alternative outside the urine. The first choice when a metallo-β-lactamase is present.")
_s('pae-dtr','AMK',["m-ag"]+G('Table 2'),AMKP)
_s('pae-dtr','PMB',G('Q4.6')+["isccm26"],"A last resort beside a β-lactam, when no β-lactam is active and tobramycin is out.")
_by['pae-dtr']['lab']=(_by['pae-dtr']['lab'][0],G('section 4'))
_by['pae-dtr']['ifun']=("Ceftazidime-avibactam or imipenem-relebactam, then cefiderocol, on a susceptible report.",G('Q4.3'))
# 9 CRAB
_s('aba-oxa23','SUD',G('Q5.1')+["isccm26"]); _s('aba-oxa23','AS',G('Q5.2')+["isccm26"])
_s('aba-oxa23','FDC',G('Q5.3'),"An alternative within a combination, when sulbactam-durlobactam is resisted or not at hand.")
_s('aba-oxa23','PMB',G('Q5.5')+["isccm26"],"Active, as the second agent beside sulbactam. It reaches the lung poorly, so never alone.")
_s('aba-oxa23','MEM',G('Q5.1')+["amar25"])
_by['aba-oxa23']['ifun']=(_by['aba-oxa23']['ifun'][0],G('Q5.2')+["isccm26"])
# 10 Stenotrophomonas
_s('stm-wt','FDC',G('Q6.1')+["mojica22"]); _s('stm-wt','AZA',G('Q6.2')+["mojica22"]); _s('stm-wt','LVX',G('Q6.3')+["mojica22"],"Active when susceptible. Resistance emerges in about 20% on treatment, so pair it.")
_s('stm-wt','SXT',G('Q6.5')+["mojica22"],"The long-standing drug. It stops growth without killing, so it is now an alternative within a combination.")
_by['stm-wt']['ifun']=(_by['stm-wt']['ifun'][0],G('Q6.3')+G('Q6.5'))
# ---- ICMR 2025 annual report, highlights read first hand, 23 Dec 2026
SRC["icmr25"]=("ICMR AMR surveillance network, annual report 2025","https://www.icmr.gov.in/icmrobject/uploads/Report/1795081223_amrsnannualreport2025_c.pdf")
I25=["icmr25:highlights"]
_by['eco-esbl']['india']=(_by['eco-esbl']['india'][0],I25)
_by['aba-oxa23']['india']=(_by['aba-oxa23']['india'][0],I25+["isccm26"])
_by['sau-mrsa']['india']=(_by['sau-mrsa']['india'][0],I25)
_by['efm-vana']['india']=("33% of E. faecium were vancomycin-resistant in 2025, against 4.4% of E. faecalis.",I25)
_by['stm-wt']['india']=("In 2025, 87% of isolates were susceptible to levofloxacin and 85.6% to minocycline.",I25)

# ---- CLSI M100 Ed34 (2024) Appendix B, read as pictures from the user's PDF, 23 Dec 2026
import sys; sys.path.insert(0,HERE)
SRC["clsi34"]=("CLSI M100, 34th edition (2024), Appendix B, intrinsic resistance",None)
def _swap(v,at): 
    r=[]
    for x in v:
        if x.split(':')[0] in("clsi-tab","benac19"):
            if "clsi34:"+at not in r: r.append("clsi34:"+at)
        else: r.append(x)
    return r
_A=dict(sma={"AS":"Table B1","VAN":"B1 note 2","LZD":"B1 note 2","DAP":"B1 note 2"})
for _b in CARDS:
    p=_b['id'].split('-')[0]; c=_b['c']
    for k,t in list(c.items()):
        ids={x.split(':')[0] for x in t[2]}
        if not ids&{"clsi-tab","benac19"} or t[0]!="N": continue
        if p in("eco","kpn","ecl","sma"): at="Table B1, note 2" if k in("VAN","LZD","DAP") else "Table B1"
        elif p in("pae","aba","stm"): at="Table B2, note" if k in("VAN","LZD","DAP") else "Table B2"
        elif p=="sau": at="Table B3, note 1"
        elif p=="efm": at="Table B4" if k=="AMK" else "Table B4, note"
        c[k]=t[:2]+(_swap(t[2],at),)+tuple(t[3:])
_c=_by['efm-vana']['c']; _t=_c["SXT"]; _c["SXT"]=_t[:2]+(["clsi34:Table B4"]+[x for x in _t[2]],)+tuple(_t[3:])
_l=_by['stm-wt']['lab']; _by['stm-wt']['lab']=(_l[0],_swap(_l[1],"Table B2"))+tuple(_l[2:])

# ---- Rulings of 23 Dec 2026 ("All as suggested"), and the ICMR 2025 report read from the user's PDF
_src_new=json.load(open(os.path.dirname(HERE)+'/sources-new.json'))
for _k in ("m-acin","m-fq","m-staph","m-sxt"): SRC[_k]=(_src_new[_k]["title"],_src_new[_k]["url"] or "")
def _set(b,k,v,why,s): _by[b]['c'][k]=(v,why,s)
PMB2="Active, but toxic and needless when a β-lactam works."
_set('eco-esbl','PMB',"P",PMB2,["m-poly"])
_set('ecl-ampc','PMB',"P",PMB2,["m-poly"])
_set('pae-wt','PMB',"P",PMB2,["m-poly","idsa26:Q4.6"])
# "No lab report can call it susceptible": ICMR 2025 footnotes give polymyxins as intermediate only
PMB6="No lab report can call it susceptible, and ISCCM strongly favours a non-polymyxin regimen."
for _b in ('kpn-oxa48','kpn-ndm','kpn-kpc'): _set(_b,'PMB',"P",PMB6,["isccm26","icmr25:Table 2.3"])
_set('pae-dtr','PMB',"P","No lab report can call it susceptible. A last resort beside a β-lactam, when no β-lactam is active and tobramycin is out.",["idsa26:Q4.6","isccm26","icmr25:Table 3.1"])
_set('pae-wt','AZA',"P","No breakpoint exists for Pseudomonas, so a report means little. Plain aztreonam does the job.",["idsa26:Q4.4","idsa26:Q4.1"])
_set('aba-oxa23','LVX',"P","Listed only for strains that are not multidrug-resistant.",["m-acin","idsa26:section 5"])
_set('sau-mrsa','AMK',"P","Enters lung secretions poorly, and is only an add-on in staphylococcal infection.",["m-ag"])
_set('sau-mrsa','LVX',"P","Hospital MRSA is usually resistant.",["m-fq"])
_set('sau-mrsa','SXT',"T","Often active in community strains. Use on a susceptible report.",["m-staph","m-sxt"])
# Ruling 8: tigecycline stays a trap in the lung, with what IDSA allows said in the reason
TGCR="In VAP it cured fewer patients with more deaths. IDSA lists high-dose use when no β-lactam works."
for _b in ('kpn-oxa48','kpn-ndm','kpn-kpc'): _by[_b]['o']=list(_by[_b]['o'])+[("TGC","lung","P",TGCR,["tygacil","idsa26:Q3.7"])]
# ICMR 2025, checked against the report itself
def _india(b,text,src): _by[b]['india']=(text,src)
_india('eco-esbl',_by['eco-esbl']['india'][0],["icmr25:Table 2.1"])
_india('aba-oxa23',"Only 12.8% of A. baumannii were susceptible to meropenem in 2025. ISCCM strongly recommends a sulbactam-based regimen.",["icmr25:Table 3.4","isccm26"])
_india('sau-mrsa',_by['sau-mrsa']['india'][0],["icmr25:page 166"])
_india('efm-vana',_by['efm-vana']['india'][0],["icmr25:page 187"])
_india('stm-wt',_by['stm-wt']['india'][0],["icmr25:Table 3.7"])
_india('pae-wt',"In 2025, 67.9% of P. aeruginosa were susceptible to meropenem, and 52.5% of ICU isolates.",["icmr25:Table 3.1"])
_india('pae-dtr',"In 2025, ceftazidime-avibactam was active against 57.2% of all P. aeruginosa tested, and 44.2% from ICUs.",["icmr25:Table 3.1"])
# ---- Owner's ruling of 24 Dec 2026: in MRSA bacteraemia daptomycin and vancomycin are both first choice
SRC["mrsa11"]=("IDSA guideline on MRSA infections, Clin Infect Dis 2011","https://doi.org/10.1093/cid/ciq146")
_by['sau-mrsa']['o']=[("DAP","blood","F","A preferred drug for MRSA bacteraemia, as is vancomycin. There is no surfactant in blood.",["mrsa11","m-dap"]),
    ("VAN","blood","F","A preferred drug for MRSA bacteraemia, as is daptomycin.",["mrsa11"])]
SRC["brown21"]=("UK guidelines on treating MRSA, JAC Antimicrob Resist 2021","https://doi.org/10.1093/jacamr/dlaa114")
_by['sau-mrsa']['o']+=[("LZD","blood","W","The alternative when vancomycin cannot be used.",["brown21"]),
    ("SXT","blood","P","Not among the drugs listed for a bloodstream infection with this bug.",["brown21"]),
    ("TGC","blood","P","Serum levels are too low for bacteraemia.",["m-tgc"])]
