#!/usr/bin/env python3
"""GENERATED FILE - do not edit. Built by scripts/build_skill_validator.py from the hack.CCM repo.

Validates a note bundle (topic.md + items.json) with EXACTLY the code the ingester runs (dialect 1).
Pure standard library; runs in Claude's code sandbox, on Windows, anywhere with Python 3.8+.

    python validate_bundle.py topic.md items.json          # exit 0 = accepted, 1 = rejected
    python validate_bundle.py topic.md items.json --json   # machine-readable report
    python validate_bundle.py --init my-new-slug           # the two correct first lines for a NEW note
    python validate_bundle.py --explain E-EVIDENCE         # what a code means
    python validate_bundle.py --codes                      # every code with its meaning
    python validate_bundle.py --vocab                      # known systems and their subtopics
    python validate_bundle.py --hashes                     # sha256 of each embedded module (drift check)
"""
import base64
import hashlib
import json
import sys
import types
import zlib

DIALECT = 1
_MODULES = [
    ('spec', '5d66ee61c545b2afaa1427b675b5c23bb8f0e6b1f0bdc5a7f219364b713d9a9d', (
        'eNqtWXtz27gR/1+fApXbiX2nl1+5nOZyHVpiYt3JkqLHOdckJ0MkJCEmCYYArejSzPTT9IP1k3R3QYqUEs90pvEfJg0usO/f'
        '7sLVanWgjKgv0sgPBPMlD4Rn2GmbiQeRbJmnIm14ZGoskKE0jEc+E0miEvjiCyYjpiLB4oB7gh1r4wdyASvB9qRRqUzXgj3w'
        'QPrcqKTGYp5oAc9ERL5IREJnGaDx1twwfS+D4IlmKxGJhBvhF1sZDwImw1glhi0TFbI1bK9VtGI8kwpOiFZCozjiI/dMsCWx'
        'ljIQDXadhjyqJ4L7fAEqgkYmAZo285Wnm4Ph1J1fzQbdvjufjNxOI/QblWq1Wql0e07f7UzZc3ZauXadrjueT52X8Gd17YWZ'
        'wYDsiNX/zx8mfREZabaVWa87d/qja+fKRb5VvvB8sVyt39+HUfwh0eZh83H759n5xeXTH579WGX0c8QixQKl7utgsHuwwnGr'
        'qWrstBk05Qkd2XcHcNqzyqQ/ezkfu/CeVP94w+t/tuo/vsue9XefzmpPzz//tVr51f19j6pEcmpJ2Fd+jpg0ImT3YqvbzKv/'
        '51//Zh/od0y/FxRLD6ioimogsmEiWqrEE35lAmbuDQdzEPURvq3axQ8o2tS9GfWdqTsBquPqw2m1xqoPZ9WTStd94cz603lO'
        'gNaDD+CdKf+oIhVuGwziUUFIA2swEk9sfPgkWcC1lsvt3BBJI96yjTRriDYh6iBkyHS6MCqWHlgXw5udXjC1pOj94RnEnNRG'
        'Rit7NPBMtWDcS0MRzT2ViOZud+O9VtFJjWnVps2T3ycgMQtTbdgC9rD7SG1sTh0/KI8v0oCDyHqrwbaafY+btIADstwBXpPZ'
        '1XQ46nUo7diaa2aUPUvzJeioAsg21mS+8O5JYxbxEI6XyNFTIdoCchO0VRHJdCsjX20wmSClDBt1IJfd19OxM7fSWtu/pDwN'
        '0AEdnvhSmbWCtJIeOGPivHDnA+fGLdz5x9uPrVb97cfTZfPt2/Z3f39b/ennf2LIPWuhX79FFmn5pyC7eCqNjEUGXblxXs/J'
        'PvOr323cnF222HfstHV2QR97qNLu40Wr+NgbZDtvh+Mufjy9bNFqFq+4dF7pOOPuvDOcDTBjj08va+xp6+TrCUIu8MBaEEX0'
        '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'
        'TTv6'
    )),
    ('parse', 'cbe6cd59179d0b950ed2c2d8c02536e32d55a89f77ad5e75a774ac1f0e819dae', (
        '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'
    )),
    ('render', '3c0b5c7450fc248fcf5c2130e5995c6bfecd037d502eec0b0f739eebc1f1fd2c', (
        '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'
        'I2AmeaM1Z8u4ahU0qpY0EIX/AcKyIX4='
    )),
    ('plain', 'bf0d114adc83f8e86c0bbf3acd315538baec957bc66d88ae243d5057721771ad', (
        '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'
    )),
    ('validate', '6bdfe244739c832a77bb13e36df6c88b89e1191f890becce26ce44f094aaf54d', (
        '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'
    )),
]
_VOCAB = json.loads('{"Cardiology": ["Acute Coronary Syndromes", "Cardiogenic Shock", "Acute Heart Failure", "Chronic Heart Failure", "Cardiac Arrest & Post-Cardiac Arrest Care", "Cardiac Arrhythmias", "Valvular Heart Disease", "Pericardial Diseases", "Pulmonary Hypertension", "Mechanical Circulatory Support", "Adult Congenital Heart Disease", "Hypertensive Emergencies", "Aortic Diseases", "Infective Endocarditis", "Cardiac Imaging", "Hemodynamic Monitoring"], "Endocrinology": ["Diabetic Emergencies", "Thyroid Emergencies", "Adrenal Disorders", "Pituitary Disorders", "Calcium Disorders", "Bone & Mineral Disorders"], "Gastroenterology": ["Gastrointestinal Bleeding", "Acute Pancreatitis", "Inflammatory Bowel Disease", "Gastrointestinal Infections", "Mesenteric Ischemia", "Intestinal Failure", "Gastrointestinal Perforation", "Acute Abdomen", "Motility Disorders", "Endoscopy in Critical Care", "Short Bowel Syndrome"], "Hematology": ["Coagulation Disorders", "Thrombosis", "Bleeding Disorders", "Massive Transfusion", "Platelet Disorders", "Hemolytic Disorders", "Bone Marrow Failure", "Thrombotic Microangiopathies", "Hematologic Malignancies", "Anticoagulation", "Blood Product Transfusion"], "Hepatology": ["Acute Liver Failure", "Acute-on-Chronic Liver Failure", "Cirrhosis", "Liver Transplantation", "Alcohol-Associated Liver Disease", "Viral Hepatitis", "Autoimmune Liver Disease"], "Immunology": ["Primary Immunodeficiency", "Secondary Immunodeficiency", "Cytokine Storm Syndromes", "Hemophagocytic Syndromes", "Immunomodulatory Therapies", "Transplant Immunology", "Allergy & Anaphylaxis", "Immune Reconstitution Syndromes"], "Infectious Diseases": ["Antimicrobial Stewardship", "Community-Acquired Infections", "Healthcare-Associated Infections", "Multidrug-Resistant Organisms", "Fungal Infections", "Viral Infections", "Tropical Diseases", "Opportunistic Infections", "Device-Related Infections", "Bone & Joint Infections", "Skin & Soft Tissue Infections", "CNS Infections", "Endocarditis", "Vaccination in Critical Illness"], "Multisystem": ["Multiple Organ Dysfunction Syndrome", "Extracorporeal Organ Support", "Critical Illness Recovery", "ICU Rehabilitation", "Frailty", "Palliative Care", "End-of-Life Care", "ICU Ethics", "ICU Quality Improvement", "Sedation, Analgesia & Delirium", "Temperature Management", "ICU Ultrasound", "Hemodynamic Monitoring"], "Nephrology": ["Acute Kidney Injury", "Chronic Kidney Disease", "Renal Replacement Therapy", "Electrolyte Disorders", "Acid–Base Disorders", "Glomerular Diseases", "Tubulointerstitial Diseases", "Hypertensive Kidney Disease", "Kidney Transplantation", "Cardiorenal Syndrome", "Hepatorenal Syndrome", "Contrast-Induced Kidney Injury"], "Neurology": ["Acute Ischemic Stroke", "Intracerebral Hemorrhage", "Subarachnoid Hemorrhage", "Cerebral Venous Thrombosis", "Status Epilepticus", "Neurocritical Care Monitoring", "Neuromuscular Disorders", "CNS Infections", "Autoimmune Neurology", "Neurovascular Disorders", "Disorders of Consciousness", "Brain Death", "Delirium & ICU Cognitive Dysfunction", "Raised Intracranial Pressure", "Spine & Spinal Cord Emergencies"], "Nutrition": ["Nutrition Assessment", "Enteral Nutrition", "Parenteral Nutrition", "Protein Therapy", "Micronutrients", "Refeeding Syndrome", "Obesity", "Malnutrition", "Metabolic Monitoring", "Specialized Nutrition", "Feeding Access"], "Obstetrics And Gynecology": ["Hypertensive Disorders of Pregnancy", "Obstetric Hemorrhage", "Maternal Sepsis", "Obstetric Critical Care", "Cardiac Disease in Pregnancy", "Respiratory Failure in Pregnancy", "Neurologic Emergencies in Pregnancy", "Venous Thromboembolism in Pregnancy", "Peripartum Cardiomyopathy", "Amniotic Fluid Embolism", "Acute Fatty Liver of Pregnancy", "HELLP Syndrome", "Gynecologic Emergencies"], "Oncology": ["Oncologic Emergencies", "Solid Organ Malignancies", "Immunotherapy Toxicities", "Targeted Therapy Toxicities", "Radiation Complications", "Stem Cell Transplant", "ICU Care of Cancer Patients"], "Other": ["Point-of-Care Ultrasound", "Apheresis", "Procedural Medicine", "Pharmacology", "Sedation & Analgesia", "Quality & Safety", "Clinical Scores", "Biomarkers", "Artificial Intelligence", "Digital Health", "Simulation", "Medical Education"], "Pulmonology": ["Acute Respiratory Failure", "ARDS", "Mechanical Ventilation", "Noninvasive Respiratory Support", "COPD", "Asthma", "Pulmonary Embolism", "Pleural Diseases", "Pneumonia", "Interstitial Lung Disease", "Pulmonary Hypertension", "Airway Emergencies", "Bronchoscopy", "Weaning & Liberation from Ventilation", "ECMO"], "Rheumatology": ["Vasculitis", "Connective Tissue Diseases", "Inflammatory Arthritis", "Crystal Arthropathies", "Myositis", "Systemic Autoimmune Diseases", "Catastrophic Rheumatologic Emergencies", "Rheumatologic Pulmonary Disease"], "Sepsis": ["Sepsis Definitions", "Septic Shock", "Source Control", "Vasopressors & Hemodynamic Support", "Fluids & Resuscitation", "Biomarkers", "Adjunctive Therapies", "Sepsis Bundles", "Precision Medicine in Sepsis", "Pediatric Sepsis"], "Surgery": ["Perioperative Critical Care", "Emergency General Surgery", "Damage Control Surgery", "Abdominal Compartment Syndrome", "Surgical Infections", "Postoperative Complications", "Surgical Nutrition", "Enhanced Recovery", "Transplant Surgery", "Vascular Surgery", "Cardiothoracic Surgery", "Neurosurgery", "Surgical ICU"], "Toxicology": ["General Toxicology", "Drug Overdose", "Poisonous Plants", "Snakebite", "Scorpion Envenomation", "Marine Envenomation", "Industrial Toxins", "Alcohol Toxicity", "Toxic Alcohols", "Heavy Metals", "Pesticides", "Corrosives", "Gas Poisoning", "Recreational Drugs", "Extracorporeal Toxin Removal"], "Trauma": ["Polytrauma", "Damage Control Resuscitation", "Hemorrhage", "Traumatic Brain Injury", "Chest Trauma", "Abdominal Trauma", "Pelvic Trauma", "Spine Trauma", "Extremity Trauma", "Burns", "Crush Injury", "Trauma Imaging", "Trauma Coagulopathy"]}')


def _load():
    pkg = types.ModuleType("hcm_bundle_skill")
    pkg.__path__ = []
    sys.modules["hcm_bundle_skill"] = pkg
    for name, sha, blob in _MODULES:
        src = zlib.decompress(base64.b64decode(blob)).decode("utf-8")
        if hashlib.sha256(src.encode("utf-8")).hexdigest() != sha:
            raise SystemExit("embedded module %s is corrupted (hash mismatch); re-download validate_bundle.py" % name)
        mod = types.ModuleType("hcm_bundle_skill." + name)
        mod.__package__ = "hcm_bundle_skill"
        mod.__file__ = "<hcm_bundle_skill/%s.py>" % name
        sys.modules[mod.__name__] = mod
        setattr(pkg, name, mod)
        exec(compile(src, mod.__file__, "exec"), mod.__dict__)
    pkg.validate.VOCAB_OVERRIDE = _VOCAB
    return pkg


def _read(path):
    with open(path, "rb") as f:
        raw = f.read()
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError as ex:
        raise SystemExit("%s is not UTF-8 text (%s). Save the file as UTF-8." % (path, ex))


def main(argv):
    pkg = _load()
    spec, parse, validate = pkg.spec, pkg.parse, pkg.validate
    if "--hashes" in argv:
        for name, sha, _ in _MODULES:
            print("%-10s %s" % (name, sha))
        return 0
    if "--codes" in argv:
        for c, (sev, d) in spec.CODES.items():
            print("%-22s %s  %s" % (c, sev, d))
        return 0
    if "--explain" in argv:
        c = argv[argv.index("--explain") + 1]
        if c not in spec.CODES:
            print("unknown code %r" % c)
            return 1
        print("%s (%s): %s" % (c, "rejects the bundle" if spec.CODES[c][0] == "E" else "warning only", spec.CODES[c][1]))
        return 0
    if "--vocab" in argv:
        for s in sorted(_VOCAB):
            print("%s: %s" % (s, "; ".join(_VOCAB[s])))
        print("also allowed systems: %s" % ", ".join(spec.EXTRA_SYSTEMS))
        return 0
    if "--init" in argv:
        slug = argv[argv.index("--init") + 1]
        print(parse.make_header(slug))
        print('{"_bundle": "%s", "uid": null, "rev": 0, "dialect": %d,' % (slug, spec.DIALECT))
        return 0
    files = [a for a in argv if not a.startswith("--")]
    if len(files) != 2:
        print(__doc__)
        return 2
    rep = validate.validate_bundle(_read(files[0]), _read(files[1]), mode="chat")
    if "--json" in argv:
        print(json.dumps(rep.as_dict(), ensure_ascii=False, indent=1))
    else:
        print(rep.render())
        st = rep.stats
        print("topic: %s words, %s sections | cards %s, mcqs %s, pearls %s" % (
            st.get("words"), st.get("sections"), st.get("cards"), st.get("mcqs"), st.get("pearls")))
        print("RESULT: %s" % ("OK - ready to drop in the DROP folder" if rep.ok else "REJECTED (%d error(s)) - fix and run again" % len(rep.errors)))
    return 0 if rep.ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
