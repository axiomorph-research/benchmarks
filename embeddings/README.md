# Compact Dense Text Embeddings (`MTEB(eng, v2)`)

**Organization:** `axiomorph-research`  
**Benchmark Suite:** Official 41-task [`MTEB(eng, v2)`](https://huggingface.co/spaces/mteb/leaderboard) (`mteb 2.28.6`)  
**Benchmark Hub:** [`axiomorph-research/benchmarks`](https://github.com/axiomorph-research/benchmarks)  
**Contact:** `evals@axiomorph-research.org`

Standard drop-in dense `SentenceTransformer` checkpoints (`safetensors`, `trust_remote_code=False`, zero custom kernels, no additional MTEB benchmark data beyond each base model's declared training datasets) verified across all **41 official `MTEB(eng, v2)` tasks**. Click any model's **Report** link for full 7-category breakdowns, per-task ledgers, and reproduction code.

---

## 1. Public Releases (41/41 Official `MTEB(eng, v2)`)

| Model | Base Family | Total / Active Params | Context | Mean (Task) | Mean (Type) | Retrieval (10) | Upstream MTEB Status & Report |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| [**`Axiomorph-Qwen3-Embedding-8B-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-Embedding-8B-v1) *(Apache-2.0, `7.57B` Quality Tune-Up, MRL)* | `Qwen/Qwen3-Embedding-8B` | **`7.57B`** / `6.95B` | `32K` | **`74.61`** | **`68.40`** | **`67.14`** | [Report](models/qwen3-embedding-8b-v1.md) · [JSON](mteb_eng_v2_qwen3_embedding_8b_v1_summary.json) · `11/11` fmt-invariance (`99.95%`) · `MRL 256–4096` · [`mteb#6468`](https://github.com/embeddings-benchmark/mteb/pull/6468) *(merged)* · [`results#944`](https://github.com/embeddings-benchmark/results/pull/944) *(open)* |
| [**`Axiomorph-OpenSearch-Embed-499M-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-OpenSearch-Embed-499M-v1) *(Apache-2.0, `<=500M`)* | `opensearch-project/opensearch-neural-embed-v1` | **`498.79M`** / `343.48M` | `8K` | **`71.23`** | **`65.66`** | **`59.91`** | [Report](models/opensearch-embed-499m-v1.md) · [JSON](mteb_eng_v2_opensearch_embed_499m_v1_summary.json) · `PairCls 87.56` · `Summ 33.80` · `1.07×` faster · [`mteb#6380`](https://github.com/embeddings-benchmark/mteb/pull/6380) + [`results#934`](https://github.com/embeddings-benchmark/results/pull/934) *(**both merged**)* |
| [**`Axiomorph-Harrier-250M-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-Harrier-250M-v1) *(MIT)* | `microsoft/harrier-oss-v1-270m` | `249.85M` / **`82.08M`** | `32K` | **`67.09`** | **`62.09`** | **`54.27`** | [Report](models/harrier-250m-v1.md) · [JSON](mteb_eng_v2_harrier250m_summary.json) · [`mteb#6295`](https://github.com/embeddings-benchmark/mteb/pull/6295) + [`results#926`](https://github.com/embeddings-benchmark/results/pull/926) *(**both merged**)* |
| [**`Axiomorph-EmbeddingGemma2-99M-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-EmbeddingGemma2-99M-v1) *(Apache-2.0, Multimodal)* | `google/embeddinggemma-2` | `233.25M` / **`99.04M`** | `8K` | **`65.53`** | **`61.45`** | `50.45` | [Report](models/embeddinggemma2-99m-v1.md) · [JSON](mteb_eng_v2_embeddinggemma2_99m_v1_summary.json) · `MIEB-5 67.88` · `SyntheticText2SQL 62.27` · [`mteb#6368`](https://github.com/embeddings-benchmark/mteb/pull/6368) + [`results#932`](https://github.com/embeddings-benchmark/results/pull/932) *(**both merged**)* |
| [**`Axiomorph-BGE-Base-99M-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-BGE-Base-99M-v1) *(MIT)* | `BAAI/bge-base-en-v1.5` | **`99.15M`** / `75.71M` | `512` | **`64.95`** | **`60.57`** | `53.78` | [Report](models/bge-base-99m-v1.md) · [JSON](mteb_eng_v2_sub100m_summary.json) · [`mteb#6274`](https://github.com/embeddings-benchmark/mteb/pull/6274) + [`results#922`](https://github.com/embeddings-benchmark/results/pull/922) *(**both merged**)* |
| [**`Axiomorph-Arctic-Embed-99M-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-Arctic-Embed-99M-v1) *(Apache-2.0)* | `Snowflake/snowflake-arctic-embed-m-v1.5` | **`99.15M`** / `75.71M` | `512` | **`60.99`** | **`56.86`** | **`56.97`** | [Report](models/arctic-embed-99m-v1.md) · [JSON](mteb_eng_v2_sub100m_summary.json) · [`mteb#6274`](https://github.com/embeddings-benchmark/mteb/pull/6274) + [`results#922`](https://github.com/embeddings-benchmark/results/pull/922) *(**both merged**)* |

*Reference baselines (`mteb 2.28.6` / live MTEB): `Qwen/Qwen3-Embedding-8B` (`7.57B`, paired 6-cat `74.23` vs. Axiomorph `74.37`) · `opensearch-project/opensearch-neural-embed-v1` (`597.9M` / `442.6M` active) `73.77` Task / `67.73` Type · `KaLM-mini-v2.5` (`494.0M`) `71.29` Task / `65.31` Type · `google/embeddinggemma-2` (`271.0M` / `136.8M` active) `67.53` Task / `63.16` Type · `microsoft/harrier-oss-v1-270m` (`268.1M` / `100.3M` active) `67.77` Task / `62.09` Type · `codefuse-ai/F2LLM-v2-160M` (`159.2M` / `62.1M` active) `65.97` Task / `60.85` Type (`65.17` live) · `BAAI/bge-base-en-v1.5` (`109.5M`) `65.27` Task / `60.89` Type · `Snowflake/snowflake-arctic-embed-m-v1.5` (`109.5M`) `61.29` Task / `58.01` Retrieval.*

---

## Verification, Provenance & Reproduction

- **Strict Adaptation Separation:** All adaptation/calibration data is drawn strictly from public non-MTEB corpora (`WikiText-2`, `MultiNLI`, `AI2-ARC`, `BoolQ` train splits); inherited upstream base-model training datasets are transparently declared in each model's `ModelMeta`.
- **100% Independently Verifiable Drop-In Checkpoints:** Standard Hugging Face `SentenceTransformer` `safetensors` (`trust_remote_code=False`), reproducible verbatim with official `mteb.evaluate(...)` at full native context length.

```python
import mteb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("axiomorph-research/Axiomorph-BGE-Base-99M-v1", trust_remote_code=False)
benchmark = mteb.get_benchmark("MTEB(eng, v2)")
results = mteb.evaluate(model, tasks=benchmark.tasks, encode_kwargs={"batch_size": 128, "normalize_embeddings": True})
```

---

## Acknowledgments

- **Alibaba Qwen (`Qwen/Qwen3-Embedding-8B`)**, **OpenSearch Project (`opensearch-project/opensearch-neural-embed-v1`)**, **Google (`google/embeddinggemma-2`)**, **Microsoft (`microsoft/harrier-oss-v1-270m`)**, **BAAI (`BAAI/bge-base-en-v1.5`)**, and **Snowflake AI Research (`Snowflake/snowflake-arctic-embed-m-v1.5`)** for open MIT / Apache-2.0 base models.
- **MTEB Authors (`embeddings-benchmark/mteb`)** for the standardized 41-task `MTEB(eng, v2)` benchmark suite and open evaluation harness.

## Citation

```bibtex
@misc{axiomorph_embeddings_2026,
  author    = {Melcher, Dan and {Axiomorph Research}},
  title     = {{Axiomorph Research: Compact Dense Text Embedding Checkpoints Evaluated on MTEB(eng, v2)}},
  year      = {2026},
  publisher = {GitHub},
  url       = {https://github.com/axiomorph-research/benchmarks/tree/main/embeddings},
  license   = {MIT / Apache-2.0}
}
```

## License & Attribution

- `Axiomorph-Qwen3-Embedding-8B-v1`: Derived from `Qwen/Qwen3-Embedding-8B` under the **Apache License 2.0**.
- `Axiomorph-OpenSearch-Embed-499M-v1`: Derived from `opensearch-project/opensearch-neural-embed-v1` under the **Apache License 2.0**.
- `Axiomorph-EmbeddingGemma2-99M-v1`: Derived from `google/embeddinggemma-2` under the **Apache License 2.0**.
- `Axiomorph-Harrier-250M-v1`: Derived from `microsoft/harrier-oss-v1-270m` under the **MIT License**.
- `Axiomorph-BGE-Base-99M-v1`: Derived from `BAAI/bge-base-en-v1.5` under the **MIT License**.
- `Axiomorph-Arctic-Embed-99M-v1`: Derived from `Snowflake/snowflake-arctic-embed-m-v1.5` under the **Apache License 2.0**.
