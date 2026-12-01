# MADO-X2: Neuro-Symbolic Supervision with Human-in-the-Loop Authorization for Flexible Manufacturing

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Motivated by: EU AI Act Arts. 12-14](https://img.shields.io/badge/Motivated_by-EU_AI_Act_Arts._12--14-blue)](https://artificialintelligenceact.eu/)

## Paper

**Local Neuro-Symbolic Supervision with Human-in-the-Loop Authorization for Production-Line Anomalies**
Mohammad Khademi, University of Genoa (DIME).
Status: *submitted to IFAC SAFEPROCESS 2027, under review (decision expected Feb 2027).*

[Preprint (PDF)](IFAC_SAFEPROCESS_2027_Khademi_preprint.pdf)

> This work has been submitted to IFAC for possible publication.

**Headline results (simulated SMT line, synthetic overload trace):**
* Uncontrolled oven buffer reaches 41 parts; the supervised run peaks at 9.
* The language model did not influence the executed command; the reduction comes from the threshold rule and the fixed boost-and-gate command.
* Offline fault injection: the prototype's string parser accepted 3 of 10 adversarial model outputs; a structured-output screen rejected all of them.

**Limitations:** one uncontrolled and one supervised run on a single synthetic trace; simulated plant with assumed parameters; no claim of regulatory compliance. See the paper for details.

---

## Overview
**MADO-X2** is an offline-first neuro-symbolic supervisory prototype for closed-loop discrete-event simulation (DES) control of a production line. The logging and operator-authorization steps are motivated by the record-keeping and human-oversight requirements of the EU AI Act (Arts. 12-14); they are **not** a compliance claim.

This folder contains the control scripts, communication bridge, run traces and audit log used in the paper.

---

## System Architecture & Tech Stack

* **Physical Simulation Layer:** AnyLogic 8.9 (multi-agent DES of SMT workstation queues, AGV transport and a reflow-oven bottleneck).
* **Inter-Process Communication:** FastAPI asynchronous backend with thread-safe locking and 1.0 s state synchronization (`FastAPI_Bridge.py`).
* **Supervisory Layer:** LangGraph state graph for anomaly detection, ChromaDB retrieval of past cases, and local model proposal.
* **Local Inference:** Ollama / Llama 3 8B INT4, temperature 0.0, no cloud dependency.
* **Guardrail:** deterministic fluid-drift screen (`guardrail_v2.py`, tested in `test_guardrail_v2.py`).
* **Audit:** run-indexed append-only JSONL log, plus a human-in-the-loop operator gate before any command reaches the plant.

---

## Demonstration Workflow (4-Phase Cycle)

1. **Real-time telemetry:** FastAPI synchronizes AnyLogic state variables at 1.0 s intervals.
2. **Detection and proposal:** on a threshold violation (`Q_oven >= 5`), the local Llama 3 model produces an explanation and proposal, using ChromaDB history.
3. **Operator authorization and actuation:** execution pauses for operator verification (`y`); on approval, the fixed boost-and-gate command drains the oven buffer.
4. **Hysteresis reset:** when the queue clears (<= 3), the system returns to nominal flow and logs the resolved incident.

---

## Repository Contents

```text
MADO_X2_FlexibleManufacturing/
├── LangGraph_Supervisory_Agent.py            # supervisor graph
├── FastAPI_Bridge.py                         # AnyLogic <-> Python bridge
├── ChromaDB_Quantitative_VectorStore.py      # case memory
├── guardrail_v2.py                           # deterministic screen
├── test_guardrail_v2.py                      # guardrail tests / fault injection
├── analyze_runs.py                           # analysis of run traces
├── run_A_console.csv                         # console trace, run A
├── run_B_console.csv                         # console trace, run B
├── simulation_state.json                     # shared state file
├── mado_x2_audit_log_run_1.jsonl             # audit log
└── IFAC_SAFEPROCESS_2027_Khademi_preprint.pdf
```

---

## Citation
If you use this work, please cite the paper (preprint, under review):
Khademi, M. (2026). *Local Neuro-Symbolic Supervision with Human-in-the-Loop Authorization for Production-Line Anomalies.* Submitted to IFAC SAFEPROCESS 2027.
