#!/usr/bin/env python3
"""Audit a downloaded Google Drive application folder against Tier 1 & Tier 2 checklists."""

import os
import sys
from pathlib import Path

try:
    import pypdf
except ImportError:
    pypdf = None

TIER1_PATTERNS = {
    "Passport (Bio Page)": ["passport", "passaporte", "id_doc"],
    "Degree Diploma (Front & Back)": ["diploma", "degree", "certificate_of_grad", "b_eng", "bsc", "ba_"],
    "Official Transcript": ["transcript", "historico", "histórico", "grades", "academic_record"],
    "Birth Certificate": ["birth", "nascimento", "certidao", "certidão"],
    "3x4 Passport Photo": ["3x4", "photo", "foto", "headshot", "portrait"],
    "Currículo Lattes PDF": ["lattes"],
}

TIER2_PATTERNS = {
    "Published Papers / Preprints": ["paper", "article", "artigo", "journal", "ijrpr", "ieee", "preprint", "publication"],
    "Event Certificates": ["event", "evento", "even3", "simposio", "simpósio", "workshop", "conference", "webinar", "attendance"],
    "Work / Teaching Letters": ["employment", "work", "nysc", "experience", "experiencia", "declara", "employer", "teaching"],
    "Technical Certifications": ["cisco", "aws", "coursera", "cert", "certificate", "certificado"],
    "Language Certificate (IELTS/TOEFL/Celpe-Bras)": ["ielts", "toefl", "duolingo", "cambridge", "celpe"],
    "Heteroidentification Video (<=20s unedited)": [".mp4", ".mov", "hetero"],
}


def pdf_pages(path: Path) -> str:
    if path.suffix.lower() != ".pdf" or pypdf is None:
        return "-"
    try:
        return str(len(pypdf.PdfReader(str(path)).pages))
    except Exception:
        return "err"


def scan_folder(root: Path) -> None:
    if not root.exists():
        print(f"ERROR: Folder not found: {root}")
        sys.exit(1)

    files = sorted([p for p in root.rglob("*") if p.is_file() and not p.name.startswith(".")])
    print(f"=== Vault Audit: {root} ({len(files)} files) ===\n")
    print(f"{'File':<55} {'Size (MB)':>9} {'Pages':>6}")
    print("-" * 74)
    for f in files:
        rel = str(f.relative_to(root))
        size_mb = f.stat().st_size / (1024 * 1024)
        print(f"{rel[:55]:<55} {size_mb:>9.2f} {pdf_pages(f):>6}")

    lower_names = [(f, str(f.relative_to(root)).lower()) for f in files]

    def check_tier(title: str, patterns: dict) -> None:
        print(f"\n=== {title} ===")
        for label, kws in patterns.items():
            matches = [str(f.relative_to(root)) for f, ln in lower_names if any(k in ln for k in kws)]
            status = "FOUND" if matches else "MISSING"
            detail = ", ".join(matches[:3]) + (f" (+{len(matches)-3} more)" if len(matches) > 3 else "")
            print(f"  [{status:<7}] {label:<46} {detail}")

    check_tier("TIER 1 — Mandatory Core Documents (Ask user if MISSING)", TIER1_PATTERNS)
    check_tier("TIER 2 — Score Multipliers & Conditional Docs", TIER2_PATTERNS)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 audit_docs_folder.py <path-to-downloaded-drive-vault>")
        sys.exit(1)
    scan_folder(Path(sys.argv[1]).expanduser().resolve())
