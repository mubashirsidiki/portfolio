[← Back to Projects](../projects/index.md)

# Sentence Similarity Analysis

A side-by-side comparison of two ways to measure sentence similarity in NLP: a pretrained **BGE-M3** transformer model and a custom **Siamese BiLSTM** neural network. I applied it to a simple question using 2024 Rotten Tomatoes box office movies: do critics and audiences actually disagree as much as people say they do?

<div class="action-links" style="margin-left:0;">
  <a class="action-btn" href="https://github.com/mubashirsidiki/sentence_similarity" target="_blank">View on GitHub</a>
</div>

---

## What It Covers

- **Rotten Tomatoes Consensus Study:** Compares the audience consensus against the critics consensus for **17** top 2024 box office movies (`audience_vs_critic_pronoun.csv` → `final.csv`).
- **Pretrained Transformer (Zero-Shot):** Embeds each pair with **BGE-M3** (1024-dimensional vectors), computes cosine similarity, and maps scores to **Strong** (`>= 0.7`), **Moderate** (`>= 0.5`), or **Weak** (`< 0.5`).
- **Custom Siamese Network:** Trains a bidirectional LSTM network with Word2Vec embeddings on **193** labeled sentence pairs (`sentences.csv`) to see how a from-scratch model compares on small data.

---

## How It Works

1. **Transformer Pipeline:** Encoded the cleaned audience and critic consensus texts with BGE-M3, measured cosine similarity, binned the scores into Strong/Moderate/Weak, and compared those labels against GPT judgments.
2. **Siamese BiLSTM Pipeline:** Tokenized sentence pairs, mapped words to 50-dim Word2Vec embeddings, passed both sentences through a shared bidirectional LSTM (50 units, 17% dropout) and Dense layer (50 units, 25% dropout), and trained with early stopping.
3. **Evaluation:** Compared both approaches on sanity-check sentence pairs and checked whether critics and audiences diverged meaningfully across the 17 films.

---

## Key Findings

- **Critics and audiences mostly agree:** Across the 17 movies, BGE-M3 cosine similarity ranged from **0.536** (*Bob Marley: One Love*) to **0.799** (*Argylle*), with a mean of **0.665**. Zero movies fell into the Weak bucket (**13 Moderate**, **4 Strong**).
- **Strong model agreement:** GPT assigned **15 Moderate** and **2 Strong** labels, matching the BGE-M3 threshold buckets on **13 out of 17** movies (76.5%).
- **Pretrained beats from-scratch on small data:** The Siamese BiLSTM plateaued at **~47% validation accuracy** and stopped early from overfitting because 193 sentence pairs is far too small for learning semantic representations from scratch.

| Aspect | BGE-M3 Transformer | Siamese BiLSTM |
| --- | --- | --- |
| **Setup** | Pretrained (zero-shot) | Custom BiLSTM + 50-dim Word2Vec |
| **Training Data** | None needed | 193 labeled sentence pairs |
| **Performance** | Clear semantic separation | ~47% validation accuracy |
| **Example: "bad day" vs "terrible today"** | 0.798 (Strong) | 0.500 (Weak) |
| **Example: "bad day" vs "so much fun"** | 0.638 (Moderate) | 0.492 (Weak) |

---

## Tech Stack

- **Transformer & Analysis:** Python, `sentence-transformers` (BGE-M3), OpenAI API, pandas, NumPy, Matplotlib, Seaborn
- **Siamese Network:** TensorFlow, Keras, Gensim (Word2Vec), TensorBoard
- **Workflow:** Jupyter Notebooks
