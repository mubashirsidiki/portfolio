[← Back to Projects](../projects/index.md)

# Urdu Nastaliq Blind Spot in Vision-Language Models

A systematic evaluation of **Qwen3-VL-2B-Instruct** on real bilingual Pakistani restaurant menus (English side by side with Urdu Nastaliq). Built for the **Fatima Fellowship Technical Challenge: Blind Spots of Frontier Models**.

<p style="text-align:center;">
  <img src="../../assets/images/projects/urdu-nastaliq-banner.jpg" alt="Urdu Nastaliq Blind Spot in Vision-Language Models banner" class="award-frame" style="width:600px; max-width:100%; height:auto; margin:8px auto;">
</p>

<div class="action-links" style="margin-left:0;">
  <a class="action-btn" href="https://github.com/mubashirsidiki/blind-spots" target="_blank">View on GitHub</a>
</div>

---

## Why This Matters

Urdu is spoken by over 230 million people, and in Pakistan it is printed almost exclusively in **Nastaliq**, not flat Arabic Naskh. Diagonal slanted baselines (30° to 45°), vertically stacked ligatures, and contextual glyph tiers break standard OCR pipelines and benchmarks (DocVQA, OCRBench, CC-OCR-Bench) that test mostly horizontal Naskh.

---

## Benchmark Results

Evaluated **Qwen3-VL-2B-Instruct** (2B params, `bfloat16`) on **58 core restaurant dishes** across pages 2 to 5 from Noorani Kabab House in Karachi (60 annotated items total including page 1 notices):

| Metric | English (Latin) | Urdu (Nastaliq) | Disparity |
| --- | :---: | :---: | :---: |
| **Exact Match Accuracy** | 98.3% (57/58) | 1.7% (1/58) | -96.6% drop |
| **Character Error Rate (CER)** | 0.0010 | 0.5901 | 590.1× higher |
| **Word Error Rate (WER)** | 0.0057 | 0.9368 | 164.4× higher |
| **Price Accuracy** | 100.0% (58/58) | N/A | Full coverage |

Across all 60 items (including page 1 notices), English stays at 98.3% exact match (CER `0.0010`) and Urdu stays at 1.7% (CER `0.5825`), a **582.5×** error disparity.

---

## Failure Modes Found

1. **Ligature Fracturing:** Fixed 16×16 ViT patches slice diagonal, vertically stacked word clusters across disconnected visual tokens, producing unrelated words.
2. **Phonetic Back-Transliteration:** When visual confidence in the Urdu column drops, the decoder reads the English column instead and spells the English words phonetically in Arabic script.
3. **Consonant & Dot Substitutions:** Misreads Urdu-specific retroflex characters and diacritic dot patterns.

---

## Proposed Fixes

- **Data Curation:** Generate paired synthetic Nastaliq document corpora using Nastaliq rendering engines (e.g., Jameel Noori Nastaleeq, Mehr Nastaliq) across slants, lighting, and camera angles.
- **Diagonal-Aware Tokenization:** Extend spatial positional encoding (such as Interleaved-MRoPE) to follow cascading diagonal baselines instead of rigid Cartesian grids.
- **Cross-Script Attention Regularization:** Apply spatial masking or attention penalties during fine-tuning so bilingual layouts decode Urdu from Urdu visual tokens instead of leaking from the English column.

---

## Tech Stack

- **Model & Inference:** Qwen3-VL-2B-Instruct, PyTorch (`bfloat16`), CUDA (tested on RTX 4060 8GB)
- **Evaluation:** Python 3.10+, Levenshtein distance & DP alignment, Jupyter Notebook, `uv`
