# Phase 2 — Verbatim Edital Audit & Scoring Rubric Guide

Never trust a summary, blog post, or search snippet. Download the official **Edital PDF** (plus every *Retificação* / Errata) and audit it verbatim against the 8 Kill-Filters and exact scoring formulas below.

---

## 1. The 8 Hard Kill-Filters

Check each filter against the applicant's `APPLICANT_PROFILE.md`. If a program fails a hard filter, move it immediately to **Audited Out** with the **exact Edital item number and verbatim quote**.

| # | Filter | What to Search in the Edital PDF | Hard-Out Trigger |
|---|---|---|---|
| **1** | **Fee / GRU / CPF** | `taxa`, `GRU`, `boleto`, `isenção`, `CadÚnico`, `CPF` | Mandatory fee (`R$50–R$250`) where waivers are restricted to `CadÚnico` / Brazilian public high school / blood donors, AND applicant has no CPF or cannot pay GRU. *(Note: Some editais explicitly waive fees for non-resident foreigners without CPF — verify verbatim!)* |
| **2** | **Diploma Revalidation** | `revalidação`, `revalidado`, `estrangeiro`, `exterior` | Requires a Brazilian-revalidated diploma **at registration** (`no ato da inscrição`). *(Apostille/consularization at enrollment is usually workable; revalidation at registration is a hard out.)* |
| **3** | **Portuguese / Celpe-Bras** | `português`, `Celpe-Bras`, `língua portuguesa`, `idioma`, `entrevista` | Requires Celpe-Bras at registration, OR an eliminatory Portuguese-only written exam/interview (when the applicant does not speak Portuguese). |
| **4** | **In-Person Mandatory Stage** | `presencial`, `presencialmente`, `videoconferência`, `remota`, `online` | Eliminatory written exam or defense held strictly *presencialmente* with no remote option for candidates abroad. |
| **5** | **Eliminatory GPA / POSCOMP Formula** | `eliminatória`, `nota mínima`, `POSCOMP`, `histórico`, `IRA`, `ENADE`, `IGC` | Compute the applicant's **exact score** using the Edital's formula. Watch for foreign-degree multipliers like `C_enade = 0.8` (no Brazilian ENADE) or `IGC = 3/5` that push a borderline GPA below an eliminatory cutoff (e.g., `7.0/10`). |
| **6** | **Pre-Application Advisor Consent** | `carta de aceite`, `anuência`, `assinatura do orientador`, `co-assinado` | Mandatory advisor-signed acceptance letter or co-signed project required *at registration* (move to **Conditional — Outreach Needed**, not instant apply). |
| **7** | **Recommendation Letters** | `carta de recomendação`, `referência`, `e-mail institucional` | Requires more institutional-email referees than the applicant has available. |
| **8** | **Visa-Incompatible Enrollment** | `matrícula`, `visto`, `RNM`, `prorrogação`, `procuração` | Enrollment strictly in-person with valid visa/RNM only 1–2 days after final result and zero deferral clause. *(Flag as Conditional and verify remote/deferred enrollment by email.)* |

---

## 2. Exact Brazilian Scoring Rubric Simulation

For every program that survives the 8 Kill-Filters, read **Anexo I / II (Critérios de Avaliação)** and compute:

1. **GPA Normalization:**
   - Standard linear conversion: `GPA_10 = (Applicant_GPA / Scale_Max) × 10` (e.g., `2.83 / 5.00` = `5.66 / 10.00`).
   - Check if the Edital applies a degree-fit bonus (e.g., `+5.0` for matching Engineering/CS degree), an ENADE/QS-ranking multiplier (`C_enade`, `IGC`), or letter-grade conversion (`A = 9.0`, etc.).
2. **CV / Lattes Points:**
   - Separate **Qualis-indexed journals** vs. non-Qualis journals (many editais give 0 points if a journal has no Qualis/JCR/Scopus rating, while others award flat international peer-reviewed points).
   - Check **event participation caps** (e.g., `0.5 pt × 4 events = 2.0 pts max`) and **mandatory Lattes declaration clauses** (if an item isn't on Lattes, it scores 0!).
   - Check **work/teaching experience** proof requirements (official employer letter + duties description).
3. **Final Weighted Grade & Required Oral/Proposal Score:**
   - Plug the applicant's known CV + Transcript scores into the Edital's exact formula (`NF = w1*CV + w2*Transcript + w3*Proposal + w4*Defense`).
   - Solve for the **exact score needed** on the Proposal or Defense to clear the eliminatory minimum (e.g., `≥ 6.0` or `≥ 7.0`).
   - Whenever possible, search the program's previous cycle (`2026.1` or `2026.2`) homologation and final result PDFs to check **actual seats vs. actual applicants** (a program with 20 seats and 19 applicants has vastly higher odds than 10 seats and 90 applicants!).

---

## 3. Affirmative Action (`Ações Afirmativas`) Audit

If the applicant is eligible for reserved seats (Black/Brown `PPI`, Indigenous, Quilombola, PcD, Trans), check these 5 details verbatim in every Edital:

1. **Number of reserved seats** (typically 20–30% of total seats, sometimes with a score multiplier like `1.2×`).
2. **Simultaneous competition (`concorrerão concomitantemente`):** Does the candidate compete in BOTH reserved seats and *Ampla Concorrência*? (Almost always yes.)
3. **Zero-risk fallback:** If heteroidentification is not validated, is the candidate moved to *Ampla Concorrência* (zero risk) or eliminated?
4. **Passport acceptance:** Does the heteroidentification commission accept a **Passport** instead of RG/CPF?
5. **Centralized pre-application deadline:** Does the university run a **separate central heteroidentification call** (e.g., UTFPR's *Edital Conjunto PROPPG-PROGRAD* batches) whose *parecer* must be attached when applying to individual programs? If yes, prioritize that batch immediately!

---

## 4. `RANKED_ELIGIBLE_LEADS.md` Output Format

Always output a clean, scannable ranked table with:
- **Tier 1 — High-Odds / Apply Now:** `# | University & Program | Deadline (Local Time & BRT) | Seats / Quota | Letters | Oral/Exam Stage | Pass Rule & Score Math | Email`
- **Tier 2 — Conditional (Verify by Email First):** Exact non-scholarship questions to confirm.
- **Audited Out:** `Program | Deadline | Exact Disqualifying Clause (Verbatim Quote + Item #)`
