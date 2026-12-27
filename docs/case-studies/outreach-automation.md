[← Back to Projects](../projects/index.md)

# Cold Outreach Automation

An automated local lead generation and multi-channel outreach engine built with three decoupled **n8n** workflows. It discovers local businesses on Google Maps, enriches verified owner contacts from their websites, and runs personalized email, SMS, and conversational AI voice call follow-ups with live status tracking.

<p style="text-align:center;">
  <img src="https://pub-592b63f1aa3141a791c3816d156128bb.r2.dev/case-studies/outreach-automation-main-preview.png" alt="Cold Outreach Automation preview" class="award-frame" style="width:600px; max-width:100%; height:auto; margin:8px auto;">
</p>

---

## What It Does

- **Flow 1 (Scrape & Enrich):** Searches Google Maps by category and location, then crawls business websites to pull verified email addresses and phone numbers.
- **Flow 2 (Email & SMS):** Dispatches personalized emails and automated SMS messages in parallel.
- **Flow 3 (AI Voice Calls):** Triggers natural outbound AI phone calls with dynamic variables like business name and contact email.
- **Live Funnel Tracking:** Syncs every lead's stage (`new`, `email_sent`, `sms_sent`, `called`) into a central tracker and dashboard.

---

## How It Works

1. Target niche and city inputs launch the discovery flow to collect local business listings.
2. Each business website is scraped to enrich verified owner emails and phone numbers.
3. Outreach branches automatically across personalized email, SMS, and AI voice calls.
4. Status updates write back to the CRM sheet after each touchpoint so the sales funnel stays current.

---

## Architecture

```text
Location & Niche Query
  ↓
[Flow 1: Business Discovery & Contact Enrichment]
  ↓
[Flow 2: Email & SMS Dispatch] + [Flow 3: AI Voice Calls]
  ↓
[Live Sales Funnel & Status Tracker]
```

---

## Tech Stack

- **Orchestration:** n8n SDK & workflows
- **Discovery & Scraping:** Google Places API, Firecrawl
- **Outreach Channels:** Gmail API, Twilio SMS, Vapi AI
- **CRM Sync:** Google Sheets
