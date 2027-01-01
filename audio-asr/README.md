# Speech & Audio ASR (`audio-asr/`)

**Organization:** `axiomorph-research`  
**Benchmark Suites:** Official `openslr/librispeech_asr` (`test.clean` `2,620` utterances + `test.other` `2,939` utterances) and `google/fleurs` multilingual evaluation splits (`en_us`, `ru_ru`, `uk_ua`, `es_419`, `it_it`, `pt_br`)  
**Benchmark Hub:** [`axiomorph-research/benchmarks`](https://github.com/axiomorph-research/benchmarks)  
**Contact:** `evals@axiomorph-research.org` · `feedback@axiomorph-research.org`

Standalone open-weight `ONNX`, native Apple Silicon `MLX`, and compact edge `4D-RVQ` speech recognition packages (`MIT` / `Apache-2.0`, zero PyTorch dependency at inference) evaluated on standard public ASR splits against unmodified upstream baselines.

---

## 1. Cross-CPU ONNX: `Axiomorph-Whisper-Large-v3-Turbo-ONNX`

- **Hugging Face:** [`axiomorph-research/Axiomorph-Whisper-Large-v3-Turbo-ONNX`](https://huggingface.co/axiomorph-research/Axiomorph-Whisper-Large-v3-Turbo-ONNX) (`MIT`, derived from `openai/whisper-large-v3-turbo`, `809M`)
- **Runtime:** Pure `onnxruntime` CPU (`onnx_q4` `1,303.2 MB` and `onnx_int8` `1,628.0 MB` self-contained 3-file bundles; zero external `.data` files)

Full `5,559`-utterance paired evaluation on `openslr/librispeech_asr` (`test.clean` + `test.other`) plus `100`-utterance `google/fleurs` language identification, `0 dB` noise stress, and long-form repetition audit (`gzip < 2.4`) across both **AMD EPYC** and **Intel Xeon** CPUs:

| Model / Variant | Runtime Hardware | Footprint | `LibriSpeech test.clean` WER | `LibriSpeech test.other` WER | Mean WER | `FLEURS` Lang-ID | Long-Form RTFx | HF Release |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| *Upstream `openai/whisper-large-v3-turbo` (`FP16`)* | GPU Reference | `1,618 MB` | `2.30%` | `4.34%` | `3.32%` | `100%` | Reference | Upstream |
| [**`Axiomorph-Whisper-Large-v3-Turbo-ONNX` (`onnx_q4`)**](https://huggingface.co/axiomorph-research/Axiomorph-Whisper-Large-v3-Turbo-ONNX) | Intel Xeon CPU | **`1,303.2 MB`** | `2.36%` | **`4.28%`** | **`3.32%`** | **`100%`** | `6.12x` RT | [Public HF](https://huggingface.co/axiomorph-research/Axiomorph-Whisper-Large-v3-Turbo-ONNX) |
| [**`Axiomorph-Whisper-Large-v3-Turbo-ONNX` (`onnx_int8`)**](https://huggingface.co/axiomorph-research/Axiomorph-Whisper-Large-v3-Turbo-ONNX) | AMD EPYC CPU | `1,628.0 MB` | **`2.22%`** | `4.39%` | **`3.31%`** *(cures naive AMD `136.23%` collapse)* | **`100%`** | `8.24x` RT | [Public HF](https://huggingface.co/axiomorph-research/Axiomorph-Whisper-Large-v3-Turbo-ONNX) |
| [**`Axiomorph-Whisper-Large-v3-Turbo-ONNX` (`onnx_int8`)**](https://huggingface.co/axiomorph-research/Axiomorph-Whisper-Large-v3-Turbo-ONNX) | Intel Xeon CPU | `1,628.0 MB` | `2.30%` | `4.42%` | `3.36%` | **`100%`** | **`11.50x` RT** | [Public HF](https://huggingface.co/axiomorph-research/Axiomorph-Whisper-Large-v3-Turbo-ONNX) |

*(Additional cross-CPU evaluations on `5-minute` continuous audio verified `gzip` repetition ratios of `1.93-1.96 < 2.4` across both AMD EPYC 7543 and Intel Xeon Gold 6240R with `0 dB` noise WER `6.81%` on `onnx_q4`.)*

---

## 2. Native Apple Silicon MLX: `Axiomorph-TinyASR-*-MLX` (Multilingual Packs)

Native pure-`mlx` (`safetensors` + `config.json` + `tokens.json`) Apple Silicon ports derived directly from `Apache-2.0` `TelegramMessenger/TinyASR` `FP32` checkpoints, shipping both `FP16` and compact mixed `4-bit`/`8-bit` (`g64`) weights with beam-4 decoding parity and `0` empty transcripts across `600` real utterances per pack:

- **Slavic + English Pack:** [`axiomorph-research/Axiomorph-TinyASR-en-ru-uk-MLX`](https://huggingface.co/axiomorph-research/Axiomorph-TinyASR-en-ru-uk-MLX) (`Apache-2.0`, `en`, `ru`, `uk` · `43.16 MiB` raw / `40.10 MiB` gz9 quantized, `121.38 MiB` `FP16`)
- **Romance + English Pack:** [`axiomorph-research/Axiomorph-TinyASR-en-es-it-pt-MLX`](https://huggingface.co/axiomorph-research/Axiomorph-TinyASR-en-es-it-pt-MLX) (`Apache-2.0`, `en`, `es`, `it`, `pt` · `40.06 MiB` raw / `37.28 MiB` gz9 quantized, `118.86 MiB` `FP16`)

### `Axiomorph-TinyASR-en-ru-uk-MLX` (Beam-4 WER, Lower is Better)

| Evaluation Suite | Upstream `FP32` (Beam-4) | Official `.tzf.gz` (Beam-4) | `Axiomorph-TinyASR-en-ru-uk-MLX` (`43.16 MiB`, Beam-4) | Delta vs Upstream `FP32` |
| :--- | :---: | :---: | :---: | :---: |
| `LibriSpeech test.clean` (`300` utts) | `4.12%` | `3.90%` | `4.15%` | `+0.03 pp` |
| `Google FLEURS en_us` (`100` utts) | `10.53%` | `10.16%` | **`10.49%`** | **`-0.04 pp`** |
| `Google FLEURS ru_ru` (`100` utts) | `9.11%` | `9.27%` | `9.32%` | `+0.21 pp` |
| `Google FLEURS uk_ua` (`100` utts) | `9.60%` | `9.24%` | **`9.39%`** | **`-0.21 pp`** |

### `Axiomorph-TinyASR-en-es-it-pt-MLX` (Beam-4 WER, Lower is Better)

| Evaluation Suite | Upstream `FP32` (Beam-4) | Official `.tzf.gz` (Beam-4) | `Axiomorph-TinyASR-en-es-it-pt-MLX` (`40.06 MiB`, Beam-4) | Delta vs Upstream `FP32` |
| :--- | :---: | :---: | :---: | :---: |
| `LibriSpeech test.clean` (`200` utts) | `3.65%` | `3.67%` | **`3.65%`** | **`0.00 pp`** |
| `Google FLEURS en_us` (`100` utts) | `9.83%` | `9.46%` | **`9.74%`** | **`-0.09 pp`** |
| `Google FLEURS es_419` (`100` utts) | `4.98%` | `4.67%` | `5.10%` | `+0.12 pp` |
| `Google FLEURS it_it` (`100` utts) | `5.26%` | `5.42%` | **`5.14%`** | **`-0.12 pp`** |
| `Google FLEURS pt_br` (`100` utts) | `7.53%` | `7.06%` | **`7.41%`** | **`-0.12 pp`** |

---

## 3. Ultra-Compact Edge Packs: `Axiomorph-TinyASR-*-4DRVQ` (`<30 MiB`, Apache-2.0)

Ultra-compact multilingual speech-recognition packages (`19.5-27.3 MiB` gzipped) with pure-NumPy/CPU-portable unpacking, fail-closed SHA-256 tamper verification, and `0` blank transcripts across all `7` languages:

- **English / Russian / Ukrainian:** [`axiomorph-research/Axiomorph-TinyASR-en-ru-uk-4DRVQ`](https://huggingface.co/axiomorph-research/Axiomorph-TinyASR-en-ru-uk-4DRVQ)
- **English / Spanish / Italian / Portuguese:** [`axiomorph-research/Axiomorph-TinyASR-en-es-it-pt-4DRVQ`](https://huggingface.co/axiomorph-research/Axiomorph-TinyASR-en-es-it-pt-4DRVQ)

### `Axiomorph-TinyASR-en-ru-uk-4DRVQ` (`500` Paired Utterances, Beam-4)

| Variant | Packed Size (`MiB`) | vs. `INT4` Ref | LibriSpeech `en` WER / CER (%) | FLEURS `en_us` WER / CER (%) | FLEURS `ru_ru` WER / CER (%) | FLEURS `uk_ua` WER / CER (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `FP32` Reference | `252.62` | `7.93x` | `4.30 / 1.73` | `8.99 / 4.21` | `7.09 / 2.13` | `7.59 / 2.73` |
| Standard `INT4` Reference | `31.85` | `1.00x` | `4.50 / 1.86` | `8.70 / 4.35` | `7.90 / 2.67` | `7.37 / 2.77` |
| **`parity_27m` (Recommended)** | **`27.28`** | **`-14.4%`** | **`4.77 / 1.84`** | **`9.52 / 4.54`** | **`7.38 / 1.94`** | **`7.98 / 2.73`** |
| **`compact_23m` (Edge)** | **`23.45`** | **`-26.4%`** | `5.35 / 2.25` | `11.05 / 5.15` | `8.07 / 2.02` | `8.26 / 2.49` |

- **Statistical Parity (`parity_27m`):** Achieves paired McNemar statistical parity on all 4 suites vs. both `FP32` (`p = 0.11-0.36`) and `INT4` (`p = 0.22-0.51`), while cutting Russian WER (`7.38%` vs `7.90%`) and CER (`1.94%` vs `2.67%`) below `INT4` at **`-14.4%` smaller package size**.

### `Axiomorph-TinyASR-en-es-it-pt-4DRVQ` (`600` Paired Utterances, Beam-4)

| Variant | Packed Size (`MiB`) | vs. `INT4` Ref | LibriSpeech `en` WER / CER (%) | FLEURS `en_us` WER / CER (%) | FLEURS `es_419` WER / CER (%) | FLEURS `it_it` WER / CER (%) | FLEURS `pt_br` WER / CER (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `FP32` Reference | `252.62` | `7.93x` | `4.20 / 1.75` | `10.81 / 5.81` | `5.99 / 2.04` | `5.28 / 1.45` | `7.21 / 2.79` |
| Standard `INT4` Reference | `31.85` | `1.00x` | `4.47 / 1.80` | `10.00 / 5.24` | `5.69 / 1.92` | `5.48 / 1.57` | `7.02 / 2.68` |
| **`parity_27m` (Recommended)** | **`27.17`** | **`-14.7%`** | **`5.05 / 2.22`** | **`11.58 / 6.28`** | **`6.47 / 2.16`** | **`5.87 / 1.57`** | **`7.55 / 2.86`** |
| **`ultra_edge_19m` (Sub-20 MiB)** | **`19.53`** | **`-38.7%`** | `5.77 / 2.34` | `12.49 / 6.36` | `7.12 / 2.41` | `7.05 / 1.98` | `8.98 / 3.35` |

- **Statistical Parity (`parity_27m`):** Matches `INT4` on Italian CER (`1.565%` exact tie) and achieves Romance-language paired parity vs. `252.6 MiB FP32` at **`-14.7%` smaller size than `INT4`** (`-89.2%` vs. `FP32`); `ultra_edge_19m` breaks the **`<20 MiB`** barrier (`19.53 MiB`, `-38.7%` vs. `INT4`) with zero blank-transcript collapse.

### Honest Scope & Limitations

- **Sub-24 MiB Trade-Off (`ultra_edge_19m` & `compact_23m`):** Trades `+0.8-1.8 pp` WER on noisy/accented FLEURS English (`en_us`) for `-26.4%` to `-38.7%` smaller footprint; use `parity_27m` whenever a `~27 MiB` bundle fits the target device.
- **Physical Metal Latency (`TinyASR-MLX`):** Physical Apple Silicon Metal real-time-factor benchmarks were not run in lab; weight parity and decoding correctness were verified end-to-end across all languages on `600` real utterances.

---

## Acknowledgments

- **OpenAI (`openai/whisper-large-v3-turbo`)** for open MIT Whisper weights.
- **Telegram Messenger (`TelegramMessenger/TinyASR`)** for open Apache-2.0 Zipformer ASR checkpoints.
- **OpenSLR (`librispeech_asr`) & Google Research (`fleurs`)** for standardized public speech evaluation splits.

## License & Attribution

- `Axiomorph-Whisper-Large-v3-Turbo-ONNX`: Derived from `openai/whisper-large-v3-turbo` under the **MIT License**.
- `Axiomorph-TinyASR-{en-ru-uk,en-es-it-pt}-{MLX,4DRVQ}`: Derived from `TelegramMessenger/TinyASR` under the **Apache License 2.0**.
