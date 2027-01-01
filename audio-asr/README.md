# Speech & Audio ASR (`audio-asr/`)

**Organization:** `axiomorph-research`  
**Benchmark Suites:** Official `openslr/librispeech_asr` (`test.clean` `2,620` utterances + `test.other` `2,939` utterances) and `google/fleurs` multilingual evaluation splits (`en_us`, `ru_ru`, `uk_ua`, `es_419`, `it_it`, `pt_br`)  
**Benchmark Hub:** [`axiomorph-research/benchmarks`](https://github.com/axiomorph-research/benchmarks)  
**Contact:** `evals@axiomorph-research.org` · `feedback@axiomorph-research.org`

Standalone open-weight `ONNX`, native Apple Silicon `MLX`, and compact edge `4D-RVQ` speech recognition packages (`MIT` / `Apache-2.0`, zero custom Python model-code dependencies) evaluated on standard public ASR splits.

---

## 1. Cross-CPU Quantized Whisper (`Axiomorph-Whisper-Large-v3-Turbo-ONNX`)

Full `5,559`-utterance paired evaluation on `openslr/librispeech_asr` (`test.clean` + `test.other`) plus `100`-utterance `google/fleurs` language identification and `3.5`-minute long-form audio across both **AMD EPYC** and **Intel Xeon** CPUs:

| Model / Variant | Runtime Hardware | Footprint | `LibriSpeech test.clean` WER | `LibriSpeech test.other` WER | Mean WER | `FLEURS` Lang-ID | Long-Form RTFx | HF Release |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| *Upstream `openai/whisper-large-v3-turbo` (`FP16`)* | GPU Reference | `1,618 MB` | `2.30%` | `4.34%` | `3.32%` | `100%` | Reference | Upstream |
| [**`Axiomorph-Whisper-Large-v3-Turbo-ONNX` (`onnx_q4`)**](https://huggingface.co/axiomorph-research/Axiomorph-Whisper-Large-v3-Turbo-ONNX) | Intel Xeon CPU | **`1,303 MB`** | `2.36%` | **`4.28%`** | **`3.32%`** | **`100%`** | `6.12x` RT | [Public HF](https://huggingface.co/axiomorph-research/Axiomorph-Whisper-Large-v3-Turbo-ONNX) |
| [**`Axiomorph-Whisper-Large-v3-Turbo-ONNX` (`onnx_int8`)**](https://huggingface.co/axiomorph-research/Axiomorph-Whisper-Large-v3-Turbo-ONNX) | AMD EPYC CPU | `1,628 MB` | **`2.22%`** | `4.39%` | **`3.31%`** *(cures naive AMD `136.23%` collapse)* | **`100%`** | `8.24x` RT | [Public HF](https://huggingface.co/axiomorph-research/Axiomorph-Whisper-Large-v3-Turbo-ONNX) |
| [**`Axiomorph-Whisper-Large-v3-Turbo-ONNX` (`onnx_int8`)**](https://huggingface.co/axiomorph-research/Axiomorph-Whisper-Large-v3-Turbo-ONNX) | Intel Xeon CPU | `1,628 MB` | `2.30%` | `4.42%` | `3.36%` | **`100%`** | **`11.50x` RT** | [Public HF](https://huggingface.co/axiomorph-research/Axiomorph-Whisper-Large-v3-Turbo-ONNX) |

---

## 2. Compact Multilingual Edge ASR (`Axiomorph-TinyASR` Quad)

Native Apple Silicon `MLX` and ultra-compact `4D-RVQ` edge packages derived directly from original `Apache-2.0` `TelegramMessenger/TinyASR` `FP32` checkpoints (`252.6 MiB` upstream `FP32`, `31.85 MiB` upstream `INT4`), verified across `500-600` real utterances per pack (`LibriSpeech` + `google/fleurs`) at `beam=4` with zero blank outputs:

| Model | Languages | Package Format & Footprint | Verification Summary (`beam=4`, `LibriSpeech` + `FLEURS`) | HF Release |
| :--- | :---: | :---: | :--- | :--- |
| [**`Axiomorph-TinyASR-en-ru-uk-MLX`**](https://huggingface.co/axiomorph-research/Axiomorph-TinyASR-en-ru-uk-MLX) | `en`, `ru`, `uk` | Native `MLX` (`43.16 MiB` raw / `40.10 MiB` gz9 + `121.38 MiB` `FP16`) | Zero statistical WER degradation across all 4 suites (`600` utts) vs `FP32` and upstream `INT4`; `LS-300 en` `4.15%` WER, `FLEURS en_us` `10.49%` WER (beats `FP32` `10.53%`), zero blanks | [Public HF](https://huggingface.co/axiomorph-research/Axiomorph-TinyASR-en-ru-uk-MLX) |
| [**`Axiomorph-TinyASR-en-es-it-pt-MLX`**](https://huggingface.co/axiomorph-research/Axiomorph-TinyASR-en-es-it-pt-MLX) | `en`, `es`, `it`, `pt` | Native `MLX` (`40.06 MiB` raw / `37.28 MiB` gz9 + `118.86 MiB` `FP16`) | Beats `FP32` pooled across `600` utts (`delta WER -0.035 pp`, `delta CER -0.042 pp`, zero significant regressions on all 5 suites vs upstream `INT4`), zero blanks | [Public HF](https://huggingface.co/axiomorph-research/Axiomorph-TinyASR-en-es-it-pt-MLX) |
| [**`Axiomorph-TinyASR-en-ru-uk-4DRVQ`**](https://huggingface.co/axiomorph-research/Axiomorph-TinyASR-en-ru-uk-4DRVQ) | `en`, `ru`, `uk` | `4D-RVQ` (`27.28 MiB` parity `-14.4%` vs `INT4`; `23.45 MiB` compact `-26.4%`) | Parity tier matches `FP32` and upstream `INT4` on all 4 suites (`500` utts, `delta WER < +0.50 pp` vs `FP32`, zero blanks, pure-NumPy zero-PyTorch unpack) | [Public HF](https://huggingface.co/axiomorph-research/Axiomorph-TinyASR-en-ru-uk-4DRVQ) |
| [**`Axiomorph-TinyASR-en-es-it-pt-4DRVQ`**](https://huggingface.co/axiomorph-research/Axiomorph-TinyASR-en-es-it-pt-4DRVQ) | `en`, `es`, `it`, `pt` | `4D-RVQ` (`27.17 MiB` parity `-14.7%` vs `INT4`; `19.53 MiB` ultra-edge `-38.7%`) | Parity tier achieves statistical parity with upstream `INT4` on 4 of 5 suites (`LS-200 en 5.05%`, `es 6.47%`, `it 5.87%`, `pt 7.55%`; `en_us` residual `+1.59 pp` disclosed), zero blanks | [Public HF](https://huggingface.co/axiomorph-research/Axiomorph-TinyASR-en-es-it-pt-4DRVQ) |

*(Note: Physical Apple Silicon Metal real-time-factor benchmarks for the `TinyASR-MLX` packages were not run in lab; weight parity and decoding correctness were verified end-to-end across all languages on `600` real utterances.)*

---

## Acknowledgments

- **OpenAI (`openai/whisper-large-v3-turbo`)** for open MIT Whisper weights.
- **Telegram Messenger (`TelegramMessenger/TinyASR`)** for open Apache-2.0 Zipformer ASR checkpoints.
- **OpenSLR (`librispeech_asr`) & Google Research (`fleurs`)** for standardized public speech evaluation splits.

## License & Attribution

- `Axiomorph-Whisper-Large-v3-Turbo-ONNX`: Derived from `openai/whisper-large-v3-turbo` under the **MIT License**.
- `Axiomorph-TinyASR-{en-ru-uk,en-es-it-pt}-{MLX,4DRVQ}`: Derived from `TelegramMessenger/TinyASR` under the **Apache License 2.0**.
