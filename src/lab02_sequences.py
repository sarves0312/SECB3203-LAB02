"""
Lab 2: Biological Sequences as Strings
SECB3203 Programming for Bioinformatics
"""

def clean_sequence(raw: str) -> str:
    """Upper-cases raw text and keeps letters only (drops spaces, digits, new lines)."""
    if not raw:
        return ""
    cleaned = "".join([char.upper() for char in raw if char.isalpha()])
    return cleaned

def is_valid_dna(seq: str, allow_n: bool = False) -> bool:
    """
    Returns True only for a non-empty string of A, C, G, T (and N when allow_n is True).
    The empty string is NOT valid DNA.
    """
    if not seq:
        return False
        
    upper_seq = seq.upper()
    
    if allow_n:
        valid_bases = set('ACGTN')
    else:
        valid_bases = set('ACGT')
        
    return all(char in valid_bases for char in upper_seq)

def gc_content(seq: str) -> float:
    """Returns the percentage (0 to 100) of G and C. Raise ValueError for an empty or invalid sequence."""
    if not is_valid_dna(seq, allow_n=False):
        raise ValueError("Invalid or empty DNA sequence for GC content calculation.")
    
    upper_seq = seq.upper()
    g_count = upper_seq.count('G')
    c_count = upper_seq.count('C')
    total = len(upper_seq)
    
    return ((g_count + c_count) / total) * 100.0

def transcribe(dna: str) -> str:
    """Returns the RNA copy (T becomes U), in upper case. Raise ValueError for invalid DNA."""
    if not is_valid_dna(dna, allow_n=False):
        raise ValueError("Invalid or empty DNA sequence for transcription.")
        
    return dna.upper().replace('T', 'U')

def find_motif(seq: str, motif: str) -> list[int]:
    """Returns every 0-based start position where motif occurs in seq, including overlapping matches, ignoring case."""
    if not motif:
        raise ValueError("Motif cannot be empty.")
        
    seq_upper = seq.upper()
    motif_upper = motif.upper()
    
    matches = []
    start = 0
    
    while True:
        index = seq_upper.find(motif_upper, start)
        if index == -1:
            break
        matches.append(index)
        # Move forward by ONE base to catch overlapping matches
        start = index + 1
        
    return matches