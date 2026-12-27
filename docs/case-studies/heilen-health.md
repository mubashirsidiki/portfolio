[← Back to Projects](../projects/index.md)

# Heilen Health

An automated hospital discharge reconciliation tool built for nursing homes and care facilities. It scans discharge letters, extracts medical changes, classifies medication risk into four tiers, and gives nurses a fast side-by-side approval screen, cutting paperwork time by roughly 34%.

<p style="text-align:center;">
  <img src="https://pub-592b63f1aa3141a791c3816d156128bb.r2.dev/case-studies/heilen-main-preview.png" alt="Heilen Health preview" class="award-frame" style="width:600px; max-width:100%; height:auto; margin:8px auto;">
</p>

---

## What It Does

- **Discharge Letter Extraction:** Reads German hospital letters (*Arztbriefe*) and extracts diagnoses, medication dosages, care orders, and ICD-10 mappings.
- **4-Tier Risk Classification:** Flags every change as **Low** (documentation), **Medium** (new diagnoses), **High** (dosage changes >50%), or **Critical** (new allergies or controlled substances requiring senior sign-off).
- **Verbatim Source Citations:** Links every proposed update directly to the exact sentence in the uploaded discharge letter.
- **Versioned Audit History:** Records every edit, approving nurse, timestamp, and review state for compliance.

---

## How It Works

1. Care staff upload a returning resident's hospital discharge letter.
2. The extraction pipeline pulls structured diagnoses, medications, and instructions in English or German.
3. Proposed updates are compared side by side against the resident's existing care profile and assigned a risk tier.
4. Nurses review highlighted citations and approve or reject updates with one click, updating the immutable audit log.

---

## Architecture

```text
Hospital Discharge Letter
  ↓
[Clinical Extraction & Profile Comparison]
  ↓
[4-Tier Safety Risk Classification]
  ↓
[Side-by-Side Nurse Review with Source Quotes]
  ↓
[Versioned Care Profile & Audit Log]
```

---

## Tech Stack

- **Frontend:** Next.js 16, React 19
- **NLP & Standards:** Clinical NLP extraction, German medical terminology (*Arztbrief*), ICD-10 mapping
- **Localization:** Bilingual UI (English & German)
