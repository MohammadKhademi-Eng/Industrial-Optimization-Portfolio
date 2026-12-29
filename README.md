# Mohammad Khademi | Dual M.Sc. Engineering Portfolio
**Specialization:** Discrete-Event Simulation • Prescriptive Digital Twins • Stochastic Optimization • Safe Supervisory Control • Supply Chain & Mining Systems  
**Location:** Genoa, Italy

---

## 🗺️ Interactive Research & Engineering Map
*Click the diagram below to explore the live interactive network (filter by PhD / Industry / Startup, hover edges, or take the guided tour):*

[![Explore Interactive Knowledge Network](https://raw.githubusercontent.com/MohammadKhademi-Eng/Industrial-Optimization-Portfolio/main/knowledge-network.png)](https://mohammadkhademi-eng.github.io/knowledge-network/)

> **[Launch Live Interactive Knowledge Network →](https://mohammadkhademi-eng.github.io/knowledge-network/)**

---

## 🚀 Featured Project: MADO & MADO-X (Prescriptive Digital Twins & Safe Supervisory Control)
*Accepted at the 23rd IFAC World Congress 2026 • Under Review at Simulation Modelling Practice and Theory (Elsevier) • Submitted to 13th IFAC SAFEPROCESS 2027*

**A Maintenance-Aware Digital Twin and local neuro-symbolic supervisory architecture built for stochastic resilience, energy efficiency, and audit-logged human oversight.**

**[🎥 WATCH / DOWNLOAD THE V2.0 DEMONSTRATION VIDEO HERE](https://github.com/MohammadKhademi-Eng/Industrial-Optimization-Portfolio/blob/main/MADO_Framework_Industry5.0/05_System_Demonstration/MADO_V2_NeuroSymbolic_Edge.mp4)**

Watch the Phase B dual-loop architecture mitigate a forced $\pm 20\%$ stochastic parameter drift in single-digit milliseconds.

*(Note: Due to the 17 MB file size, GitHub's web preview may not render inline. If you see a preview message, click **"View raw"** to view or download the video directly.)*

---

### 🔬 Core Technical Innovation
How do you protect a production or supply chain bottleneck when cloud LLM inference latency is too slow and external data exposure is unacceptable? **You decouple deterministic control from local semantic supervision.** This architecture pairs a discrete-event/agent-based Digital Twin with a dual-layer local execution loop:

- ⚡ **The Fast Loop (Deterministic & Meta-Heuristic Control):** Evaluates operational drift, enforces work-in-progress (WIP) bounds and sensor-failure fallbacks, and actuates control policies in **2 to 12 milliseconds**.
- 🧠 **The Slow Loop (Local Supervisory Intelligence & HITL Gate):** Uses a local LLM (Llama 3 via Ollama) over Python/MQTT to diagnose anomalies, generate plain-language operator recommendations, and require **Human-in-the-Loop (HITL)** authorization alongside append-only **JSONL audit logs** designed to support record-keeping, transparency, and human-oversight principles under **EU AI Act Articles 12–14**.

### 📊 Quantifiable Impact (Verified Simulation Benchmarks)
- **Stochastic Drift Resilience (`MADO`, IFAC 2026):** Evaluated threshold maintenance and flow policies across **30 Monte Carlo replications** under **$\pm 20\%$ MTTF/MTTR reliability drift**, maintaining a **100% customer service level** and **2.30 kWh/part** mean energy intensity.
- **Overload & Buffer Containment (`MADO-X2`, SAFEPROCESS 2027):** On a synthetic overload trace, the local supervisory loop with deterministic drift screening held reflow-oven buffer peaks at **9 parts vs. 41 uncontrolled** while triggering safe fallback rules during simulated sensor faults.
- **Low-Latency Offline Execution:** Decoupled real-time control actuation (**2–12 ms**) from asynchronous local LLM supervisory reasoning (~150 s in pure LLM routing) with 100% offline data sovereignty.

### 🧮 Mathematical Foundation: Baseline (`S1`) vs. Sustainability-Weighted Policy (`S5`) (IFAC 2026)
Using OptQuest-guided multi-objective optimization in AnyLogic, Scenario `S5` demonstrated that jointly optimizing throughput and energy intensity stabilizes production flow under random machine failures ($N = 30$ Monte Carlo replications, $\pm 20\%$ reliability drift):

| Key Performance Indicator | Baseline Policy (`S1`) | Prescriptive Policy (`S5`) | Verified Impact |
| :--- | :--- | :--- | :--- |
| **Mean Net Profit (IFAC 2026)** | €2,590.84 | **€3,011.99** | **+16.26%** |
| **Customer Service Level** | Degraded under drift | **100.0%** | **Full demand fulfillment** |
| **Mean Energy Intensity** | Higher idle/thermal draw | **2.30 kWh/part** | **Energy-stabilized flow** |
| **Stochastic Robustness** | Single-point baseline | **30 Monte Carlo runs** | **Validated (`N = 30` CI)** |

### 📊 MADO-X Empirical Stress-Test Performance Matrix (Runs 0–3)

*Empirical stress-test benchmarks across four operational profiles, paired with append-only JSONL audit logging and HITL verification designed to support traceability under **EU AI Act Articles 12–14**:*

| Scenario ID | Operational Profile | Throughput | OEE (%) | Energy Intensity | Economic Profit | Governance & Audit Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Run 0** | Nominal Baseline | **173 Parts** | 58.07% | 11.19 kWh/part | $7,970.00 | Audit-Logged (JSONL) + HITL Ready |
| **Run 1** | Scenario A ($M_5$ Overload) | **167 Parts** | 57.84% | 11.65 kWh/part | $7,670.00 | Audit-Logged (JSONL) + HITL Ready |
| **Run 2** | Scenario B ($M_2\text{--}M_3$ Gridlock) | **135 Parts** | 57.24% | 14.55 kWh/part | $6,150.00 | Audit-Logged (JSONL) + HITL Ready |
| **Run 3** | Scenario C (Upstream Noise) | **149 Parts** | 57.48% | 13.13 kWh/part | $6,810.00 | Audit-Logged (JSONL) + HITL Ready |

#### 📈 Performance Visualization
![MADO-X Performance Comparison](https://raw.githubusercontent.com/MohammadKhademi-Eng/Industrial-Optimization-Portfolio/main/MADO-X_Resilient_CPPS_Validation/figures/figure_1_throughput_profit.png)

---

### 📁 Technical Evidence & Repository Structure
- [**01_Models**](./MADO_Framework_Industry5.0/01_Models): High-resolution architecture diagrams and AnyLogic/Python logic maps.
- [**02_Optimization_Traces**](./MADO_Framework_Industry5.0/02_Optimization_Traces): Raw CSV optimization traces across scenarios `S1–S6`.
- [**03_Verification_Samples**](./MADO_Framework_Industry5.0/03_Verification_Samples): Statistical Monte Carlo validation datasets ($N = 30$).
- [**04_Stress_Tests**](./MADO_Framework_Industry5.0/04_Stress_Tests): Stochastic resilience and parameter-drift stress-test logs.
- [**05_Demonstrations**](./MADO_Framework_Industry5.0/05_System_Demonstration): Video captures of Phase A (Pure LLM Routing) and Phase B (Dual-Loop Control).
- [**MADO-X3: Scaled FMS & Lyapunov Digital Twin**](MADO-X3_Scaled_FMS_Lyapunov_CPPS): Multi-stage Flexible Manufacturing System (FMS) test bench with CONWIP bounds, frozen-sensor guards, and audit-logged supervisory control.

---

### ⏪ Phase A Archive: Pure LLM Routing (For Latency Comparison)
Below is the original Phase A prototype where Llama 3 handled direct routing decisions. While semantically coherent, the ~150-second inference latency motivated the V2.0 dual-loop architecture shown at the top of this page.

https://github.com/user-attachments/assets/365e53a5-8dfc-465e-94b0-38b01f11b0dd

---

## ⛏️ Featured Project: Multi-Stage Supply Chain & Stockpile Meta-Heuristic Optimization
*Based on M.Sc. Thesis Research (University of Kashan, 1st-Ranked Graduate) | [View Open-Access Working Paper on SSRN](https://ssrn.com/abstract=5186606)*

Optimizing multi-period cut-off grades and stockpile management policies for capital-intensive Lead-Zinc mining supply chains using custom Genetic Algorithms.

### Key Technical Contributions
- **Simultaneous Stockpiling & Mine-Life Extension:** Extended operational **mine life by 6 years** and increased **Net Present Value (NPV) by 2.31%** under end-of-life stockpiling compared to fixed cut-off benchmarks.
- **Parallel Constant-Rate Stockpiling:** Achieved up to a **9.15% increase in NPV** by co-optimizing extraction schedules and stockpile reclaiming from Year 7 onward.
- **Custom Optimization Engine:** Built a 29-variable Genetic Algorithm in MATLAB using arithmetic crossover and roulette-wheel selection integrated with the Lane economic model, alongside TOPSIS multi-criteria site selection.
- **Tech Stack:** MATLAB, Python, Genetic Algorithms, Lane Economic Model, TOPSIS.
- **Source Code:** Refer to the [Mining-Optimization Folder](https://github.com/MohammadKhademi-Eng/Industrial-Optimization-Portfolio/tree/main/Mining-Optimization) for source scripts and case-study data.

---

## 📚 Publications & Preprints

1. **Khademi, M.**, & Revetria, R. (2026). *Robust Control and Stochastic Stability Analysis of Industry 5.0 Digital Twins under Model Uncertainty*. Accepted for presentation at the **23rd IFAC World Congress 2026** (Paper ID: 3969). [![SSRN](https://img.shields.io/badge/SSRN-Preprint%207341818-blue?logo=elsevier)](https://papers.ssrn.com/abstract=7341818) [![Google Scholar](https://img.shields.io/badge/Google%20Scholar-Profile-4285F4?logo=googlescholar)](https://scholar.google.com/citations?user=LzU_LUUAAAAJ)
2. **Khademi, M.**, & Revetria, R. (2026). *A Simulation-Based Prescriptive Digital Twin Prototype for Low-Carbon Production: Multi-Objective Stochastic Optimization of the MADO Framework*. Under Review at **Simulation Modelling Practice and Theory** (Elsevier, Ref: SIMPAT-S-26-01711).
3. **Khademi, M.** (2026). *Local Neuro-Symbolic Supervision with Human-in-the-Loop Authorization for Production-Line Anomalies*. Submitted to the **13th IFAC Symposium on Safety of Technical Processes (SAFEPROCESS 2027)**.
4. **Khademi, M.** (2025). *Enhancing Economic Value: Finding Optimal Cut-Off Grades Through Meta-Heuristic Algorithms in Stockpile Management Scenarios*. [![SSRN](https://img.shields.io/badge/SSRN-Working%20Paper%205186606-blue?logo=elsevier)](https://papers.ssrn.com/abstract=5186606)

---

## 🛠️ Expertise & Technical Skills
- **Simulation & Digital Twins:** Advanced modeling in **AnyLogic 8.9** (Discrete-Event & Agent-Based Simulation), bottleneck synchronization, real-time digital twin prototyping.
- **Programming & Industrial Telemetry:** **Python** (MQTT, OPC UA, FastAPI, LangGraph, PyTorch, Scikit-learn, NumPy), **MATLAB**, structured JSONL audit logging.
- **Optimization & Decision Science:** Genetic Algorithms, OptQuest, Scatter Search, Multi-Criteria Decision Making (**TOPSIS**), Markov Decision Processes (MDPs).
- **Industrial Analytics & Control:** Monte Carlo Simulation ($N = 30$), Statistical Hypothesis Testing (ANOVA, Confidence Intervals), Closed-Loop Supervisory Control (WIP caps, sensor-failure fallbacks), Local LLMs (**Llama 3 via Ollama**), Explainable AI (**XAI**).
- **Core Engineering Domains:** Safety Engineering for Transport, Logistics & Production; Preventive Maintenance Planning; Supply Chain Resilience; Mining Systems Optimization.

---

### 📬 Contact & Profiles
**Open to Funded Ph.D. Positions and Industrial R&D / Simulation Engineering Roles**
- **Google Scholar:** [Mohammad Khademi](https://scholar.google.com/citations?user=LzU_LUUAAAAJ)
- **LinkedIn:** [linkedin.com/in/mohammadkhademi](https://www.linkedin.com/in/mohammadkhademi/)
- **Email:** [mohammad.khademimin@gmail.com](mailto:mohammad.khademimin@gmail.com)
