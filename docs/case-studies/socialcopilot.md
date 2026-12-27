[← Back to Projects](../projects/index.md)

# SocialCopilot

An AI market intelligence and social media content platform that pairs live competitor research (**SocialClaw**) with an automated creative studio (**Autonomous Post Generator**). It turns competitor insights and product links into 7-day or 30-day multi-channel campaigns with captions, graphics, video ads, and a drag-and-drop calendar.

<p style="text-align:center;">
  <img src="https://pub-592b63f1aa3141a791c3816d156128bb.r2.dev/case-studies/socialcopilot-hero-cover-v2.png" alt="SocialCopilot preview" class="award-frame" style="width:600px; max-width:100%; height:auto; margin:8px auto;">
</p>

---

## What It Does

- **SocialClaw (Market Intelligence):** Scans competitor profiles and Google search rankings to build Brand DNA reports (posting cadence, tone, viral triggers) and actionable SEO playbooks.
- **Autonomous Post Generator:** Takes product catalog links and brand guidelines and produces complete multi-day post packages with captions, graphic cards, hashtag sets, and short video ads.
- **Drag-and-Drop Calendar:** Lets teams preview, reschedule, and approve posts across Instagram, Facebook, LinkedIn, X, TikTok, YouTube, and Pinterest.
- **Multi-Tenant Governance:** Manages team approvals, OAuth refresh tokens, and platform rate limits.

---

## How It Works

1. SocialClaw analyzes competitor accounts and search rankings to surface peak engagement windows and winning topics.
2. Those insights feed straight into the Autonomous Post Generator alongside product URLs and brand voice rules.
3. The studio generates tailored captions, image cards, and short promotional video ads.
4. Teams arrange and approve posts inside the editorial calendar for multi-channel publishing.

---

## Architecture

```text
Competitor Profiles & Search Trends
  ↓
[Market Intelligence Hub]
  ↓
[Brand DNA & Topic Playbook]
  ↓
[Autonomous Content & Video Ad Studio]
  ↓
[Approval Calendar & Multi-Channel Publishing]
```

---

## Tech Stack

- **Frontend:** Next.js 16, React 19
- **AI Media & Research:** Kling, Google Gemini, Bright Data (scraping & SERP)
- **Channels:** Instagram, Facebook, LinkedIn, X (Twitter), TikTok, YouTube, Pinterest
