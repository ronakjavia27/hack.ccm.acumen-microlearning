import os; HERE=os.path.dirname(os.path.abspath(__file__)); DATA=os.path.dirname(HERE)+'/'
import sys; sys.path.insert(0,HERE)
import data as P   # pilot data
CODES="PEN AMP CLX AMC AS PTZ CFZ CRO CAZ CSL FEP CPT ETP IPM MEM ATM CZA AZA CT FDC SUD MVB IMR FPE FPZ AMK GEN PMB CST FOS TGC MIN DOX CIP LVX VAN TEC LZD DAP CLI SXT AZM MTZ NIT".split()
M="https://www.merckmanuals.com/professional/infectious-diseases/"
B=M+"bacteria-and-antibacterial-medications/"
SRC2={
"m-nit":("Merck Manual, nitrofurantoin",B+"nitrofurantoin"),"m-mtz":("Merck Manual, metronidazole",B+"metronidazole-and-tinidazole?ruleredirectid=747autoredirectid%3D24175"),
"m-sxt":("Merck Manual, co-trimoxazole",B+"trimethoprim-and-sulfamethoxazole"),"m-fq":("Merck Manual, fluoroquinolones",B+"fluoroquinolones"),
"m-mac":("Merck Manual, macrolides",B+"macrolides"),"m-cli":("Merck Manual, clindamycin",B+"clindamycin"),"m-van":("Merck Manual, vancomycin",B+"vancomycin"),
"m-tet":("Merck Manual, tetracyclines",M+"bacteria-and-antibacterial-drugs/tetracyclines"),"m-tgc":("Merck Manual, tigecycline","https://merckmanuals.com/en-pr/professional/infectious-diseases/bacteria-and-antibacterial-drugs/tigecycline"),
"m-fos":("Merck Manual, fosfomycin","https://merckmanuals.com/en-pr/professional/infectious-diseases/bacteria-and-antibacterial-drugs/fosfomycin"),
"m-atm":("Merck Manual, monobactams",B+"monobactams"),"m-over":("Merck Manual, overview of antibacterials",B+"overview-of-antibacterial-medications"),
"m-staph":("Merck Manual, staphylococcal infections",M+"gram-positive-cocci/staphylococcal-infections"),"m-spn":("Merck Manual, pneumococcal infections",M+"gram-positive-cocci/pneumococcal-infections"),
"m-strep":("Merck Manual, streptococcal infections",M+"gram-positive-cocci/streptococcal-infections"),"m-list":("Merck Manual, listeriosis",M+"gram-positive-bacilli/listeriosis"),
"m-noc":("Merck Manual, nocardiosis",M+"gram-positive-bacilli/nocardiosis?ruleredirectid=747"),"m-scrub":("Merck Manual, scrub typhus",M+"rickettsiae-and-related-organisms/scrub-typhus"),
"m-lepto":("Merck Manual, leptospirosis","https://www.merckmanuals.com/en-ca/professional/infectious-diseases/spirochetes/leptospirosis"),"m-mel":("Merck Manual, melioidosis",M+"gram-negative-bacilli/melioidosis"),
"m-typh":("Merck Manual, typhoid fever",M+"gram-negative-bacilli/typhoid-fever"),"m-leg":("Merck Manual, Legionella",M+"gram-negative-bacilli/legionella-infections"),
"m-anaer":("Merck Manual, mixed anaerobic infections",M+"anaerobic-bacteria/mixed-anaerobic-infections"),
"m-cdi":("Merck Manual, C. difficile infection","https://www.merckmanuals.com/en-ca/professional/infectious-diseases/anaerobic-bacteria/clostridioides-difficile-infection?autoredirectid=36222&mredirectid=968"),
"m-nme":("Merck Manual, meningococcal diseases",M+"gram-negative-cocci-and-coccobacilli/meningococcal-diseases"),"m-men":("Merck Manual, meningitis drug table","https://www.merckmanuals.com/professional/multimedia/table/specific-antibiotics-for-acute-bacterial-meningitis"),
"m-prot":("Merck Manual, Proteeae infections",M+"gram-negative-bacilli/proteeae-infections"),"m-acin":("Merck Manual, Acinetobacter infections",M+"gram-negative-cocci-and-coccobacilli/acinetobacter-infections"),
"m-pseud":("Merck Manual, Pseudomonas infections",M+"gram-negative-bacilli/pseudomonas-and-related-infections"),"m-ecoli":("Merck Manual, E. coli infections","https://www.merckmanuals.com/en-ca/professional/infectious-diseases/gram-negative-bacilli/escherichia-coli-infections"),
"m-cap":("Merck Manual, community-acquired pneumonia","https://www.merckmanuals.com/professional/pulmonary-disorders/pneumonia/community-acquired-pneumonia"),
"cdc-myco":("CDC, Mycoplasma pneumoniae clinical care","https://cdc.gov/mycoplasma/hcp/clinical-care/index.html"),"cdc-mel":("CDC, melioidosis clinical overview","https://cdc.gov/melioidosis/hcp/clinical-overview/index.html"),
"intrest":("INTREST trial, severe scrub typhus, N Engl J Med 2023","https://pmc.ncbi.nlm.nih.gov/articles/PMC7614458"),"sefi24":("S. Typhi in India 2021 to 2024, SEFI network","https://pmc.ncbi.nlm.nih.gov/articles/PMC12012095/"),
"snap":("SNAP trial results, UCL summary, 2026","https://www.ucl.ac.uk/news/2026/jun/global-trial-shows-safer-antibiotic-option-staph-blood-infection"),
"crbsi09":("IDSA catheter infection guideline 2009","https://www.unmc.edu/intmed/_documents/id/asp/clinicpath-management-crbsi-2009.pdf"),"cons21":("Coagulase-negative staphylococci update, Microorganisms 2021","https://pmc.ncbi.nlm.nih.gov/articles/PMC8070739"),
"bcc26":("Burkholderia cepacia complex review, Clin Infect Dis 2026","https://academic.oup.com/cid/article/82/3/411/8209803"),"csl23":("Cefoperazone-sulbactam in Acinetobacter, systematic review, Antibiotics 2023","https://pmc.ncbi.nlm.nih.gov/articles/PMC10044834/"),
"fpe25":("Cefepime-enmetazobactam resistance, systematic review, Pathogens 2025","https://www.mdpi.com/2076-0817/14/8/777"),"fpz26":("Cefepime-zidebactam India launch, The Print, Dec 2026","https://theprint.in/health/india-gets-first-new-antibiotic-class-in-4-decades-as-wockhardt-launches-zaynich/3127854/"),
}
SRC=dict(P.SRC); SRC.update(SRC2)
D2=[("benzylpenicillin","Benzylpenicillin","natural penicillin","PBP",None),("ampicillin","Ampicillin","aminopenicillin","PBP",None),("cloxacillin","Cloxacillin","antistaphylococcal penicillin","PBP",None),
("amoxicillin-clavulanate","Amoxicillin-clavulanate","β-lactam + inhibitor","PBP",None),("cefazolin","Cefazolin","cephalosporin","PBP",None),("ceftazidime","Ceftazidime","cephalosporin","PBP",None),
("cefoperazone-sulbactam","Cefoperazone-sulbactam","β-lactam + inhibitor","PBP",None),("ceftaroline","Ceftaroline","cephalosporin","PBP",None),("imipenem","Imipenem","carbapenem","PBP",None),("aztreonam","Aztreonam","monobactam","PBP",None),
("imipenem-relebactam","Imipenem-relebactam","β-lactam + inhibitor","PBP",None),("cefepime-enmetazobactam","Cefepime-enmetazobactam","β-lactam + inhibitor","PBP",None),("cefepime-zidebactam","Cefepime-zidebactam","β-lactam + enhancer","PBP",None),
("gentamicin","Gentamicin","aminoglycoside","ribosome-30s",None),("colistin","Colistin","polymyxin","lipid-a",None),("fosfomycin-iv","Fosfomycin (IV)","phosphonic acid","mur-a",None),("minocycline","Minocycline","tetracycline","ribosome-30s",None),
("doxycycline","Doxycycline","tetracycline","ribosome-30s",None),("ciprofloxacin","Ciprofloxacin","fluoroquinolone","dna-gyrase",None),("teicoplanin","Teicoplanin","glycopeptide","d-ala-d-ala",None),("clindamycin","Clindamycin","lincosamide","ribosome-50s",None),
("azithromycin","Azithromycin","macrolide","ribosome-50s",None),("metronidazole","Metronidazole","nitroimidazole","dna-damage",None),("nitrofurantoin","Nitrofurantoin","nitrofuran","dna-damage",None)]
ID=dict(PEN="benzylpenicillin",AMP="ampicillin",CLX="cloxacillin",AMC="amoxicillin-clavulanate",CFZ="cefazolin",CAZ="ceftazidime",CSL="cefoperazone-sulbactam",CPT="ceftaroline",IPM="imipenem",ATM="aztreonam",IMR="imipenem-relebactam",FPE="cefepime-enmetazobactam",FPZ="cefepime-zidebactam",GEN="gentamicin",CST="colistin",FOS="fosfomycin-iv",MIN="minocycline",DOX="doxycycline",CIP="ciprofloxacin",TEC="teicoplanin",CLI="clindamycin",AZM="azithromycin",MTZ="metronidazole",NIT="nitrofurantoin"); ID.update(P.SH)
assert set(ID)==set(CODES) and len(CODES)==44
NEW=[c for c in CODES if c not in P.SH]
# shared cells
GN=("N","Gram-negatives are intrinsically resistant.",["benac19","clsi-tab"])
GNP=("N","Built for Gram-positives. It does not cover this bug.",["m-pen"])
MT=("N","Works only against anaerobes.",["m-mtz"])
MAC=("N","Gram-negatives keep macrolides out.",["clsi-tab"])
NITB=("P","Works only in the bladder. Blood and tissue levels are too low.",["m-nit"])
NITN=("N","Most strains are resistant, and it works only in the bladder.",["m-nit"])
TETB=("P","Serum levels are too low for a bloodstream infection.",["idsa26:Q3.7"])
FZB=("T","Active in the lab, with licensed use in complicated UTI alone.",["fpz26"],["your ruling"])
CSTC=("T","ISCCM strongly favours a non-polymyxin regimen. Polymyxin B is preferred outside the urine.",["isccm26","idsa22"])
SUDN=P.SUDN; TGB=P.TGB; TGL=P.TGL
U=("U","",[]); 
def UW(*w): return ("U","",[],list(w))
def gn(**k):  # blood, Enterobacterales
    d=dict(VAN=GN,TEC=GN,LZD=GN,DAP=GN,CLI=GN,MTZ=MT,AZM=MAC,NIT=NITB,TGC=TGB,MIN=TETB,DOX=TETB,SUD=SUDN,PEN=GNP,CLX=GNP); d.update(k); return d
def same(v,r,s,*c,w=None): 
    t=(v,r,s) if w is None else (v,r,s,w)
    return {x:t for x in c}
GP=dict(PMB=("N","Needs lipid A, which Gram-positives do not have.",["m-poly","benac19"]),CST=("N","Needs lipid A, which Gram-positives do not have.",["m-poly","benac19"]),
 ATM=("N","Has no Gram-positive activity.",["m-atm","benac19"]),AZA=("N","Aztreonam has no Gram-positive activity.",["m-atm","benac19"]),FDC=("N","Has no Gram-positive activity.",["m-ceph"]),MTZ=MT,SUD=SUDN)
