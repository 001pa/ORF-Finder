# ----------------------------------------
# DNA Validation
# ----------------------------------------

def validate_dna(dna):
    valid_bases = {"A", "T", "C", "G"}

    for base in dna:
        if base not in valid_bases:
            return False

    return True


# ----------------------------------------
# Read FASTA File
# ----------------------------------------

def read_fasta(filename):
    dna = ""

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if line.startswith(">"):
                continue

            dna += line.upper()

    return dna


# ----------------------------------------
# Reverse Complement
# ----------------------------------------

def reverse_complement(dna):
    complement = {
        "A": "T",
        "T": "A",
        "C": "G",
        "G": "C"
    }

    reverse_comp = ""

    for base in dna[::-1]:
        reverse_comp += complement[base]

    return reverse_comp


# ----------------------------------------
# Find ORFs
# ----------------------------------------

def find_orfs(dna, min_length=300, strand="+"):

    orfs = []

    stop_codons = ("TAA", "TAG", "TGA")

    for frame in range(3):

        for i in range(frame, len(dna) - 2, 3):

            codon = dna[i:i+3]

            if codon == "ATG":

                start = i

                for j in range(i + 3, len(dna) - 2, 3):

                    current_codon = dna[j:j+3]

                    if current_codon in stop_codons:

                        stop = j + 2          # last nucleotide of stop codon

                        orf = dna[start:stop+1]

                        if len(orf) >= min_length:

                            orfs.append((start, stop, orf, strand))

                        break

    return orfs


# ----------------------------------------
# Find ORFs on Both Strands
# ----------------------------------------

def find_all_orfs(dna, min_length=300):

    forward_orfs = find_orfs(dna, min_length, "+")

    reverse_dna = reverse_complement(dna)

    reverse_orfs = find_orfs(reverse_dna, min_length, "-")

    converted_orfs = []

    for start, stop, orf, strand in reverse_orfs:

        original_start = len(dna) - 1 - stop
        original_stop = len(dna) - 1 - start

        converted_orfs.append(
            (original_start, original_stop, orf, strand)
        )

    all_orfs = forward_orfs + converted_orfs

    return all_orfs


# ----------------------------------------
# MAIN PROGRAM
# ----------------------------------------

print("1. Read DNA from FASTA file")
print("2. Enter DNA manually")

choice = input("Choose option (1/2): ")

if choice == "1":

    filename = input("Enter FASTA filename: ")

    dna = read_fasta(filename)

elif choice == "2":

    dna = input("Enter DNA sequence: ").upper()

else:

    print("Invalid option.")
    exit()


# ----------------------------------------
# Validate DNA
# ----------------------------------------

if not validate_dna(dna):

    print("Invalid DNA sequence.")
    exit()


# ----------------------------------------
# Minimum ORF Length
# ----------------------------------------

min_length = int(input("Minimum ORF length (bp): "))


# ----------------------------------------
# Find ORFs
# ----------------------------------------

results = find_all_orfs(dna, min_length)


# ----------------------------------------
# Print Results
# ----------------------------------------

if len(results) == 0:

    print("\nNo ORFs found.")

else:

    print(f"\nFound {len(results)} ORF(s)\n")

    for count, (start, stop, orf, strand) in enumerate(results, start=1):

        print(f"ORF {count}")
        print("-" * 35)
        print(f"Start   : {start}")
        print(f"Stop    : {stop}")
        print(f"Length  : {len(orf)} bp")
        print(f"Strand  : {strand}")
        print(f"Sequence: {orf}")
        print()