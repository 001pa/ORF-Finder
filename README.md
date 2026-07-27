# 🧬 ORF Finder

A Python-based bioinformatics tool for identifying **Open Reading Frames (ORFs)** in DNA sequences. This project searches both the forward and reverse DNA strands, detects ORFs across all three reading frames, and reports their genomic coordinates.

---

## 📌 Features

- ✅ DNA sequence validation
- ✅ Read DNA sequences from FASTA files
- ✅ Manual DNA sequence input
- ✅ Reverse complement generation
- ✅ Search all 3 forward reading frames
- ✅ Search both DNA strands (6-frame concept)
- ✅ Detect ORFs using:
  - Start codon: `ATG`
  - Stop codons: `TAA`, `TAG`, `TGA`
- ✅ User-defined minimum ORF length
- ✅ Report:
  - Start position
  - Stop position
  - ORF length
  - DNA strand (+/-)
  - ORF sequence

---

## 🧬 What is an ORF?

An **Open Reading Frame (ORF)** is a continuous stretch of DNA that:

1. Starts with a **start codon** (`ATG`)
2. Ends with the first **in-frame stop codon**
3. Has no internal stop codons

ORFs are potential protein-coding regions and are commonly identified during genome annotation.

---

## 📂 Project Structure

```
ORF-Finder/
│
├── orf_finder.py
├── sample.fasta
└── README.md
```

---

## 🚀 Getting Started

### Clone the repository

```bash
git clone https://github.com/001pa/ORF-Finder.git
cd ORF-Finder
```

---

### Run the program

```bash
python orf_finder.py
```

---


## Biological Concepts

This project demonstrates several important bioinformatics concepts:

- DNA sequence validation
- FASTA file parsing
- Reverse complement generation
- Reading frames
- Start and stop codons
- Open Reading Frames (ORFs)
- Genes on both DNA strands
- Genome coordinate systems

---

## Technologies Used

- Python 3
- File Handling
- Functions
- Loops
- Dictionaries
- Lists
- String Manipulation

---

## Author

**Parth Hadiya**

Bioinformatics & AI Engineering Student

GitHub: https://github.com/001pa/ORF-Finder

