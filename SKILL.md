---
name: brazil-masters-admissions
description: >-
  End-to-end workflow for international students applying to tuition-free Brazilian
  public (Federal and State) Master's (Mestrado) and PhD (Doutorado) programs.
  Starts from a Google Drive documents folder, audits every document and asks the
  user to fill missing gaps, discovers open university calls (editais), audits
  official Edital PDFs verbatim against hard eligibility filters and scoring
  rubrics, prepares Lattes CV and merged PDF packages, submits on Brazilian
  university portals (SIGAA, CAPG, GURI, UTFPR, USP, email), tracks homologations
  and appeals, prepares oral defenses, and requests the Carta de Aceite visa letter.
  Use whenever a user asks to find, audit, or apply to Brazilian public graduate
  programs, check Brazilian editais/rubrics, or manage their Brazil admissions pipeline.
---

# Brazil Public Graduate Admissions (Mestrado & Doutorado)

A complete, zero-guesswork operating system for international applicants targeting tuition-free Brazilian public (Federal & State) graduate programs.

## Non-Negotiable Ground Rules

1. **Google Drive is the single source of truth.** Always start by inspecting the user's Google Drive application folder (via the `gdrive` tool/CLI). Download working copies only into an isolated local workspace (`~/Documents/Brazil_Applications/`) when merging, compressing, or uploading to portals. Never invent or fabricate missing documents.
2. **Always ask to fill gaps — never assume.** If a required document, personal detail, GPA scale, language certificate, quota preference, or referee contact is missing, STOP and ask the user concisely before moving to the next phase.
3. **Verbatim Edital PDF only.** Never mark a university eligible or ineligible from search snippets, blogs, Telegram posts, or aggregator sites. Always download and read the official Edital PDF (and any *Retificações*) verbatim before scoring or applying.
4. **Never ask about scholarships in pre-admission emails.** Do not mention scholarships (*bolsas*) when emailing professors or program secretariats before admission unless the professor explicitly raises the topic first. Always read the Edital PDF completely before emailing questions.
5. **Security & portal hygiene.** Store portal credentials only in local `chmod 600 ~/.config/<portal>.env` files. Never echo passwords or tokens in chat or logs. Never bypass or solve CAPTCHAs — pause and ask the user to complete any CAPTCHA or human verification directly. Never edit, filter, or alter heteroidentification videos.
6. **Convert every deadline to the user's local timezone.** Brazilian calls use Brasília (`BRT`, `UTC-3`), Mato Grosso do Sul / Manaus (`UTC-4`), or Acre (`UTC-5`). Always state both the official Edital time and the user's local time.

---

## Phase 0 — Google Drive Intake & Gap-Filling Interview

Before searching for any universities, build a verified applicant profile and document inventory.

1. **Connect to Google Drive:** Ask the user for their Google Drive folder link or folder name (containing their academic and identity documents). If `gdrive` is not connected yet, prompt the user to connect Google Drive first.
2. **Inventory the Drive folder:** List every file in the Drive folder (and subfolders), download a working copy into `~/Documents/Brazil_Applications/_vault/`, and run [scripts/audit_docs_folder.py](./scripts/audit_docs_folder.py) to inspect file types, page counts, sizes, and potential missing items.
3. **Run the Gap-Filling Interview:** Compare the Drive contents against [references/intake-checklist.md](./references/intake-checklist.md) (Tier 1 Hard Blockers + Tier 2 Eligibility & Score Multipliers). Present a clear table of **Found vs. Missing** and ask the user to supply every missing item or answer before proceeding:
   - Missing identity/academic files (especially **both front and back** of the degree diploma, complete transcript with GPA scale & credit hours, birth certificate, 3×4 photo).
   - **Currículo Lattes (`lattes.cnpq.br`):** If they don't have one yet, walk them through creating a foreigner account (no CPF required) and publishing it (`Enviar ao CNPq`).
   - **Profile parameters:** Target field(s), degree level (`Mestrado` / `Doutorado`), target intake (`2027.1`, `2027.2`, etc.), home timezone, parents' full names (required on Brazilian portals), CPF/fee budget (`R$0 / foreigner waiver only` vs. able to pay GRU), language certificates (IELTS/TOEFL/Duolingo/Celpe-Bras), Affirmative Action (`Ações Afirmativas`) eligibility, and referee availability (`0`, `1`, or `2` lecturers with institutional emails).
4. **Save outputs:** Write `~/Documents/Brazil_Applications/APPLICANT_PROFILE.md` and `DOCUMENT_INVENTORY.md` and confirm them with the user.

---

## Phase 1 — Live University & Edital Discovery

Search for currently open, tuition-free Brazilian public (Federal & State) graduate calls matching the user's `APPLICANT_PROFILE.md`:

1. **Search official registries first:**
   - Federal SIGAA portals (`sigaa.<university>.edu.br/sigaa/public/processo_seletivo/lista.jsf`)
   - Major university portals (UFSC CAPG, UNIPAMPA GURI, UTFPR Editais/Sistemas2, USP PPG portals, UnB SIGAA, UFPE, UFES, UFSJ, UFGD, UNIFEI, UFLA, UFPR, UFMG, UFRGS, etc.)
   - Targeted `site:.edu.br` and `site:.br` web searches combining `"Edital"`, `"Mestrado"` or `"Doutorado"`, the user's Portuguese field keywords, and the target intake year.
2. **Download every candidate Edital PDF** (plus any *Retificação* / Errata) into `~/Documents/Brazil_Applications/_editais/<uni>-<program>/` and extract full text with `pdftotext`.

---

## Phase 2 — Verbatim Edital & Scoring Rubric Audit

Audit every downloaded Edital PDF using [references/edital-audit-rubric.md](./references/edital-audit-rubric.md):

1. **Apply the 8 Hard Kill-Filters** against `APPLICANT_PROFILE.md`:
   - Fee / GRU / CPF requirement (and whether foreigner waiver exists — reject CadÚnico-only waivers if user has no CPF)
   - Diploma revalidation required *at registration*
   - Portuguese proficiency (Celpe-Bras) or Portuguese-only eliminatory exam/interview
   - Mandatory in-person (*presencial*) exam or defense with no remote option for foreigners abroad
   - Eliminatory GPA / POSCOMP cutoff formula (compute the user's exact math!)
   - Mandatory pre-application advisor acceptance letter or co-signed project
   - Mandatory recommendation letters exceeding the user's available referees
   - Hard enrollment deadlines incompatible with visa processing
2. **Simulate the Scoring Rubric:** Compute the user's exact expected score from the Edital's Anexo I/II rubric (GPA conversion, papers, events, work experience, pre-project/defense weights) and check prior-cycle seat-to-applicant ratios when available.
3. **Check Affirmative Action & Centralized Deadlines:** Note reserved quota seats, whether quota candidates compete simultaneously in *Ampla Concorrência*, whether passport is accepted for heteroidentification, and any **pre-application central heteroidentification batch deadlines** (e.g., UTFPR).
4. **Deliver `RANKED_ELIGIBLE_LEADS.md`:** Group programs into:
   - **Tier 1 — High-Odds / Apply Now** (ranked by odds & deadline, with local timezone deadlines)
   - **Tier 2 — Conditional** (list exact questions to verify by email — never asking about scholarships)
   - **Audited Out** (exact Edital clause cited for every rejection so the user never re-checks dead ends)
5. Ask the user which Tier 1 programs to start applying to first.

---

## Phase 3 — Application Packaging & Gap-Closing

For each approved target program:

1. **Create an isolated folder:** `~/Documents/Brazil_Applications/<UNI>_<PROGRAM>/` with numbered PDFs matching the exact portal upload slots (`01_...pdf`, `02_...pdf`, etc.).
2. **Sync Currículo Lattes:** Before submitting any CV-scored call, verify that every paper, software project, work experience, and academic event in the proof bundle is **declared on Lattes AND published (`Enviar ao CNPq`)**, then export a fresh complete Lattes PDF (checking the *Completo* / *Eventos* print options!).
3. **Merge & verify PDFs:** Merge multi-document slots cleanly (`pypdf`), keep each file under the portal's MB limit (typically 5–20 MB), and verify text readability and page count.
4. **Draft tailored application documents:**
   - Research proposal (*Pré-Projeto* / *Plano de Trabalho*) or *Carta de Intenções*: cite real research lines and faculty from the program's site/Edital, enforce exact page limits, and obey blind/anonymous formatting when required.
   - Affirmative Action *Autodeclaração*: use the Edital's exact Annex template (or a formal signed declaration citing the Edital & university resolution if no Annex is provided).
   - **Referee Kit** (when 1–2 letters are required): pre-fill the official form and generate a ready-to-send email using [references/email-and-defense-templates.md](./references/email-and-defense-templates.md).

---

## Phase 4 — Portal Submission & Proof Capture

Follow the portal-specific playbooks in [references/brazil-portals.md](./references/brazil-portals.md) (SIGAA, UFSC CAPG, UNIPAMPA GURI, UTFPR Sistemas2/LimeSurvey, USP, Google Forms, Email):

1. Fill every field accurately using `APPLICANT_PROFILE.md` (passport instead of CPF, foreign address country lookup, correct research line, quota modality, full-time status).
2. Pause immediately if a CAPTCHA, SMS/email OTP, or manual confirmation is required — let the user complete it.
3. After submitting, **capture mandatory proof** in the program's folder:
   - `00_Confirmation_<UNI>_<PROGRAM>.png` (full-page screenshot of submission confirmation)
   - `00_Comprovante_<UNI>_<PROGRAM>.pdf` (official portal receipt PDF, if generated)
4. Update `~/Documents/Brazil_Applications/APPLICATION_TRACKER.md` with registration number, modality, deadline, and upcoming homologation/result dates.

---

## Phase 5 — Tracking, Appeals, Defense Prep & Visa Letter

1. **Active Tracking:** Check Gmail and official Edital/SEI pages on every scheduled homologation, preliminary result, and final result date. Never rely solely on email — Brazilian programs often publish lists only on their website or SEI portal.
2. **Appeals (`Recursos`):** If an application is marked *indeferida* or mis-scored, immediately check the 24–48h appeal window and draft a concise, evidence-backed Portuguese *recurso* citing the exact Edital item (see [references/email-and-defense-templates.md](./references/email-and-defense-templates.md)).
3. **Oral Defense Preparation:** As soon as a defense is scheduled:
   - Confirm by email if English presentation/defense is permitted (when not explicit in the Edital).
   - Extract the published *Banca* (committee) professors' names and research areas.
   - Build a crisp, timed slide deck (matching the Edital's exact minute limit) + a natural 15–20 question Q&A bank + timezone-converted video link reminder.
4. **Admission & Visa Handoff (`Carta de Aceite`):** Brazilian federal universities do not auto-email visa letters. Immediately after **`Homologação do Resultado Final`**, draft the official **`Carta de Aceite`** request email (passport number, program, start term, tuition-free status) for the **VITEM IV** student visa — explicitly accounting for Brazil's late-December holiday recess if results drop in mid-December.
