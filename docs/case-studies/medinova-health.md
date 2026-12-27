[← Back to Projects](../projects/index.md)

# Medinova Health

A 24/7 AI voice receptionist built for medical clinics. It answers incoming patient calls with zero hold time, books or reschedules appointments straight into the clinic calendar, handles routine questions, and immediately transfers urgent symptoms to on-call doctors.

<p style="text-align:center;">
  <img src="https://pub-592b63f1aa3141a791c3816d156128bb.r2.dev/case-studies/medinova-main-preview.png" alt="Medinova Health preview" class="award-frame" style="width:600px; max-width:100%; height:auto; margin:8px auto;">
</p>

<div class="action-links" style="margin-left:0;">
  <a class="action-btn" href="https://medinova-health.vercel.app/" target="_blank">Live Site</a>
</div>

---

## What It Does

- **24/7 Voice Receptionist:** Handles inbound patient calls around the clock using natural conversational speech with customizable British accent settings and medical safety guardrails.
- **Automated Scheduling:** Books and reschedules appointments in real time and sends automated SMS and email confirmations.
- **Urgent Call Escalation:** Screens calls for urgent clinical symptoms and immediately routes critical callers to live on-call staff.
- **Operations & Cost Monitoring:** Tracks staff shifts, call classifications, intent confidence scores, latency, cost per call in USD, and unresolved queue pressure.

---

## How It Works

1. Inbound patient calls arrive and are picked up immediately without hold queues.
2. The voice agent understands the caller's intent (booking, prescription refill, clinic hours, or urgent symptoms).
3. Routine requests update the clinic schedule and send confirmations automatically; urgent cases escalate straight to clinical staff.
4. Every call logs classification metadata, latency, and spend to an admin dashboard for monitoring.

---

## Architecture

```text
Patient Call
  ↓
[Inbound Telephony]
  ↓
[Voice Agent & Intent Detection]
  → Routine Request → [Calendar Sync & SMS/Email Confirmation]
  → Urgent Symptoms → [Immediate Escalation to On-Call Staff]
  ↓
[Call Logs, Classification & Cost Dashboard]
```

---

## Tech Stack

- **Frontend & Framework:** Next.js 16, React 19
- **Database & ORM:** MongoDB, Prisma ORM
- **Voice & Telephony:** Custom Voice AI models, automated SMS/Email confirmations
- **Compliance & Monitoring:** Built-in latency, cost-per-call, and shift observability
