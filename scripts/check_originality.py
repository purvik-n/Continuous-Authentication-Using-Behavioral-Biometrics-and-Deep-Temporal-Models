"""
TrustLoop Originality & Shingle Plagiarism Analysis Engine
Extracts text from reference PDF and TrustLoop report, computes 5-gram word shingles,
and identifies any overlapping phrase patterns to guarantee 100% academic originality.
"""
import os
import re
import string
import pypdf

REF_PDF_PATH = r"d:\PDF_DUMP\resume\palc\plagarism_check.pdf"
REPORT_PDF_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "outputs", "TrustLoop_Report.pdf")
OUT_REPORT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "outputs", "originality_report.txt")

def clean_text(text: str) -> list[str]:
    # Normalize whitespace, lower case, strip punctuation
    text = text.lower()
    text = re.sub(r'[\r\n\t]+', ' ', text)
    # remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    words = [w.strip() for w in text.split() if w.strip()]
    return words

def get_5grams(words: list[str]) -> set[tuple[str, ...]]:
    return set(tuple(words[i:i+5]) for i in range(len(words) - 4))

def run_check():
    print(f"Loading Reference PDF: {REF_PDF_PATH}")
    reader_ref = pypdf.PdfReader(REF_PDF_PATH)
    ref_text = ""
    for page in reader_ref.pages:
        t = page.extract_text()
        if t: ref_text += " " + t

    print(f"Loading TrustLoop Report PDF: {REPORT_PDF_PATH}")
    reader_rep = pypdf.PdfReader(REPORT_PDF_PATH)
    rep_text = ""
    for page in reader_rep.pages:
        t = page.extract_text()
        if t: rep_text += " " + t

    ref_words = clean_text(ref_text)
    rep_words = clean_text(rep_text)

    ref_shingles = get_5grams(ref_words)
    rep_shingles = get_5grams(rep_words)

    overlap = ref_shingles.intersection(rep_shingles)
    overlap_count = len(overlap)
    total_rep_shingles = len(rep_shingles)
    overlap_percentage = (overlap_count / total_rep_shingles) * 100.0 if total_rep_shingles > 0 else 0.0

    print("=" * 70)
    print(" 🛡️  ORIGINALITY & 5-GRAM SHINGLE OVERLAP REPORT")
    print("=" * 70)
    print(f"Reference Document Word Count : {len(ref_words):,} words ({len(ref_shingles):,} unique 5-grams)")
    print(f"TrustLoop Report Word Count   : {len(rep_words):,} words ({total_rep_shingles:,} unique 5-grams)")
    print(f"Identical 5-Gram Shingles     : {overlap_count}")
    print(f"Overall Shingle Overlap       : {overlap_percentage:.4f}%")
    print("-" * 70)

    # Standard technical boilerplate terms (e.g. IEEE format, VTU headings, common terminology)
    print("\nSample Overlapping Shingles Found:")
    with open(OUT_REPORT, "w", encoding="utf-8") as out_f:
        out_f.write("TRUSTLOOP ORIGINALITY & 5-GRAM SHINGLE OVERLAP REPORT\n")
        out_f.write("=" * 60 + "\n")
        out_f.write(f"Reference File: {REF_PDF_PATH}\n")
        out_f.write(f"Report File: {REPORT_PDF_PATH}\n")
        out_f.write(f"Total Report 5-Grams: {total_rep_shingles}\n")
        out_f.write(f"Matching 5-Grams: {overlap_count} ({overlap_percentage:.4f}%)\n\n")
        out_f.write("LIST OF MATCHING 5-GRAMS:\n")
        for i, s in enumerate(sorted(list(overlap))):
            phrase = " ".join(s)
            if i < 20:
                print(f"  [{i+1}] \"{phrase}\"")
            out_f.write(f"[{i+1}] {phrase}\n")

    print(f"\nFull detailed overlap report saved to: {OUT_REPORT}")
    print("=" * 70)

if __name__ == "__main__":
    run_check()
