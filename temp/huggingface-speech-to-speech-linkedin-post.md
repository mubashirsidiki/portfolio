# LinkedIn Post: Hugging Face `speech-to-speech` Contributions

Ready to copy-paste. Based on your 3 merged PRs (`#340`, `#341`, `#342`) in `huggingface/speech-to-speech` (+866 / -14 lines across 18 files).

---

## 1. Main Post (Copy & Paste)

```text
3 merged PRs in huggingface/speech-to-speech. 866 lines added across 18 files.

It started with a 2-line Windows install fix in July.

uv sync was crashing because qwentts-cpp-python==0.3.0 had no pre-built Windows wheel. Gating the ggml extra to Linux unblocked Windows installs while leaving Linux and macOS untouched (PR #340).

In August, I integrated Supertonic as an optional local TTS backend (PR #342):
A 99M-parameter ONNX model covering 31 languages, wired with 44.1 kHz to 16 kHz resampling, EndOfResponse handling, and benchmark hooks.

In October, I added KittenTTS as a CPU ONNX backend (PR #341).
That one caught a real edge case during testing.

Character-based chunking was breaking on a 380-character acronym-heavy sentence. After phonemization, it expanded to 592 tokens and overflowed the model's 512-position limit.

I wrote a token-aware adapter that measures prepared phoneme tokens and splits only oversized chunks. That same sentence now runs cleanly in two calls of 310 and 286 tokens, passing 2,882 tests and mypy across 144 files.

Most open-source contributions start small. Fix the install error that actually blocked you, then keep going.

Big thanks to @Andrés Marafioti and @Hugging Face for reviewing and merging these (and to @Ali Tavallaie for the review on PR #341).

If you work on voice AI, what is the weirdest TTS edge case you have hit in production?

P.S. Direct links to all 3 merged PRs are in the first comment below.

#OpenSource #VoiceAI
```

*(Note: LinkedIn only triggers real tags when you type `@` and pick the person/company from the dropdown. Remove any `@` tags for people who don't appear in the dropdown or turn them into plain names.)*

---

## 2. Alternate Hooks (Optional Line 1 Swaps)

- **Debugging / Edge-case opener (`F9`):**
  `A 380-character sentence quietly broke a 512-token TTS limit after phonemization.`
- **Humility opener (`F16`):**
  `My contributions to Hugging Face's speech-to-speech started with a 2-line Windows install fix.`

---

## 3. First Comment (Post Right After Publishing)

```text
Here are all 3 merged PRs in huggingface/speech-to-speech:

• PR #340 (Windows install fix for faster-qwen3-tts): https://github.com/huggingface/speech-to-speech/pull/340
• PR #342 (Supertonic ONNX TTS backend, 99M params, 31 languages): https://github.com/huggingface/speech-to-speech/pull/342
• PR #341 (KittenTTS CPU ONNX backend + token-aware chunking): https://github.com/huggingface/speech-to-speech/pull/341
```

---

## 4. Hashtags

**Recommended (2 hashtags max for 2026 reach):**
- `#OpenSource`
- `#VoiceAI`

**Optional swaps (pick at most 2-3 total):**
- `#HuggingFace`
- `#TextToSpeech`
- `#AIEngineering`
- `#Python`
- `#ONNX`

---

## 5. Who to Tag (Verified from GitHub)

| Who | Role on Your PRs | Where to Tag |
| :--- | :--- | :--- |
| **Andrés Marafioti** (`andimarafioti`, Hugging Face) | Reviewed & merged **all 3 PRs** (`#340`, `#341`, `#342`) | **Primary tag** in the thank-you line |
| **Hugging Face** (`@Hugging Face` company page) | Repo owner (`huggingface/speech-to-speech`) | **Primary tag** in the thank-you line |
| **Ali Tavallaie** (`tavallaie`) | Reviewed **PR #341** (KittenTTS) | Thank-you line (secondary) |
| **Supertone** (company page, `supertone-inc/supertonic`) | Creators of Supertonic TTS (PR `#342`) | Optional in the first comment |
| **KittenML** (if on LinkedIn) | Creators of KittenTTS (PR `#341`) | Optional in the first comment |

**Tagging tip:** Keep it to **2-3 tags max** in the post body. If someone you tag doesn't engage, LinkedIn slightly dampens reach on over-tagged posts, so tagging the actual reviewer (`Andrés Marafioti`), `Hugging Face`, and `Ali Tavallaie` (who literally reviewed your code) is the cleanest, highest-signal choice.

---

## 6. Posting Checklist

- **Best window:** Tue / Wed / Thu, `7:30 – 9:00 AM` local time
- **Links:** Keep all GitHub URLs in the **first comment**, not the post body
- **Visual (optional):** A clean screenshot of your 3 merged PRs on GitHub (`Merged` purple badges) performs well with build-log posts
