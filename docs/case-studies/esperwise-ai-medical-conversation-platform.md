[← Back to Projects](../projects/index.md)

# EsperWise: AI Medical Conversation Platform

A serverless AWS web app that turns recorded or uploaded patient-clinician audio into structured clinical notes, transcripts with evidence mapping, and extracted medical codes using Amazon Transcribe Medical (HealthScribe) and Comprehend Medical.

---

## What It Does

- Lets clinicians upload audio files or record conversations directly in the browser, with language and audio settings.
- Transcribes audio and generates structured clinical notes with evidence mapping via Amazon Transcribe Medical (HealthScribe).
- Extracts medical entities, conditions, medications, and ontology codes (ICD-10, SNOMED CT, RxNorm) using Amazon Comprehend Medical.
- Generates audio via Amazon Polly for text-to-speech.
- Stores all audio and results in Amazon S3 with IAM access controls and Cognito authentication (no traditional database).

---

## How It Works

Users sign in through Amazon Cognito, then upload or record a conversation directly to S3 to kick off an asynchronous HealthScribe job. Because there's no database, job metadata is tracked using job names and S3 object keys.

The React frontend polls job status until HealthScribe finishes writing the transcript, segmented clinical notes, and evidence links back to S3. Users browse processed jobs in the dashboard and open any job to view the full transcript, notes, and download options. From there, users can trigger an optional Amazon Comprehend Medical pass to extract ICD-10, SNOMED CT, and RxNorm codes.

AWS Amplify handles deployment, authentication, and resource wiring. Custom AWS Lambda functions handle backend tasks like enabling S3 bucket logging, while fine-grained IAM roles restrict access to sensitive health data. React components are lazy-loaded to keep the UI snappy.

---

## Architecture

```text
User -> Web App
  -> User Authentication
  -> Upload or Record Audio
    -> Audio File -> Cloud Storage
    -> Trigger Transcription & Clinical Notes Job
      -> Transcript + Clinical Notes + Evidence Mapping -> Cloud Storage
    -> (Optional) Medical Entity Extraction
      -> Entities + ICD-10 / SNOMED CT / RxNorm Codes -> Cloud Storage
  -> Frontend polls job status
  -> Display transcript, notes, insights, and downloads
```

---

## Tech Stack

- **Frontend:** ReactJS (TypeScript), Cloudscape Design System, Vite
- **Backend & Cloud:** AWS Amplify, Amazon Cognito, AWS Lambda, Amazon S3, AWS IAM
- **AI/ML:** Amazon Transcribe Medical (HealthScribe), Amazon Comprehend Medical, Amazon Polly
