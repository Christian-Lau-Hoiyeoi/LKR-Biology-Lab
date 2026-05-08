import streamlit as st
import json
import re

st.set_page_config(page_title="CIE AS Biology 9700", page_icon="🧬", layout="wide")

# ==================== STYLING ====================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    * { font-family: 'Inter', sans-serif; }
    .main-header {
        font-size: 2.4rem; font-weight: 700; color: #1a1a2e;
        border-bottom: 3px solid #6c5ce7; padding-bottom: 0.8rem; margin-bottom: 1.5rem;
        letter-spacing: -0.5px;
    }
    .section-header {
        font-size: 1.4rem; font-weight: 600; color: #2d3436;
        border-left: 4px solid #6c5ce7; padding-left: 1rem; margin: 1.5rem 0 1rem 0;
    }
    .definition-card {
        background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
        border-radius: 12px; padding: 1.5rem; margin: 0.8rem 0;
        border: 1px solid #dee2e6;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }
    .correct-text { color: #00b894; font-weight: 600; }
    .incorrect-text { background-color: #fab1a0; color: #d63031; font-weight: 600;
                      padding: 2px 6px; border-radius: 4px; text-decoration: line-through; }
    .score-badge { font-size: 1.1rem; font-weight: 600; padding: 6px 14px; border-radius: 20px; }
    .btn-submit {
        background: linear-gradient(135deg, #6c5ce7 0%, #a29bfe 100%);
        color: white; border: none; border-radius: 8px; padding: 10px 28px;
        font-weight: 600; font-size: 1rem;
        box-shadow: 0 4px 12px rgba(108,92,231,0.3);
        transition: all 0.3s ease;
    }
    .btn-submit:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(108,92,231,0.4);
    }
    .syllabus-item {
        background: #f8f9fa; border-radius: 8px; padding: 0.8rem 1.2rem;
        margin: 0.4rem 0; border-left: 3px solid #6c5ce7;
    }
    footer { visibility: hidden; }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
    }
    [data-testid="stSidebar"] * { color: #dfe6e9 !important; }
    [data-testid="stSidebar"] .stRadio label, [data-testid="stSidebar"] .stSelectbox label {
        color: #dfe6e9 !important;
    }
    .stButton > button {
        background: linear-gradient(135deg, #6c5ce7 0%, #a29bfe 100%);
        color: white; border: none; border-radius: 8px; padding: 8px 20px;
        font-weight: 600; box-shadow: 0 4px 12px rgba(108,92,231,0.25);
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 18px rgba(108,92,231,0.4);
    }
    .model-answer-box {
        background: linear-gradient(135deg, #e8f5e9 0%, #c8e6c9 100%);
        border: 2px solid #4caf50; border-radius: 12px;
        padding: 1.2rem 1.5rem; margin-top: 1rem;
    }
    .model-answer-box h4 { color: #2e7d32; margin-top: 0; }
</style>
""", unsafe_allow_html=True)

# ==================== SIDEBAR ====================
with st.sidebar:
    st.markdown("## 🧬 CIE AS Biology 9700")
    st.markdown("### Self-Assessment Platform")
    st.markdown("---")
    module = st.radio(
        "📂 **Select Module**",
        ["📝 1. Definitions", "📋 2. Process Descriptions", "📚 3. Full Syllabus", "🖼️ 4. Diagrams & Labels"],
        label_visibility="collapsed"
    )
    st.markdown("---")
    st.caption(f"© 2025 CIE 9700 | Syllabus 2025–2027")

# ==================== DATABASE ====================

# ── DEFINITIONS (Topic 1: 25 terms) ──
DEFINITION_DB = [
    {"term": "Monomer", "definition": "A small molecule that can be bonded to other identical molecules to form a polymer."},
    {"term": "Polymer", "definition": "A large molecule made up of many repeating monomer subunits joined together."},
    {"term": "Macromolecule", "definition": "A very large molecule that contains 1000 or more atoms and has a high molecular mass."},
    {"term": "Monosaccharide", "definition": "A single sugar monomer, all of which are reducing sugars."},
    {"term": "Disaccharide", "definition": "A sugar formed from two monosaccharides joined by a glycosidic bond in a condensation reaction."},
    {"term": "Polysaccharide", "definition": "A polymer formed by many monosaccharides joined by a glycosidic bond in a condensation reaction."},
    {"term": "Glycosidic bond", "definition": "A covalent bond formed between two monosaccharides by a condensation reaction."},
    {"term": "Condensation reaction", "definition": "A reaction in which two molecules are joined together with the removal of a water molecule."},
    {"term": "Hydrolysis", "definition": "A reaction in which a molecule is broken down by the addition of a water molecule."},
    {"term": "Primary structure", "definition": "The sequence of amino acids in a polypeptide chain."},
    {"term": "Secondary structure", "definition": "The folding of a polypeptide chain into alpha-helices and beta-pleated sheets held by hydrogen bonds."},
    {"term": "Tertiary structure", "definition": "The overall 3D folding of a polypeptide chain held by ionic bonds, hydrogen bonds, disulfide bridges and hydrophobic interactions."},
    {"term": "Quaternary structure", "definition": "The arrangement of more than one polypeptide chain in a protein."},
    {"term": "Enzyme", "definition": "A biological catalyst that speeds up chemical reactions without being used up."},
    {"term": "Active site", "definition": "The region of an enzyme where the substrate binds and catalysis occurs."},
    {"term": "Competitive inhibitor", "definition": "A molecule that has a similar shape to the substrate and competes for the active site of an enzyme."},
    {"term": "Non-competitive inhibitor", "definition": "A molecule that binds to an enzyme at a site other than the active site and changes the shape of the active site."},
    {"term": "Fluid mosaic model", "definition": "A model describing the cell membrane as a phospholipid bilayer with embedded proteins that are free to move."},
    {"term": "Facilitated diffusion", "definition": "The passive movement of molecules across a membrane through channel or carrier proteins down a concentration gradient."},
    {"term": "Active transport", "definition": "The movement of molecules across a membrane against a concentration gradient using ATP."},
    {"term": "Endocytosis", "definition": "The bulk uptake of substances into a cell by the formation of vesicles from the cell surface membrane."},
    {"term": "Exocytosis", "definition": "The bulk export of substances out of a cell by the fusion of vesicles with the cell surface membrane."},
    {"term": "Semi-conservative replication", "definition": "A mechanism of DNA replication in which each daughter DNA molecule contains one original strand and one newly synthesised strand."},
    {"term": "Transcription", "definition": "The process by which a gene's DNA sequence is copied into a complementary mRNA sequence by RNA polymerase."},
    {"term": "Translation", "definition": "The process by which the sequence of codons on mRNA is used to synthesise a polypeptide chain at a ribosome."},
    {"term": "Mutation", "definition": "A change in the sequence of bases in DNA."},
    {"term": "Allele", "definition": "A variant form of a gene."},
    {"term": "Gene", "definition": "A sequence of DNA that codes for a specific polypeptide."},
    {"term": "Genotype", "definition": "The combination of alleles possessed by an organism for a particular gene."},
    {"term": "Phenotype", "definition": "The observable characteristics of an organism resulting from its genotype and the environment."},
    {"term": "Homozygous", "definition": "Having two identical alleles for a particular gene."},
    {"term": "Heterozygous", "definition": "Having two different alleles for a particular gene."},
    {"term": "Stem cell", "definition": "An undifferentiated cell that can divide repeatedly and differentiate into specialised cell types."},
    {"term": "Cell cycle", "definition": "The series of events that take place in a cell leading to its division and duplication."},
    {"term": "Mitosis", "definition": "The process of nuclear division that produces two genetically identical daughter nuclei."},
    {"term": "Chromatid", "definition": "One of the two identical copies of a replicated chromosome, joined at the centromere."},
    {"term": "Centromere", "definition": "The region of a chromosome where sister chromatids are joined and where spindle fibres attach during cell division."},
    {"term": "Spindle fibre", "definition": "A protein microtubule structure that separates chromosomes during mitosis."},
    {"term": "Tissue", "definition": "A group of similar cells working together to perform a specific function."},
    {"term": "Organ", "definition": "A structure made up of different tissues working together to perform a specific function."},
    {"term": "Organelle", "definition": "A specialised structure within a cell that performs a specific function."},
    {"term": "Prokaryote", "definition": "A unicellular organism that lacks a nucleus and membrane-bound organelles."},
    {"term": "Eukaryote", "definition": "An organism whose cells contain a nucleus and membrane-bound organelles."},
    {"term": "Diffusion", "definition": "The net movement of molecules from a region of higher concentration to a region of lower concentration down a concentration gradient."},
    {"term": "Osmosis", "definition": "The net movement of water molecules from a region of higher water potential to a region of lower water potential across a partially permeable membrane."},
    {"term": "Water potential", "definition": "The tendency of water molecules to move from one place to another; measured in kPa."},
    {"term": "ATP", "definition": "Adenosine triphosphate; the universal energy currency of cells."},
    {"term": "Codon", "definition": "A sequence of three nucleotide bases on mRNA that codes for a specific amino acid."},
    {"term": "Anticodon", "definition": "A sequence of three nucleotide bases on tRNA that is complementary to a codon on mRNA."},
    {"term": "Polypeptide", "definition": "A chain of amino acids linked by peptide bonds."},
]

# ── PROCESS QUESTIONS (Topic 2: Exam-style) ──
PROCESS_DB = [
    {
        "title": "Semi-Conservative DNA Replication",
        "question": "Describe the process of semi-conservative DNA replication. [4 marks]",
        "keywords": ["helicase", "hydrogen bonds", "template", "complementary base pairing", "DNA polymerase", "phosphodiester bonds", "semi-conservative"],
        "model_answer": """1. DNA helicase unwinds the double helix and breaks hydrogen bonds between complementary bases.
2. Each separated strand acts as a template.
3. Free DNA nucleotides align with exposed bases by complementary base pairing (A–T, C–G).
4. DNA polymerase catalyses the formation of phosphodiester bonds between adjacent nucleotides on the new strand.
5. Each new DNA molecule contains one original (parental) strand and one newly synthesised strand — hence semi-conservative replication."""
    },
    {
        "title": "Transcription",
        "question": "Describe the process of transcription in eukaryotes. [5 marks]",
        "keywords": ["RNA polymerase", "promoter", "template strand", "complementary base pairing", "pre-mRNA", "hydrogen bonds", "uracil"],
        "model_answer": """1. DNA unwinds and hydrogen bonds between bases break in the region of the gene.
2. RNA polymerase binds to the promoter region of the gene.
3. One strand of DNA acts as a template (the antisense strand).
4. Free RNA nucleotides align by complementary base pairing (A–U, C–G).
5. RNA polymerase catalyses the formation of phosphodiester bonds between adjacent RNA nucleotides, synthesising pre-mRNA.
6. In eukaryotes, the pre-mRNA undergoes splicing (introns removed, exons joined) to form mature mRNA."""
    },
    {
        "title": "Translation",
        "question": "Describe the process of translation. [5 marks]",
        "keywords": ["ribosome", "mRNA", "tRNA", "codon", "anticodon", "peptide bond", "polypeptide"],
        "model_answer": """1. mRNA attaches to a ribosome.
2. A tRNA molecule with a complementary anticodon binds to the start codon (AUG) on the mRNA.
3. A second tRNA molecule binds to the next codon.
4. A peptide bond forms between the two amino acids carried by the tRNA molecules.
5. The ribosome moves along the mRNA; the first tRNA is released.
6. The process repeats — amino acids are joined by peptide bonds, forming a polypeptide chain.
7. Translation stops when a stop codon (UAA, UAG, or UGA) is reached."""
    },
    {
        "title": "Mitosis – Prophase, Metaphase, Anaphase, Telophase",
        "question": "Describe the behaviour of chromosomes during mitosis. [6 marks]",
        "keywords": ["prophase", "condense", "centromere", "sister chromatids", "metaphase", "equator", "spindle fibres", "anaphase", "telophase", "nuclear envelope"],
        "model_answer": """Prophase:
• Chromosomes condense and become visible (each consists of two sister chromatids joined at the centromere).
• Centrosomes move to opposite poles; spindle fibres begin to form.
• The nuclear envelope breaks down.

Metaphase:
• Chromosomes align at the equator (metaphase plate) of the spindle.
• Spindle fibres attach to the centromeres of each chromosome.
• Each sister chromatid is attached to a spindle fibre from opposite poles.

Anaphase:
• The centromere divides; sister chromatids separate.
• Spindle fibres shorten, pulling chromatids (now chromosomes) to opposite poles.

Telophase:
• Chromosomes decondense.
• Nuclear envelopes reform around each set of chromosomes.
• Spindle fibres break down."""
    },
    {
        "title": "Monomers, Polymers, and Macromolecules",
        "question": "Explain what is meant by the terms monomer, polymer, and macromolecule. Using carbohydrates as an example, describe how polysaccharides are formed. [5 marks]",
        "keywords": ["monomer", "polymer", "macromolecule", "condensation", "glycosidic bond", "monosaccharide", "polysaccharide"],
        "model_answer": """• A monomer is a small molecule that can bond to other identical molecules to form a polymer.
• A polymer is a large molecule made of many repeating monomer subunits.
• A macromolecule is a very large molecule containing 1000+ atoms with high molecular mass.
• In carbohydrates, monomers are monosaccharides (e.g. glucose).
• Monosaccharides join by condensation reactions, forming glycosidic bonds.
• Many monosaccharides joined together form a polysaccharide (e.g. starch, glycogen, cellulose)."""
    },
    {
        "title": "Protein Structure",
        "question": "Describe the four levels of protein structure. [6 marks]",
        "keywords": ["primary", "secondary", "tertiary", "quaternary", "hydrogen bonds", "disulfide", "ionic", "hydrophobic"],
        "model_answer": """1. Primary structure: The sequence of amino acids in a polypeptide chain.
2. Secondary structure: Local folding into α-helices and β-pleated sheets, held by hydrogen bonds between N–H and C=O groups.
3. Tertiary structure: The overall 3D folding of a single polypeptide chain, held by hydrogen bonds, ionic bonds, disulfide bridges, and hydrophobic interactions.
4. Quaternary structure: The arrangement of two or more polypeptide chains (subunits) in a protein, e.g. haemoglobin (4 subunits)."""
    },
    {
        "title": "Enzyme Action and Inhibition",
        "question": "Explain how enzymes function as biological catalysts and describe how competitive and non-competitive inhibitors affect enzyme activity. [6 marks]",
        "keywords": ["active site", "substrate", "enzyme-substrate complex", "competitive", "non-competitive", "inhibitor"],
        "model_answer": """• Enzymes are biological catalysts that lower activation energy by providing an alternative reaction pathway.
• The substrate binds to the enzyme's active site, forming an enzyme-substrate complex.
• Competitive inhibitors: Have a shape similar to the substrate; bind to the active site, blocking substrate binding. Effect can be overcome by increasing substrate concentration.
• Non-competitive inhibitors: Bind to a site other than the active site (allosteric site); change the shape of the active site so the substrate can no longer bind. Effect cannot be overcome by increasing substrate concentration."""
    },
    {
        "title": "Cell Membrane Transport",
        "question": "Describe the fluid mosaic model of the cell membrane and explain three methods by which substances can cross the membrane. [6 marks]",
        "keywords": ["phospholipid bilayer", "fluid mosaic", "diffusion", "facilitated diffusion", "active transport", "channel", "carrier", "ATP"],
        "model_answer": """• Fluid mosaic model: Phospholipid bilayer with hydrophobic tails facing inward and hydrophilic heads facing outward; proteins are embedded and can move laterally ('fluid'); the scattered arrangement of proteins gives a 'mosaic' appearance.
• Simple diffusion: Small, non-polar molecules (e.g. O₂, CO₂) pass directly through the phospholipid bilayer down a concentration gradient; no energy or proteins required.
• Facilitated diffusion: Larger/charged molecules pass through channel or carrier proteins down a concentration gradient; no metabolic energy required.
• Active transport: Molecules move against a concentration gradient through carrier proteins using energy from ATP."""
    },
    {
        "title": "The Mitotic Cell Cycle",
        "question": "Describe the stages of the cell cycle, including what occurs during interphase. [5 marks]",
        "keywords": ["interphase", "G1", "S phase", "G2", "DNA replication", "mitosis", "cytokinesis"],
        "model_answer": """• Interphase (G1, S, G2): The cell grows and carries out normal metabolic functions.
• G1 phase: Protein synthesis and organelle duplication occur; the cell grows in size.
• S phase: DNA replication occurs — each chromosome is duplicated to form two sister chromatids.
• G2 phase: Further growth; the cell prepares for division (mitosis).
• Mitosis: Nuclear division producing two genetically identical daughter nuclei.
• Cytokinesis: Division of the cytoplasm to form two separate daughter cells."""
    },
    {
        "title": "Gas Exchange in Humans",
        "question": "Describe the process of gas exchange in the human lungs. [5 marks]",
        "keywords": ["alveoli", "capillaries", "diffusion", "concentration gradient", "oxygen", "carbon dioxide", "large surface area"],
        "model_answer": """• The alveoli provide a large surface area for gas exchange.
• Oxygen diffuses from the alveolar air space into the blood in the capillaries; carbon dioxide diffuses from the blood into the alveolar air space.
• Gases diffuse down concentration gradients.
• The alveolar wall and capillary wall are each one cell thick — short diffusion distance.
• A steep concentration gradient is maintained by continuous blood flow and ventilation."""
    },
]

# ── SYLLABUS (Topic 3) ──
SYLLABUS_DATA = {
    "1. Cell Structure": {
        "1.1 The microscope in cell studies": [
            "Use of light microscope and electron microscope",
            "Magnification and resolution",
            "Calculating magnification: I = A × M",
            "Use of eyepiece graticule and stage micrometer",
            "Differences between light and electron microscopes",
            "TEM vs SEM"
        ],
        "1.2 Cells as the basic units of living organisms": [
            "Recognise organelles in eukaryotic cells",
            "Cell surface membrane, nucleus, nucleolus, nuclear envelope",
            "Rough and smooth endoplasmic reticulum",
            "Golgi body (apparatus/complex)",
            "Mitochondria (including small circular DNA)",
            "Ribosomes (80S in cytoplasm; 70S in chloroplasts & mitochondria)",
            "Lysosomes, centrioles, microtubules, cilia, microvilli",
            "Chloroplasts (including small circular DNA)",
            "Cell wall, plasmodesmata, large permanent vacuole, tonoplast",
            "Compare plant and animal cells",
            "Prokaryotic cells: unicellular, 1–5 μm, peptidoglycan cell wall, circular DNA, 70S ribosomes",
            "Viruses: non-cellular, nucleic acid core (DNA or RNA), capsid, some have envelope"
        ]
    },
    "2. Biological Molecules": {
        "2.1 Testing for biological molecules": [
            "Benedict's test for reducing and non-reducing sugars",
            "Iodine test for starch",
            "Biuret test for proteins",
            "Emulsion test for lipids"
        ],
        "2.2 Carbohydrates and lipids": [
            "Monosaccharides, disaccharides, polysaccharides",
            "α-glucose and β-glucose isomers",
            "Formation of glycosidic bonds by condensation",
            "Starch (amylose and amylopectin), glycogen, cellulose",
            "Triglycerides: glycerol + 3 fatty acids, ester bonds",
            "Phospholipids: hydrophilic head, hydrophobic tails",
            "Structure related to function in membranes"
        ],
        "2.3 Proteins and water": [
            "Four levels of protein structure",
            "Peptide bond formation",
            "Globular vs fibrous proteins (haemoglobin vs collagen)",
            "Water: polarity, hydrogen bonding, solvent, high specific heat capacity, high latent heat of vaporisation",
            "Importance of water to living organisms"
        ]
    },
    "3. Enzymes": {
        "3.1 Mode of action of enzymes": [
            "Enzymes as biological catalysts",
            "Lock-and-key hypothesis and induced-fit model",
            "Activation energy",
            "Enzyme-substrate complex"
        ],
        "3.2 Factors affecting enzyme activity": [
            "Effect of temperature (Q10, denaturation)",
            "Effect of pH",
            "Effect of enzyme concentration",
            "Effect of substrate concentration (Vmax)",
            "Competitive vs non-competitive inhibitors"
        ]
    },
    "4. Cell Membranes & Transport": {
        "4.1 Fluid mosaic model": [
            "Phospholipid bilayer structure",
            "Roles of membrane proteins: channels, carriers, receptors, enzymes",
            "Glycoproteins and glycolipids",
            "Cholesterol in animal membranes"
        ],
        "4.2 Movement across membranes": [
            "Diffusion, facilitated diffusion, osmosis",
            "Active transport, endocytosis, exocytosis",
            "Water potential (ψ), solute potential (ψs), pressure potential (ψp)"
        ]
    },
    "5. The Mitotic Cell Cycle": {
        "5.1 Replication and division of nuclei and cells": [
            "Chromosome structure (chromatid, centromere)",
            "The cell cycle: G1, S, G2, mitosis, cytokinesis",
            "Importance of mitosis (growth, repair, asexual reproduction)",
            "Stem cells: totipotent, pluripotent, multipotent",
            "Cancer: uncontrolled mitosis"
        ],
        "5.2 Chromosome behaviour in mitosis": [
            "Prophase, metaphase, anaphase, telophase (PMAT)",
            "Spindle fibre formation and function",
            "Cytokinesis in animal cells (cleavage furrow) vs plant cells (cell plate)"
        ]
    },
    "6. Nucleic Acids & Protein Synthesis": {
        "6.1 Structure of nucleic acids": [
            "DNA: double helix, sugar-phosphate backbone, complementary base pairing",
            "RNA: single-stranded, ribose sugar, uracil replaces thymine",
            "Purines (adenine, guanine) and pyrimidines (cytosine, thymine, uracil)",
            "ATP structure and role as energy currency"
        ],
        "6.2 Protein synthesis": [
            "Semi-conservative DNA replication (helicase, DNA polymerase)",
            "Transcription (RNA polymerase, promoter, template strand)",
            "Splicing of pre-mRNA (introns removed, exons joined)",
            "Translation (mRNA, tRNA, ribosome, codon-anticodon pairing)",
            "Gene mutation: substitution, insertion, deletion; frameshift"
        ]
    },
    "7. Transport in Plants": {
        "7.1 Structure of transport tissues": [
            "Xylem vessel elements (lignin, pits)",
            "Phloem sieve tube elements and companion cells"
        ],
        "7.2 Transport mechanisms": [
            "Transpiration (cohesion-tension theory)",
            "Factors affecting transpiration rate",
            "Translocation (mass flow hypothesis)",
            "Apoplast and symplast pathways"
        ]
    },
    "8. Transport in Mammals": {
        "8.1 The circulatory system": [
            "Open vs closed circulatory systems",
            "Single vs double circulatory systems",
            "Structure of arteries, veins, capillaries",
            "Structure of the heart (chambers, valves, septum)",
            "Cardiac cycle (systole, diastole)"
        ],
        "8.2 The heart": [
            "Sinoatrial node (SAN), atrioventricular node (AVN)",
            "Purkyne tissue",
            "Control of heart rate by nervous system"
        ]
    },
    "9. Gas Exchange & Smoking": {
        "9.1 Gas exchange": [
            "Human gas exchange system (trachea, bronchi, bronchioles, alveoli)",
            "Cartilage, ciliated epithelium, goblet cells, smooth muscle",
            "Features of alveoli for efficient gas exchange"
        ],
        "9.2 Smoking": [
            "Effects of tar, nicotine, carbon monoxide",
            "COPD, lung cancer, chronic bronchitis, emphysema"
        ]
    },
    "10. Infectious Diseases": {
        "10.1 Infectious diseases": [
            "Pathogens: bacteria, viruses, fungi, protoctists",
            "Cholera, malaria, tuberculosis (TB), HIV/AIDS",
            "Transmission and control of infectious diseases",
            "Antibiotics: mode of action and resistance"
        ]
    },
    "11. Immunity": {
        "11.1 The immune system": [
            "Phagocytosis (neutrophils, macrophages)",
            "B-lymphocytes, T-lymphocytes",
            "Antibody structure and function",
            "Active vs passive immunity",
            "Natural vs artificial immunity",
            "Vaccination and herd immunity",
            "Monoclonal antibodies"
        ]
    }
}

# ── DIAGRAM IMAGES (Topic 4: Mermaid diagrams) ──
DIAGRAM_DATA = {
    "Animal Cell": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/48/Animal_Cell.svg/800px-Animal_Cell.svg.png",
        "labels": ["Cell surface membrane", "Nucleus", "Nuclear envelope", "Nucleolus", "Rough ER", "Smooth ER",
                    "Golgi body", "Mitochondria", "Ribosomes", "Lysosomes", "Centrioles", "Cytoplasm"]
    },
    "Plant Cell": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3c/Plant_cell_structure_svg.svg/800px-Plant_cell_structure_svg.svg.png",
        "labels": ["Cell wall", "Cell surface membrane", "Nucleus", "Chloroplast", "Mitochondria",
                    "Large permanent vacuole", "Tonoplast", "Rough ER", "Smooth ER", "Golgi body",
                    "Ribosomes", "Plasmodesmata"]
    },
    "Bacterial Cell (Prokaryote)": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5a/Prokaryote_cell.svg/800px-Prokaryote_cell.svg.png",
        "labels": ["Cell wall (peptidoglycan)", "Cell surface membrane", "Cytoplasm", "Circular DNA",
                    "70S Ribosomes", "Plasmid", "Flagellum", "Capsule", "Pili"]
    },
    "Mitochondria": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/0d/Animal_mitochondrion_diagram_en.svg/800px-Animal_mitochondrion_diagram_en.svg.png",
        "labels": ["Outer membrane", "Inner membrane", "Cristae", "Matrix", "Small circular DNA",
                    "70S Ribosomes", "Intermembrane space", "Stalked particles (ATP synthase)"]
    },
    "Chloroplast": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4c/Chloroplast_diagram.svg/800px-Chloroplast_diagram.svg.png",
        "labels": ["Outer membrane", "Inner membrane", "Thylakoid", "Grana (granum)", "Stroma",
                    "Small circular DNA", "70S Ribosomes", "Starch grain", "Lipid droplet"]
    },
    "Golgi Body": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/26/Golgi_apparatus_%28borderless_version%29-en.svg/800px-Golgi_apparatus_%28borderless_version%29-en.svg.png",
        "labels": ["Cis face", "Trans face", "Cisternae (flattened sacs)", "Vesicles", "Lumen"]
    },
    "Fluid Mosaic Model": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/d/da/Cell_membrane_detailed_diagram_en.svg/800px-Cell_membrane_detailed_diagram_en.svg.png",
        "labels": ["Phospholipid bilayer", "Hydrophilic head", "Hydrophobic tail", "Channel protein",
                    "Carrier protein", "Glycoprotein", "Glycolipid", "Cholesterol", "Peripheral protein",
                    "Integral protein"]
    },
    "Mitosis (Stages)": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e8/Mitosis_%28261_13%29_Pressed%3B_root_meristem_of_onion_%28cells_in_green_frame%29_2.jpg/800px-Mitosis_%28261_13%29_Pressed%3B_root_meristem_of_onion_%28cells_in_green_frame%29_2.jpg",
        "labels": ["Prophase: condensed chromosomes, nuclear envelope breaking down",
                    "Metaphase: chromosomes aligned at equator",
                    "Anaphase: sister chromatids separating, pulled to poles",
                    "Telophase: chromosomes decondensing, nuclear envelope reforming"]
    },
    "DNA Structure": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4c/DNA_Structure%2BKey%2BLabelled.png/800px-DNA_Structure%2BKey%2BLabelled.png",
        "labels": ["Sugar-phosphate backbone", "Nitrogenous base", "Adenine (A)", "Thymine (T)",
                    "Cytosine (C)", "Guanine (G)", "Hydrogen bond", "Phosphodiester bond",
                    "Deoxyribose sugar", "Phosphate group", "Double helix"]
    },
    "tRNA Structure": {
        "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/38/TRNA_all3.png/600px-TRNA_all3.png",
        "labels": ["Amino acid attachment site", "Anticodon loop", "Anticodon",
                    "D-loop", "TΨC loop", "Variable loop"]
    },
}

# ==================== MODULE 1: DEFINITIONS ====================
if module.startswith("📝"):
    st.markdown('<div class="main-header">📝 Module 1: Key Definitions</div>', unsafe_allow_html=True)
    st.markdown("*Master essential AS Biology terminology — examiner-verified definitions, aligned to CIE 9700 (2025–27).*")

    mode_def = st.radio("**Choose practice mode:**", ["✍️ Give Definition → Check Word", "🔤 Give Word → Check Definition"], horizontal=True)

    # Pick a random term
    if "def_idx" not in st.session_state:
        st.session_state.def_idx = 0
    if "def_score" not in st.session_state:
        st.session_state.def_score = 0
    if "def_total" not in st.session_state:
        st.session_state.def_total = 0
    if "def_feedback" not in st.session_state:
        st.session_state.def_feedback = None
    if "def_user_answer" not in st.session_state:
        st.session_state.def_user_answer = ""

    def load_new_question():
        import random
        st.session_state.def_idx = random.randint(0, len(DEFINITION_DB)-1)
        st.session_state.def_feedback = None
        st.session_state.def_user_answer = ""

    col1, col2, col3 = st.columns([2, 1, 1])
    with col2:
        if st.button("🔄 Next Question", use_container_width=True):
            load_new_question()
            st.rerun()

    term_data = DEFINITION_DB[st.session_state.def_idx]

    if mode_def.startswith("✍️"):
        # Mode: show term, user gives definition
        st.markdown(f'<div class="definition-card"><h3>Define: <span style="color:#6c5ce7;">{term_data["term"]}</span></h3></div>', unsafe_allow_html=True)
        user_input = st.text_area("Your definition:", value=st.session_state.def_user_answer, height=80, key="def_input", placeholder="Type your definition here...")

        if st.button("✅ Submit Definition", use_container_width=True, key="submit_def"):
            st.session_state.def_user_answer = user_input
            if user_input.strip():
                st.session_state.def_total += 1
                correct_def = term_data["definition"].lower()
                user_def = user_input.strip().lower()

                # Check key phrases
                key_phrases = []
                import re
                # Tokenise correct definition into key terms
                tokens = set(re.findall(r'\b[a-z]{4,}\b', correct_def))
                user_tokens = set(re.findall(r'\b[a-z]{4,}\b', user_def))
                matched = tokens.intersection(user_tokens)
                total_key = len(tokens)
                score_pct = len(matched) / max(total_key, 1) * 100

                if score_pct >= 50:
                    st.session_state.def_score += 1
                    st.session_state.def_feedback = "correct"
                else:
                    st.session_state.def_feedback = "incorrect"

                # Detailed feedback
                st.markdown("---")
                if st.session_state.def_feedback == "correct":
                    st.markdown(f'<span class="score-badge" style="background:#00b894;color:white;">✅ Correct ({score_pct:.0f}% match)</span>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<span class="score-badge" style="background:#ff7675;color:white;">❌ Incorrect ({score_pct:.0f}% match)</span>', unsafe_allow_html=True)

                # Show comparison
                st.markdown("**Your answer:**")
                st.markdown(f"_{user_input}_")
                st.markdown("**Model definition:**")
                st.markdown(f'<div style="background:#e8f5e9;padding:10px;border-radius:8px;">{term_data["definition"]}</div>', unsafe_allow_html=True)

                # Highlight missing words
                missing = tokens - user_tokens
                if missing and score_pct < 100:
                    st.markdown("**Missing key terms:** " + ", ".join(sorted(list(missing))))
    else:
        # Mode: show definition, user gives term
        st.markdown(f'<div class="definition-card"><h4>Which term is defined as:</h4><p style="font-size:1.1rem;">"{term_data["definition"]}"</p></div>', unsafe_allow_html=True)
        user_input_term = st.text_input("Your term:", value=st.session_state.def_user_answer, key="def_term_input", placeholder="Enter the correct biological term...")

        if st.button("✅ Submit Term", use_container_width=True, key="submit_term"):
            st.session_state.def_user_answer = user_input_term
            if user_input_term.strip():
                st.session_state.def_total += 1
                correct_term = term_data["term"].strip().lower()
                user_term = user_input_term.strip().lower()

                if user_term == correct_term:
                    st.session_state.def_score += 1
                    st.session_state.def_feedback = "correct"
                else:
                    st.session_state.def_feedback = "incorrect"

                st.markdown("---")
                if st.session_state.def_feedback == "correct":
                    st.markdown(f'<span class="score-badge" style="background:#00b894;color:white;">✅ Correct!</span>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<span class="score-badge" style="background:#ff7675;color:white;">❌ Incorrect</span>', unsafe_allow_html=True)
                    st.markdown(f"**Your answer:** {user_input_term}")
                    st.markdown(f'**Correct term:** <span style="color:#00b894;font-weight:700;">{term_data["term"]}</span>', unsafe_allow_html=True)

    # Score display
    if st.session_state.def_total > 0:
        pct = st.session_state.def_score / st.session_state.def_total * 100
        st.sidebar.markdown("---")
        st.sidebar.markdown(f"### 📊 Your Score")
        st.sidebar.markdown(f"**{st.session_state.def_score} / {st.session_state.def_total}** ({pct:.0f}%)")
        st.sidebar.progress(pct / 100)


# ==================== MODULE 2: PROCESS DESCRIPTIONS ====================
elif module.startswith("📋"):
    st.markdown('<div class="main-header">📋 Module 2: Process Descriptions</div>', unsafe_allow_html=True)
    st.markdown("*Exam-style structured questions — practise extended response writing and compare with model answers.*")

    if "proc_idx" not in st.session_state:
        st.session_state.proc_idx = 0
    if "proc_submitted" not in st.session_state:
        st.session_state.proc_submitted = False
    if "proc_user_answer" not in st.session_state:
        st.session_state.proc_user_answer = ""

    proc_data = PROCESS_DB[st.session_state.proc_idx]

    def load_new_process():
        import random
        old = st.session_state.proc_idx
        while True:
            new = random.randint(0, len(PROCESS_DB)-1)
            if len(PROCESS_DB) == 1 or new != old:
                break
        st.session_state.proc_idx = new
        st.session_state.proc_submitted = False
        st.session_state.proc_user_answer = ""

    col1, col2 = st.columns([2, 1])
    with col2:
        if st.button("🔄 New Question", use_container_width=True):
            load_new_process()
            st.rerun()

    st.markdown(f'<div class="definition-card"><h3>🧬 {proc_data["title"]}</h3>', unsafe_allow_html=True)
    st.markdown(f'<p style="font-size:1.1rem;"><strong>Question:</strong> {proc_data["question"]}</p></div>', unsafe_allow_html=True)

    user_answer = st.text_area("Your answer:", value=st.session_state.proc_user_answer, height=200, key="proc_input",
                                placeholder="Write your full answer here — include as much detail as possible...")

    col1b, col2b = st.columns([1, 3])
    with col1b:
        submit_btn = st.button("🚀 Submit Answer", use_container_width=True, key="submit_proc")

    if submit_btn:
        st.session_state.proc_user_answer = user_answer
        st.session_state.proc_submitted = True
        st.rerun()

    if st.session_state.proc_submitted:
        st.markdown("---")
        st.markdown("### 📊 Feedback & Model Answer")

        # Check keywords
        user_lower = st.session_state.proc_user_answer.lower()
        keywords_found = []
        keywords_missed = []
        for kw in proc_data["keywords"]:
            if kw.lower() in user_lower:
                keywords_found.append(kw)
            else:
                keywords_missed.append(kw)

        score = len(keywords_found)
        total_kw = len(proc_data["keywords"])
        pct_kw = score / max(total_kw, 1) * 100

        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown(f'<span class="score-badge" style="background:#6c5ce7;color:white;">Keywords: {score}/{total_kw} ({pct_kw:.0f}%)</span>', unsafe_allow_html=True)
        with col_b:
            if pct_kw >= 70:
                st.markdown('<span class="score-badge" style="background:#00b894;color:white;">✅ Sufficient for marks</span>', unsafe_allow_html=True)
            elif pct_kw >= 40:
                st.markdown('<span class="score-badge" style="background:#fdcb6e;color:#333;">⚠️ Needs improvement</span>', unsafe_allow_html=True)
            else:
                st.markdown('<span class="score-badge" style="background:#ff7675;color:white;">❌ Insufficient</span>', unsafe_allow_html=True)

        # Display keywords analysis
        st.markdown("#### Keywords Analysis")
        k1, k2 = st.columns(2)
        with k1:
            if keywords_found:
                st.markdown("**✅ Found:** " + ", ".join([f'<span style="color:#00b894;">{kw}</span>' for kw in keywords_found]), unsafe_allow_html=True)
            else:
                st.markdown("*No keywords found.*")
        with k2:
            if keywords_missed:
                st.markdown("**❌ Missing:** " + ", ".join([f'<span style="color:#d63031;">{kw}</span>' for kw in keywords_missed]), unsafe_allow_html=True)

        # Model answer
        st.markdown("---")
        st.markdown(f'<div class="model-answer-box"><h4>📝 Model Answer</h4><pre style="white-space:pre-wrap;font-family:Inter,sans-serif;font-size:0.95rem;">{proc_data["model_answer"]}</pre></div>', unsafe_allow_html=True)


# ==================== MODULE 3: SYLLABUS ====================
elif module.startswith("📚"):
    st.markdown('<div class="main-header">📚 Module 3: Full AS Level Syllabus</div>', unsafe_allow_html=True)
    st.markdown("*CIE 9700 AS Biology syllabus specification (2025–2027) — complete content organised by topic.*")
    st.info("Click on each topic heading to expand/collapse sections.")

    for section, topics in SYLLABUS_DATA.items():
        with st.expander(f"### {section}", expanded=False):
            for sub_name, points in topics.items():
                st.markdown(f"#### {sub_name}")
                for point in points:
                    st.markdown(f'- {point}')
                st.markdown("")


# ==================== MODULE 4: DIAGRAMS ====================
elif module.startswith("🖼️"):
    st.markdown('<div class="main-header">🖼️ Module 4: Diagrams & Labels</div>', unsafe_allow_html=True)
    st.markdown("*All key diagrams from the AS Biology 9700 syllabus — learn to identify and label structures correctly.*")

    selected_diagram = st.selectbox("**Select a diagram to study:**", list(DIAGRAM_DATA.keys()))

    if selected_diagram:
        diagram = DIAGRAM_DATA[selected_diagram]
        st.markdown(f"### {selected_diagram}")

        # Show image
        st.image(diagram["url"], use_container_width=True, caption=f"Diagram: {selected_diagram}")

        # Labels section
        st.markdown("#### 📌 Key Labels")
        cols = st.columns(2)
        for i, label in enumerate(diagram["labels"]):
            with cols[i % 2]:
                st.markdown(f'<div style="background:#f0f0f0;padding:8px 14px;border-radius:6px;margin:4px 0;border-left:4px solid #6c5ce7;">{i+1}. {label}</div>', unsafe_allow_html=True)

        # Self-test: hide labels
        st.markdown("---")
        st.markdown("#### 🧠 Self-Test: Can you recall all labels?")
        show_labels = st.checkbox("Show labels", value=True, key="show_diag_labels")
        if not show_labels:
            st.info("🔒 Labels hidden — try to recall them from memory, then tick the box to check.")
        st.caption("Tip: Point at each structure on the diagram and say the label aloud before revealing.")