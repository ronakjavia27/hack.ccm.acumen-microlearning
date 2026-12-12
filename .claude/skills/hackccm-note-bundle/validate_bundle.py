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
    ('spec', '654bf4736824ecd003f1eaf688f976b1dcfccb053b38a670ad52d2af11584bec', (
        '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'
        '/wJiSxpd'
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
    ('validate', '6fbb8ed2ccbb3fc20dc10c509c7ff7da52209ea3e822eb78c9776615f602ca6c', (
        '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'
        'rdgrSDt0Asm8e4mPHdXp8H/8CEUW'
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
