[← Back to Projects](../projects/index.md)

# AI Interview Voice Analysis Platform

A Python voice-analysis pipeline built for job seekers, career coaches, and HR teams. Give it a recorded `.wav` interview answer and it denoises the audio, pulls acoustic metrics from Praat, runs speech-feature models, transcribes what was said, and generates feedback on pacing and vocal cues like confidence or nervousness.

---

## What It Does

- **Noise Removal:** Cleans noisy real-world recordings using the Mayavoz DCCRN model before analysis runs.
- **Acoustic & Prosodic Metrics:** Measures syllable count, pauses, speech rate, articulation, and pitch statistics via Praat and Parselmouth.
- **Emotion, Mood & Pronunciation Cues:** Combines Wav2Vec2 representations with Praat acoustic features and statistical models to estimate confidence, nervousness, excitement, calmness, pronunciation quality, and gender/mood.
- **Speech-to-Text Transcription:** Transcribes responses with PocketSphinx or the Google Web Speech API so users can read what they said alongside the metrics.

---

## How It Works

Each stage lives in its own Python module, passing either disk files or in-memory audio, TextGrids, and DataFrames to the next step:

1. The user supplies a `.wav` recording.
2. `Mayamodel.enhance` strips background noise.
3. `MyVoiceAnalysis` invokes Praat scripts through Parselmouth and parses segmentation with `praatio` to output prosodic and acoustic metrics as DataFrames.
4. `Wav2Vec2Model` (from Hugging Face Transformers) extracts deep speech features for downstream emotion and pronunciation scoring.
5. PocketSphinx or Google's Web Speech API generates the transcript.
6. The final report pairs quantitative numbers (pause counts, pitch variability) with short qualitative notes and the full transcript.

Using open-source, pre-trained models alongside Praat kept development fast while letting individual stages be swapped out without rewriting the pipeline.

---

## Architecture

```text
User
  ↓
[Upload/Record Audio]
  ↓
[Noise Removal]
  ↓
[Speech Feature Extraction]
  ↓
[AI Analysis]
  ↓
[Speech-to-Text]
  ↓
[Results Aggregation]
  ↓
[User Receives Feedback & Report]
```

---

## Tech Stack

- **Core & Signal Processing:** Python 3.11, Praat, Parselmouth, `praatio`, pandas, NumPy, SciPy
- **AI/ML & Speech:** Wav2Vec2 (Hugging Face Transformers), Mayavoz (DCCRN), SpeechRecognition, PocketSphinx
- **Tooling:** Poetry, Jupyter Notebooks
