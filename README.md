# Brazil Public Graduate Admissions Skill (`brazil-masters-admissions`)

An end-to-end AI Agent Skill that guides **any international student** (any nationality, any academic field, Master's or PhD) through applying to **tuition-free Brazilian public (Federal and State) universities** — starting from a Google Drive folder all the way to tracking homologations, preparing oral defenses, and requesting the **Carta de Aceite** for your Brazilian student visa (**VITEM IV**).

---

## What This Skill Does

1. **Google Drive Intake & Gap-Filling:** Scans your Google Drive documents folder, tells you exactly what is present vs. missing (including hidden Brazilian requirements like **front + back of diploma**, parents' full names, and **Currículo Lattes**), and asks you to fill every gap before proceeding.
2. **Live University Discovery:** Searches official Brazilian public university portals (SIGAA, CAPG, GURI, UTFPR, USP, etc.) for currently open, tuition-free Master's/PhD calls in your field.
3. **Verbatim Edital & Rubric Audit:** Downloads and reads every official Edital PDF verbatim against 8 hard kill-filters (fees/CPF, diploma revalidation, Celpe-Bras/Portuguese rules, in-person exams, eliminatory GPA/POSCOMP formulas) and calculates your exact rubric score so you never waste time on dead ends.
4. **Application Packaging & Lattes Sync:** Merges and verifies PDFs per portal slot, helps keep your Currículo Lattes in sync, drafts tailored *Pré-Projetos* / *Cartas de Intenções*, and prepares referee kits.
5. **Portal Submission & Proof Capture:** Walks through SIGAA, UFSC CAPG, UNIPAMPA GURI, UTFPR, USP, and email submissions while saving confirmation screenshots and official receipts into a master tracker.
6. **Tracking, Appeals, Defense Prep & Visa Letter:** Monitors homologation/result dates, drafts formal Portuguese *recursos* (appeals) if needed, builds oral defense slide decks + Q&A banks, and drafts your post-admission **Carta de Aceite** request.

---

## 2-Minute Setup

### 1. Install the Skill
Unzip `brazil-masters-admissions-skill.zip` into your agent's skills directory:
- **Antigravity / Codex / Universal:** `~/.agents/skills/brazil-masters-admissions/`
- **Claude Code:** `~/.claude/skills/brazil-masters-admissions/`
- **Project-specific:** `<your-workspace>/.agents/skills/brazil-masters-admissions/`

### 2. Connect Google Drive (and Gmail, Optional)
Connect your **Google Drive** plugin/integration so the agent can read your documents folder directly (and optionally **Gmail** if you want the agent to track university replies and send/draft outreach emails).

### 3. Put Your Documents in One Google Drive Folder
Create a folder in Google Drive (e.g., `Brazil Masters Docs`) and drop in whatever you already have:
- Passport bio page (PDF)
- Degree certificate / diploma (**front and back**)
- Complete official transcript (with GPA & credit hours)
- Birth certificate + 3×4 photo
- Currículo Lattes PDF (if you already have one — if not, the agent will guide you!)
- Any papers, work/teaching letters, event certificates, or English/Portuguese test scores

### 4. Start the Agent
Paste this prompt into your AI agent:

> "Use the `brazil-masters-admissions` skill. My documents are in my Google Drive folder `<paste folder link or name>`. Audit my documents, ask me for any missing gaps, and let's find all tuition-free Brazilian public Master's programs I'm eligible for in `<your field>` for `<target intake, e.g., 2027.1>`."

---

## Included Files
- `SKILL.md` — Master 6-phase workflow & strict guardrails
- `references/intake-checklist.md` — Tier 1/2 Google Drive audit + gap-filling interview
- `references/edital-audit-rubric.md` — 8 kill-filters + Brazilian GPA/rubric math guide
- `references/brazil-portals.md` — Portal playbooks (Lattes, SIGAA, CAPG, GURI, UTFPR, email)
- `references/email-and-defense-templates.md` — Referee, English defense, appeal & visa letter templates
- `scripts/audit_docs_folder.py` — Automated document inventory & gap-checker script
