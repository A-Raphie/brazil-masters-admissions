# Phase 4 — Brazilian University Portals & Lattes Playbooks

Battle-tested operational notes for the major Brazilian graduate admissions systems. Always store portal credentials privately in `chmod 600 ~/.config/<portal>.env` and **never print passwords or tokens**. Never bypass CAPTCHAs — pause for the user.

---

## 1. Currículo Lattes (`lattes.cnpq.br`) — Creating, Updating & Exporting

- **Foreigner Registration (No CPF):** Go to `https://wwws.cnpq.br/cvlattesweb/pkg_cv_estr.inicio` → choose nationality → register with email & passport.
- **Foreigner Login:** At `https://login.cnpq.br/` (via `Atualizar Currículo`), select **`E-mail (Servidores do CNPq ou Estrangeiros)`** (in HTML, the form uses a hidden `input[name="foreigner"]` that must be `"1"` so it does not validate CPF!).
- **Adding Academic Events (`Participação em eventos`):**
  - Open *Eventos → Participação em eventos, congressos, exposições, feiras e olimpíadas*.
  - For attendance-only certificates, select **Forma de participação = `Ouvinte`** (radio value `40`).
- **CRITICAL — Two-Step Publish & Export:**
  1. Always click **`Enviar`** (*Enviar ao CNPq*) and accept the declaration so changes publish to the public URL.
  2. When exporting the PDF via **`Imprimir currículo`**, select **`Completo`** (or check all sections, especially **`Eventos`**) — the default *Resumido* export omits event participations! Always verify the exported PDF with `pdftotext` to confirm the updated date and newly added items appear.
- **DNS Quirk:** `wwws.cnpq.br` occasionally has intermittent DNS failures in the evening (BRT); retry after a moment if `ERR_NAME_NOT_RESOLVED` occurs.

---

## 2. SIGAA (`sigaa.<university>.edu.br`) — UnB, UFPE, UNIFEI, UFLA, UFSJ, etc.

- **Public Listings:** `https://sigaa.<uni>.edu.br/sigaa/public/processo_seletivo/lista.jsf` (filter by *Stricto Sensu*).
- **Foreigner Without CPF:** Look for the checkbox **`Estrangeiro`** or **`Não possuo CPF`** — toggling it switches the CPF field to **Passport (`Passaporte`)**.
- **Fee Waiver / Free Calls:** Some SIGAA headers display a legacy fee (e.g., `R$80`) even when the Edital explicitly states `R$0` (no GRU generated after submit). Always check the Edital first, and verify whether a GRU is actually generated on the confirmation screen.
- **Proof Capture:** Immediately download **`Comprovante de Inscrição`** (PDF) AND save a full-page screenshot showing the **Inscrição Number** and **Verification Code**.

---

## 3. UFSC CAPG (`capg.sistemas.ufsc.br/inscricao/`)

- **Single Login (CAS):** Uses UFSC's centralized login (`sistemas.ufsc.br/login`) with email or idUFSC. One account works across all UFSC campuses (Florianópolis, Joinville, Blumenau, Araranguá).
- **Step 2 (Uploads):** Click `fazer upload` per row → modal `#dlgFormAnexo` → select PDF (max 20 MB per file) → click **`Anexar`** and wait for modal close before opening the next row.
- **Step 3 (Foreign Address Trap):** The residence country defaults to `Brasil` (locking *Município* and *Estado* as read-only). Click the magnifying glass (`showPop('vconsultaPais')`) → type the country in Portuguese → click `Pesquisar` → click **`Selecionar`** inside `.ui-datatable-data`! Only after selecting the foreign country do the foreign address fields unlock.
- **Affirmative Action (PAA):** On Step 3, select **`Optante PAA = Sim`** and choose **`PPI (Preto, Pardo ou Indígena)`** (or applicable category), AND upload the signed *Autodeclaração* in Slot `d. Documentos de Ações Afirmativas`.
- **Proof Capture:** Save screenshot of `Inscrição realizada com sucesso. Seu número de inscrição é ...` + download the Comprovante PDF. Note that CAPG also allows editing uploaded files via *"Já fiz minha inscrição e desejo gerar o comprovante ou alterar minhas informações"* **before** the deadline closes.

---

## 4. UNIPAMPA GURI (`guri.unipampa.edu.br/psa/processos/`)

- **Foreigner ID:** Supports passport registration for foreigners without CPF.
- **Critical Rejection Trap:** UNIPAMPA rigorously enforces **both front and back** of the degree diploma and ID document (`frente e verso`). Always include both sides in the uploaded PDF.
- **Tracking:** Homologations, *Banca* compositions, and Google Meet defense schedules are published as SEI *Despacho* PDFs directly on the program's `cursos.unipampa.edu.br/cursos/<program>/` page (not always emailed!).

---

## 5. UTFPR (`sistemas2.utfpr.edu.br`, `sei.utfpr.edu.br`, & Central Heteroidentification)

- **Centralized Heteroidentification (`Edital Conjunto PROPPG-PROGRAD`):**
  - Required **before** (or alongside, depending on program) claiming the 30% Black Quota seats at **any** UTFPR campus (Curitiba, Ponta Grossa, Pato Branco, Cornélio Procópio, Campo Mourão).
  - Submitted via UTFPR's **LimeSurvey** form (check current batch dates on `utfpr.edu.br/editais/pesquisa-e-pos-graduacao/reitoria`): upload an unedited ≤ 20s HD face video (light shirt, plain background, no filters) + Passport PDF.
  - **Receipt Trap:** LimeSurvey only shows *"Obrigado(a)! Suas respostas foram salvas."* without your name. Screenshot it, and as soon as the Reitoria publishes the official **Parecer da Banca** (~17 days later), forward it to any UTFPR program you applied to!
- **Email / Mixed Submissions:** Some UTFPR programs (e.g., `PPGEE-CP`) require generating an online *ficha* on `sistemas2` AND emailing all PDFs to the program secretariat. Always request receipt confirmation per the Edital.
- **Tracking:** Homologation and result notices are published as **SEI documents** (`sei.utfpr.edu.br/sei/publicacoes/...`). Watch for **`Retificada`** versions (e.g., `01B/2026` superseding `01A/2026`).

---

## 6. Email-Only & Google Form Submissions (e.g., UFSJ PPGCC, UFES, USP)

- **File Naming:** Use clean, ordered filenames matching the Edital checklist (`01_Ficha_Inscricao_LastName.pdf`, `02_Diploma_LastName.pdf`, ...). Keep total email attachments under **20 MB** (compress PDFs if needed without losing legibility).
- **Receipt Confirmation:** Explicitly request confirmation of receipt in the email body (citing the Edital item if applicable). If an updated submission is sent before the deadline, explicitly note it replaces the prior email per the Edital rule.
- **Tracking File (`APPLICATION_TRACKER.md`):** After EVERY submission, append a row to `~/Documents/Brazil_Applications/APPLICATION_TRACKER.md`:
  `| # | University & Program | Reg # | Modality | Submitted Date | Next Milestone & Date | Status |`
