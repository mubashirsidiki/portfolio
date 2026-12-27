[← Back to Projects](../projects/index.md)

# AI Esports Video Analytics Platform

Reviewing raw esports VODs by hand takes hours. This platform ingests gameplay footage, finds highlight moments like kill cams and scope events, reads in-game scoreboards via OCR, and surfaces the clips and stats in a dashboard for teams, tournament organizers, and content creators.

---

## What It Does

- **Kill Cam & Scope Detection:** Uses custom-trained Ultralytics YOLO models plus edge/contour checks to locate highlight timestamps.
- **Scoreboard OCR:** Extracts scoreboard text with Google Cloud Vision API and optionally uses OpenAI GPT models to parse, validate, or summarize the output.
- **Video Preprocessing:** Normalizes incoming clips with FFmpeg and OpenCV (MP4, 360p, 10fps, grayscale, Canny edge detection) so inference handles inconsistent upload quality.
- **Cloud Storage & Dashboard:** Stores raw and processed media in AWS S3 and lets users upload videos, check results, and download highlights from a React dashboard.

---

## How It Works

1. A user uploads gameplay footage through the React (Vite + TypeScript) dashboard.
2. NestJS saves the raw video to AWS S3 and triggers the FastAPI AI service.
3. FastAPI standardizes the video with FFmpeg and OpenCV, then runs custom YOLO models along with `Canny` and `findContours` to find kill cams and scopes.
4. Scoreboard frames are sent to Google Cloud Vision for OCR, with OpenAI GPT available for cleanup and validation.
5. Processed clips and extracted data go back to S3, metadata is written via TypeORM, and the user gets notified when results are ready.

AI processing runs as its own FastAPI service with background jobs so heavy video work stays decoupled from the NestJS API.

---

## Architecture

```text
User
  ↓
Frontend
  ↓ (uploads video, requests results)
Backend
  ↓ (stores file, triggers AI)
AI Service
  → Preprocess video
  → Detect highlights
  → Extract scoreboard
  → Summarize/validate
  ↓
Cloud Storage (stores processed files)
  ↓
Backend (updates DB, notifies user)
  ↓
Frontend (displays results, allows downloads)
```

---

## Tech Stack

- **Frontend:** React (TypeScript), Vite, Material UI, Redux, React Router
- **Backend:** NestJS (TypeScript), TypeORM, AWS SDK (S3)
- **AI/ML:** FastAPI (Python), OpenCV, FFmpeg, PyTorch, ONNX, OpenVINO, Ultralytics YOLO, Google Cloud Vision API, OpenAI API
- **Infrastructure:** Docker Compose (local dev), Helm & Kubernetes, AWS S3
