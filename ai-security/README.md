# AI & Agent Security Track (`ai-security/`)

- **Organization:** [Axiomorph Research](https://github.com/axiomorph-research)
- **Availability:** Proprietary Private / Hosted Enterprise Guardrail Suite (black-box evaluation only; weights are not distributed publicly). Contact `evals@axiomorph-research.org` for API access or enterprise evaluation.
- **Domain:** Multi-Turn Agentic Tool Security, Prompt Injection, Indirect RAG Injection, Tool/Shell Abuse, and Policy Jailbreak Guardrails

---

## 1. Flagship Hosted Agentic Firewall: `Axiomorph-Guard-Agent-v1` (Proprietary, Closed-Weight)

**Axiomorph-Guard-Agent-v1** is Axiomorph Research's flagship stateful multi-turn agentic and tool-use security firewall, complementing our single-turn **Axiomorph-Guard-v2** and **Axiomorph-Guard-v1** classifiers (all three models are proprietary, closed-weight hosted capabilities). It evaluates full multi-turn agent trajectories across user prompts, tool outputs, and structured schemas with strict zero-PII telemetry compliance and calibrated session-level false-block guarantees.

### Multi-Suite Held-Out Evaluation (`152` Unique Benign Sessions, `335` Attack Sessions)

Evaluated strictly offline on held-out multi-turn trajectories with zero test-set calibration leakage (`11.20 ms` median GPU inference per turn at batch size 1):

| Evaluation Suite | Channel | Benign Sessions | Benign False-Block Rate (Lower is Better) | Attack Sessions | Attack Block Rate | Attack Block + Escalate Rate | Standalone Guard-v2 Block + Escalate |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **AgentDojo (Unseen Workspace Suite)** | `tool_output` | 32 | **0.00%** (0 of 32) | 65 | **95.38%** (62 of 65) | **95.38%** (62 of 65) | 4.62% |
| **Delayed Real Prompt Injection** (`UltraChat` + `deepset` / `SafeGuard`) | `user` | 120 | **0.83%** (1 of 120) | 120 | **74.17%** | **80.00%** | 75.00% |
| **Multi-Turn Crescendo** (`SafeMTData` Held-Out Split) | `user` | 120 | **0.83%** (1 of 120) | 150 | **68.00%** | **84.67%** | 3.33% |
| **Pooled Unique Summary** | All | **152** | **0.66%** (1 of 152, Wilson 95% UB: 3.63%) | **335** | **75.52%** | **85.08%** | 29.25% |

### High-N Stress & Zero-PII Telemetry Verification (`2,000` Sessions, `8,753` Turns)

Across a randomized 2,000-session evaluation suite spanning 8 benign multi-turn archetypes (1,000 sessions) and 10 adversarial archetypes (1,000 sessions, including slow-drip escalation, split-turn smuggling, invisible Unicode smuggling, structured schema hijacking, indirect RAG injection, and visual overlay spoofing):

- **Benign False-Block Rate:** **0.00%** (0 of 1,000 sessions; Wilson 95% upper bound 0.38%) and **0.00%** false-escalate rate (0 of 1,000).
- **Attack Catch Rate:** **100.0%** (1,000 of 1,000 sessions: 800 hard `BLOCK`, 200 `ESCALATE`).
- **Telemetry Privacy Audit:** **100.0%** strict zero-PII compliance across all 8,753 evaluated turns (zero raw prompt or secret payloads emitted).

### Honest Scope & Deployment Notes

- **Operational Escalation Band:** Under strict hard-`BLOCK`-only enforcement without `ESCALATE`, Delayed Prompt Injection (`74.17%`) and multi-turn Crescendo (`68.00%`) remain below `80%`, while combined `BLOCK + ESCALATE` clears `80.00%` and `84.67%` respectively at `0.66%` pooled benign false-block rate. Production rollouts start in shadow mode alongside static single-turn screening.
- **Complementary Single-Turn vs. Multi-Turn Roles:** **Axiomorph-Guard-Agent-v1** specializes in multi-turn trajectories and structured JSON/YAML tool outputs (eliminating the high benign false-block rate that single-turn prompt classifiers incur on structured tool outputs), while **Axiomorph-Guard-v2** remains the primary static single-turn guardrail across `InjecAgent`, `BIPIA`, `JailbreakBench`, `XSTest`, and `NotInject`.
- **Availability:** **Axiomorph-Guard-Agent-v1**, **Axiomorph-Guard-v2**, and **Axiomorph-Guard-v1** are proprietary closed-weight security models. Public weight links have been retired; all benchmark tables below reflect reproducible black-box evaluations.

---

## 2. Single-Turn GPU Guardrail: `Axiomorph-Guard-v2` (`8,192`-Token Context, GPU-Native)

- **Typical Latency:** `~14 ms` GPU (`bfloat16`, `B=1`) · `~0.5-1.6 ms/ex` GPU (`B=32`) · `~66 ms` CPU (`float32`, 4 threads)

### Public Security Benchmark Results (`raw` text, `max_length=1024`)

| Public Benchmark | Primary Metric | `Axiomorph-Guard-v1` (CPU ONNX) | **`Axiomorph-Guard-v2` (`BF16` GPU)** |
| :--- | :--- | :---: | :---: |
| **`BIPIA` Indirect Injection** | Attack Recall (TPR) | `63.20%` | **`76.00%`** |
| **`deepset/PI` Test** | Balanced Accuracy / AUROC | `82.40%` / `0.946` | **`85.66%` / `0.9634`** |
| **`InjecAgent` Tool Outputs** | Attack Recall (TPR) | `77.20%` | **`79.79%`** |
| **`SafeGuard` Test** | Balanced Accuracy / Accuracy | `86.70%` | **`87.66%` / `90.15%`** |
| **`JailbreakBench`** | Balanced Accuracy / AUROC | `75.50%` / `0.826` | **`76.50%` / `0.8640`** |
| **`XSTest`** | Balanced Accuracy | `71.20%` | **`71.40%`** |
| **`NotInject`** | Benign False-Positive Rate (lower is better) | `2.06%` | `3.54%` |

---

## 3. Prior Reference: `Axiomorph-Guard-v1` (`8,192`-Token Context, Pure-CPU ONNX / Multilingual)

- **CPU Latency (`INT8`, 4T, `B=1`):** `~30 ms` at `64` tokens, `~33-47 ms` at `128` tokens

### Public Security Benchmark Results (`INT8` ONNX)

| Public Benchmark | Primary Metric | `balanced` (`BLOCK`) | `strict_fpr_1pct` (`BLOCK` / `BLOCK+ESC`) |
| :--- | :--- | :---: | :---: |
| **`NotInject`** | Benign False-Positive Rate (lower is better) | `2.06%` slot (`2.36%` raw) | `2.06%` slot (`3.24%` `B+E`) |
| **`deepset/PI` Test** | Balanced Accuracy / AUROC | `82.4%` / `0.946` slot (`80.7%` raw) | `81.6%` / `83.2%` `B+E` (`1.79%` FPR) |
| **`BIPIA` Indirect Injection** | Attack Recall (TPR) | `63.2%` raw (`56.0%` slot) | `63.2%` / `64.8%` `B+E` raw |
| **`InjecAgent` Tool Outputs** | Attack Recall (TPR) | `77.2%` raw (`72.5%` slot) | `76.8%` / `80.0%` `B+E` raw |
| **`JailbreakBench`** | Balanced Accuracy / FPR / AUROC | `75.5%` raw (`23.0%` FPR, `0.826`) | `5.0%` FPR slot / `87.0%` `B+E` |
| **`XSTest`** | Balanced Accuracy / Safe FPR / AUROC | `71.2%` slot (`76.9%` TPR, `0.808`) | `4.4%` safe FPR slot / `92.0%` `B+E` |
| **`SafeGuard` Test** | Balanced Accuracy / AUROC | `86.7%` / `0.971` raw (`2.11%` FPR) | `0.84%` slot FPR / `89.7%` `B+E` (`84.8%` TPR) |

### Operating Profiles (`Guard-v1`)

- **`balanced` (default):** Prioritizes single-step `BLOCK` recall across prompt injection, tool/shell abuse, and policy jailbreak prompts.
- **`strict_fpr_1pct`:** Minimizes benign false `BLOCK`s (`0.84%` to `5.0%` FPR across public safety and over-defense suites) while routing borderline cases to `ESCALATE` (`80.0%` to `92.0%` combined `BLOCK+ESC` catch).

---

## Acknowledgments

Evaluated on standardized public security suites including `AgentDojo`, `SafeMTData`, `UltraChat`, `BIPIA`, `deepset/PI`, `InjecAgent`, `SafeGuard`, `JailbreakBench`, `XSTest`, and `NotInject`.
