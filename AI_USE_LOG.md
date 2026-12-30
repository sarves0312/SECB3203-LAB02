# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: LAB 02
- Student name: SARVESWARI A/P VASUTHEVAN
- Matric no: A24CS0185
- Group ID: 
- AI level: 1
- Tools cited: Google (2026). Gemini. Retrieved 30 December 2026 from https://gemini.google.com

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [/] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 2026-10-28
- Tool: Google (2026). Gemini. Retrieved 30 December 2026 from https://gemini.google.com
- Purpose: explain
- Prompt: guide me through this lab
- Output: Provided a file-by-file walkthrough for Lab 02 (`src/lab02_sequences.py`and`tests/lab02_sequences.py`
- Verified by: Ran `python -m pytest` and `ruff check src`, checked `data/amplicons.fasta` and `data/reads.fastq`, and cross-checked against Biopython docs.
- My change: Reviewed every function line-by-line, and adjusted edge cases so I could explain them in the Q&A.
- Used in: 'src/lab02_sequences.py`and`tests/lab02_sequences.py'

<!-- Copy the whole 'Entry' block for each extra interaction: ## Entry 2, ## Entry 3 ... -->
# AI Use Log - Lab 2

- **AI Level Used:** Level 1 (Guidance & Debugging)
- **Tasks Assisted:** 
  - Structure and validation logic for `clean_sequence`, `is_valid_dna`, `gc_content`, `transcribe`, and `find_motif`.
  - Writing test cases for overlapping motifs in `test_lab02_sequences.py`.
  - Resolving test path and module import errors during pytest execution.