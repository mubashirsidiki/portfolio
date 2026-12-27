[← Back to Projects](../projects/index.md)

# OrythAI

An automated local SEO discovery, audit, and outreach platform built for agencies and sales teams. It turns manual prospecting into a resumable 5-step **Lead Hunt** wizard that finds local businesses, runs technical SEO audits, generates shareable 1-page report cards, and launches multi-channel outreach.

<p style="text-align:center;">
  <img src="https://pub-592b63f1aa3141a791c3816d156128bb.r2.dev/case-studies/orythai-main-preview.png" alt="OrythAI preview" class="award-frame" style="width:600px; max-width:100%; height:auto; margin:8px auto;">
</p>

---

## What It Does

- **5-Step Resumable Lead Hunt:** Users define a business category and region (e.g., *"Dentists in Austin, TX"*), save drafts, and resume campaigns anytime.
- **Automated Technical Audits:** Evaluates website speed, mobile responsiveness, schema markup, and Google Map Pack visibility to produce a 0 to 100 SEO health score.
- **Shareable 1-Page Reports:** Generates client-ready audit summaries highlighting concrete improvement opportunities.
- **Dynamic Outreach Studio:** Launches email and SMS campaigns with dynamic placeholders (`{business_name}`, `{website}`, `{score}`, `{opportunity}`).

---

## How It Works

1. Initiate a hunt with a target niche and location.
2. Pull local business listings, clean contact details, and filter by rating and category.
3. Run automated technical SEO and mobile audits on qualified prospects.
4. Score every site from 0 to 100 and build shareable 1-page audit reports.
5. Customize outreach templates with live audit variables and dispatch email/SMS campaigns.

---

## Architecture

```text
Niche & Location Input
  ↓
[Business Discovery & Qualification]
  ↓
[Automated Technical SEO & Mobile Audit]
  ↓
[0 to 100 Score & 1-Page Report Card]
  ↓
[Dynamic Email & SMS Outreach Studio]
```

---

## Tech Stack

- **Frontend:** Next.js 16, React 19
- **Backend:** FastAPI, Python, Pydantic v2
- **Database:** MongoDB, Beanie ODM
- **Features:** Automated SEO auditing, dynamic email & SMS template engine
