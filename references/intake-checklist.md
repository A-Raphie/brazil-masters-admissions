# Phase 0 — Google Drive Intake & Gap-Filling Checklist

Always start from the applicant's **Google Drive folder** (via the `gdrive` tool/CLI). Never proceed to university discovery or portal submission until the gaps below are inventoried and confirmed with the user.

---

## 1. Google Drive Audit Workflow

1. Ask the user for their Google Drive folder URL or folder name.
2. List every file recursively in that Drive folder and download working copies to `~/Documents/Brazil_Applications/_vault/`.
3. Run `python3 scripts/audit_docs_folder.py ~/Documents/Brazil_Applications/_vault/` to inspect file types, page counts, sizes, and suspected categories.
4. Map every found file against **Tier 1** and **Tier 2** below, then present a concise **Found vs. Missing** table to the user and ask them to upload/answer every missing gap.

---

## 2. Document Checklist (Tier 1 vs. Tier 2)

### Tier 1 — Mandatory Core Documents (Hard Blockers)
Every item below is required by almost all Brazilian public graduate portals. If any item is missing or incomplete, **flag it as a gap and ask the user to upload it to Google Drive**:

| # | Document | Common Traps to Check |
|---|---|---|
| 1 | **Valid Passport (Bio Page PDF)** | Must be clear, uncropped, and valid well past the target intake. Extract passport number, issue/expiry date, DOB, birthplace, and nationality. |
| 2 | **Degree Certificate / Diploma (FRONT AND BACK)** | **CRITICAL TRAP:** Many Brazilian portals (e.g., UNIPAMPA) reject applications if only the front page is uploaded. If the diploma is single-sided, confirm whether there is a reverse stamp/seal page; if the user is a final-year student, ask for an official *Expected Graduation Letter*. |
| 3 | **Official Undergraduate Transcript** | Must show **all courses, grades, credit hours (*carga horária*), and grading scale / GPA** (e.g., `3.2/4.0`, `3.8/5.0`, or `72%`). If the grading scale isn't printed on the transcript, ask the user for the university's official scale. |
| 4 | **Birth Certificate** | Required by several federal portals (UTFPR, UnB, UFSC, UFJF) to verify parents' names and identity. |
| 5 | **3×4 Passport Photo (JPG/PNG)** | Plain background, clear front-facing portrait. |
| 6 | **Currículo Lattes PDF (`lattes.cnpq.br`)** | **CRITICAL TRAP:** Most Brazilian public universities require an official **Currículo Lattes** PDF, not a standard international resume. If the user does not have a Lattes account yet, pause and guide them to register as a foreigner (no CPF required) at `lattes.cnpq.br`, enter their degree, work experience, publications, projects, and events, click **Enviar ao CNPq**, and export the **Completo** PDF. |

### Tier 2 — Score Multipliers & Conditional Documents
Ask the user which of these they have (or can obtain) — they unlock higher CV scores and extra universities:

| # | Document / Asset | Why It Matters |
|---|---|---|
| 1 | **Published Papers / Preprints** | Full PDF + first page showing authors, title, journal/conference name, volume, year, and DOI/ISSN. |
| 2 | **Academic / Technical Event Certificates** | Official participation certificates (e.g., conferences, symposia, workshops, free Brazilian academic events on Even3). Must also be declared on Lattes! |
| 3 | **Work / Teaching / Research Experience Letters** | Official employer/institution letter stating dates and duties (supervisors' informal notes are often rejected — ask for official letterhead). |
| 4 | **Technical Certifications** | Verified certificates (e.g., Cisco, AWS, Google, Coursera specializations) with issue dates. |
| 5 | **Language Certificates** | IELTS, TOEFL iBT/ITP, Duolingo English Test, Cambridge, or Celpe-Bras (Portuguese). Note test date — many editais require certificates issued within the last 2–3 years. |
| 6 | **Heteroidentification Video (if claiming Black Quota)** | Unedited, natural-light, plain-background, light-shirt HD face video (≤ 20 seconds, no filters) required by central boards like UTFPR and UFSC PROAFE. **NEVER edit, crop, or filter this video.** |

---

## 3. Gap-Filling Profile Interview (Ask What's Not in the Docs)

After auditing the Drive folder, ask the user ONLY the questions whose answers were not found in their documents:

1. **Target Program & Intake:**
   - Degree level: **Master's (`Mestrado Acadêmico` / `Profissional`)** or **PhD (`Doutorado`)**?
   - Target field(s) & research interests (e.g., Computer Science, Electrical Engineering, AI/ML, Civil Engineering, Agriculture, Biology, Economics, etc.)?
   - Target start term (e.g., `2027.1` / March 2027, `2027.2` / August 2027)?
2. **Personal Portal Details (Always Required by Brazilian Systems):**
   - **Mother's full name** and **Father's full name** (mandatory on SIGAA, CAPG, GURI, UTFPR).
   - **Current full residential address** (street, number, district, city, state/province, postal code, country) + **international phone/WhatsApp**.
   - **Home timezone** (so every Brazilian deadline is converted accurately).
3. **Hard-Filter Constraints:**
   - Do you have a **Brazilian CPF**?
   - Can you pay a Brazilian application fee (`R$50–R$250` via GRU/boleto), or should we filter strictly for **R$0 / foreigner fee-waiver** calls?
   - What is your **Portuguese level** (`None`, `Basic`, `Intermediate`, `Fluent / Celpe-Bras`)? Can you sit an exam or interview in Portuguese, or do you need **English-friendly / document-only** selections?
   - Are you currently **outside Brazil** (requiring 100% remote selection)?
4. **Affirmative Action (`Ações Afirmativas`):**
   - Do you identify as **Black/Brown (`Preto/Pardo`)**, Indigenous, Quilombola, a Person with a Disability (`PcD`), or Trans?
   - *(Explain clearly: At most Brazilian federal/state universities, international applicants CAN apply under Black Quota (`PPI`), competing simultaneously in reserved seats AND open competition with zero elimination risk if a board doesn't validate the declaration.)*
5. **Recommendation Letters (`Cartas de Recomendação`):**
   - Do you have **1 or 2 former professors / thesis supervisors** (ideally with M.Sc./Ph.D. and an **institutional email address**) willing to fill out a short form and email it directly to universities?
6. **Master's Thesis / Undergraduate Project Summary:**
   - A 2–3 sentence summary of their final-year thesis/capstone and any standout technical/research projects (used for *Cartas de Intenções* and pre-projects).

---

## 4. `APPLICANT_PROFILE.md` Template

Save the confirmed answers into `~/Documents/Brazil_Applications/APPLICANT_PROFILE.md` (NEVER store passwords here!):

```markdown
# Applicant Profile

- **Full Name:** <As on passport>
- **Nationality:** <Country> | **Birthplace:** <City, Country> | **DOB:** DD/MM/YYYY
- **Passport:** <Number> (Expires: DD/MM/YYYY) | **Brazilian CPF:** None / <Number>
- **Mother's Name:** <Full Name> | **Father's Name:** <Full Name>
- **Email:** <email> | **Phone/WhatsApp:** <+CC ...>
- **Address:** <Street, Number, District, City, State, Postal Code, Country>
- **Home Timezone:** <e.g., WAT (UTC+1)>
- **Lattes URL:** <https://lattes.cnpq.br/...> (Last published: DD/MM/YYYY)

## Academic Background
- **Degree:** <e.g., B.Eng. Computer Engineering> — <University> (Conferred: DD/MM/YYYY)
- **GPA / Scale:** <e.g., 2.83 / 5.00> → **Normalized `/10`:** <e.g., 5.66 / 10.00>
- **Thesis / Capstone:** <Title>
- **Publications:** <List with full citation, author position, year>
- **Experience / Certs:** <Summary>

## Hard-Filter Parameters
- **Target Level & Fields:** <e.g., Mestrado Acadêmico — CS, EE, AI, Embedded Systems>
- **Target Intake:** <e.g., 2027.1>
- **Location:** Abroad (100% remote selection required) / In Brazil
- **Fee Constraint:** R$0 / Foreigner waiver only | Can pay GRU
- **Portuguese Level:** None (no Celpe-Bras; English/document-only selection) | ...
- **English Certificate:** None | <IELTS/TOEFL/Duolingo score & date>
- **Affirmative Action:** None | Black Quota (Preto/Pardo) | PcD | ...
- **Available Referees (Institutional Email):** 0 / 1 / 2
```
