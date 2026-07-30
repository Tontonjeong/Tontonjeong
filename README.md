# Hyeongrok Ryu | 류형록

Hardware and Embedded Systems Engineer focused on FPGA RTL/DV, sensor signal processing, FMCW radar, and edge AI.

문제 정의부터 회로·펌웨어·RTL·신호처리·검증까지 연결하고, **Source Available / Executed / Measured / BLOCKED** 상태를 구분해 공개합니다.

[Root Engineering Portfolio](https://tontonjeong.github.io/) · [Detailed Notion Portfolio](https://app.notion.com/p/3ab518ac7a598121b666e4c7cce8324c) · [FPGA Pages](https://tontonjeong.github.io/fpga-delay-logic-design-verification/) · [Radar Pages](https://tontonjeong.github.io/fmcw-radar-aoac-cardiac-analysis/) · [Biomedical AI Pages](https://tontonjeong.github.io/PPG-HRV-Cognitive-Load-CNN/) · [Embedded Pages](https://tontonjeong.github.io/Sleep-monitoring-and-prevention-device/)

## Recruiter Snapshot

- **FPGA RTL/DV** — parameterized delay logic, architecture equivalence, file-driven Driver/Checker, deterministic regression
- **Radar DSP** — ECG·SCG·FMCW beat alignment, phase displacement, AO/AC morphology candidate timing, SQI
- **Biomedical Embedded AI** — earlobe PPG AFE, STM32 acquisition, IBI/HRV pipeline, CNN+Transformer
- **Embedded Systems** — Raspberry Pi two-node sensing, EAR vision, TCP/IP, GPIO/I²C alarm prototype
- **Systems Engineering** — academic requirements, EW quantitative analysis, reliability/maintainability

## Representative Projects

| Field | Project | Role / Scope | Evidence | Links |
|---|---|---|---|---|
| FPGA · RTL · DV | FPGA Programmable Delay Logic | RTL architectures, self-checking testbenches, reference model, regression automation | Icarus Verilog 13.0: P1 20 checks PASS, P2 26 equivalence checks PASS, P3 3 scenarios PASS; synthesis/PPA BLOCKED | [Repo](https://github.com/Tontonjeong/fpga-delay-logic-design-verification) · [KO](https://tontonjeong.github.io/fpga-delay-logic-design-verification/) · [EN](https://tontonjeong.github.io/fpga-delay-logic-design-verification/en/) · [Notion](https://app.notion.com/p/3ab518ac7a59813bb1aee84b34002b7e) |
| Radar · Biomedical Signal | FMCW Radar Cardiac Timing | Multimodal pipeline, embedded acquisition package, detector/SQI documentation | Source code, actual hardware photos, firmware, configuration/export docs; numerical clinical performance not reported | [Repo](https://github.com/Tontonjeong/fmcw-radar-aoac-cardiac-analysis) · [KO](https://tontonjeong.github.io/fmcw-radar-aoac-cardiac-analysis/) · [EN](https://tontonjeong.github.io/fmcw-radar-aoac-cardiac-analysis/en/) · [Notion](https://app.notion.com/p/3ab518ac7a5981528979fa5acf99aaa1) |
| Biomedical AI · Embedded | PPG–HRV Cognitive Load | First-author research; sensor-to-feature-to-model evidence chain | Hardware photos, STM32/Python source, fold CSV, paper PDF; paper and code-archive metrics separated | [Repo](https://github.com/Tontonjeong/PPG-HRV-Cognitive-Load-CNN) · [KO](https://tontonjeong.github.io/PPG-HRV-Cognitive-Load-CNN/) · [EN](https://tontonjeong.github.io/PPG-HRV-Cognitive-Load-CNN/en/) · [Notion](https://app.notion.com/p/3ab518ac7a5981f78fe5f1d0730f5631) |
| Embedded Systems · Edge Vision | Real-Time Drowsiness Monitor | Two-node PPG/EAR integration, TCP/IP, file IPC, alarm path | C/C++ source, architecture docs, hardware prototype photos; latency/sensitivity/specificity not reported | [Repo](https://github.com/Tontonjeong/Sleep-monitoring-and-prevention-device) · [KO](https://tontonjeong.github.io/Sleep-monitoring-and-prevention-device/) · [EN](https://tontonjeong.github.io/Sleep-monitoring-and-prevention-device/en/) · [Notion](https://app.notion.com/p/3ab518ac7a5981579714fd0ab395ac09) |
| Defense Systems Engineering | Counter-UAS · EW Jammer · KF-21 R&M | Educational case studies: requirements, quantitative analysis, data cleaning and KPI calculation | Source-derived report values, independent recalculation, public redraws; not official system performance | [Notion Case Studies](https://app.notion.com/p/3ab518ac7a5981c0aecfff5207b14f54) |

## 1. FPGA · RTL · Digital Verification

**Engineering problem.** Preserve cycle-accurate data/valid delay semantics while moving from a shift-register baseline to circular-queue and memory-based architectures.

**My contribution**

- Implemented parameterized SystemVerilog RTL across three architecture stages.
- Built self-checking testbenches, an independent reference model, and architecture-equivalence checks.
- Connected tagged file input, reusable Driver/Checker logic, logs, VCD, rendered waveforms, and machine-readable summaries.
- Automated deterministic Icarus Verilog regression and retained non-fatal warnings in the evidence.

**Validation boundary.** Functional simulation is executed and passed. Quartus synthesis, timing, power, Fmax, and numerical PPA remain **BLOCKED** because the required tool reports are unavailable.

Supporting coursework: [VHDL Controller Logic and Electrical Engineering Case Studies](https://github.com/Tontonjeong/electrical-engineering-coursework-portfolio) · [KO Pages](https://tontonjeong.github.io/electrical-engineering-coursework-portfolio/) · [EN Pages](https://tontonjeong.github.io/electrical-engineering-coursework-portfolio/en/)

## 2. Radar · Biomedical Signal Processing

**Engineering problem.** Place ECG, SCG, and non-contact FMCW radar on a beat-relative time axis, then analyze radar morphology without treating it as direct valve imaging.

**My contribution**

- Organized the ECG R-peak anchor, SCG reference, radar phase-displacement, beat segmentation, detector fusion, SQI, and CTI export pipeline.
- Integrated STM32 ECG and ESP32–MPU6050 SCG firmware documentation with the Python analysis package.
- Published privacy-reviewed hardware photographs and a machine-readable photo provenance manifest.
- First author of the associated 2026 research manuscript; collaborator-specific implementation boundaries require author confirmation.

**Validation boundary.** AO/AC outputs are morphology-based candidate timings. SCG is a comparison reference, not absolute clinical ground truth; raw participant data and independent echo/ICG/PCG validation are not public.

[Repository](https://github.com/Tontonjeong/fmcw-radar-aoac-cardiac-analysis) · [Korean Portfolio](https://tontonjeong.github.io/fmcw-radar-aoac-cardiac-analysis/) · [English Portfolio](https://tontonjeong.github.io/fmcw-radar-aoac-cardiac-analysis/en/) · [Detailed Notion Page](https://app.notion.com/p/3ab518ac7a5981528979fa5acf99aaa1)

## 3. Biomedical AI · Embedded Sensing

**Engineering problem.** Maintain timing integrity from earlobe PPG acquisition through IBI/HRV construction to cognitive-task classification.

**My contribution**

- First author of the associated PPG/HRV cognitive-task research paper.
- Connected the analog front end, STM32F411 ADC/firmware, adaptive peak detection, IBI generation, HRV features, and CNN+Transformer evidence.
- Preserved the distinction between paper-summary metrics and a separate five-fold code-result archive.
- Original team-level division of circuit, firmware, and model tasks requires author confirmation.

**Validation boundary.** Paper summary: AUC 0.85 and F1 0.82. Separate code archive: mean AUC 0.9988 and F1 0.9775 under different split/preprocessing conditions. These values are not merged and do not establish external-subject or clinical generalization.

[Repository](https://github.com/Tontonjeong/PPG-HRV-Cognitive-Load-CNN) · [Korean Portfolio](https://tontonjeong.github.io/PPG-HRV-Cognitive-Load-CNN/) · [English Portfolio](https://tontonjeong.github.io/PPG-HRV-Cognitive-Load-CNN/en/) · [Paper PDF](https://github.com/Tontonjeong/PPG-HRV-Cognitive-Load-CNN/blob/main/references/paper.pdf) · [Detailed Notion Page](https://app.notion.com/p/3ab518ac7a5981f78fe5f1d0730f5631)

## 4. Embedded Systems · Edge Vision

**Engineering problem.** Isolate CPU-heavy EAR vision from 200 Hz PPG acquisition while retaining observable communication and alarm behavior.

**My contribution**

- The source package implements PPG sampling/filtering, a TCP sensing server, a client/HMI/alarm path, file IPC, and an OpenCV EAR reference.
- Documented the two-Raspberry-Pi workload split, bus/pin boundaries, TCP packet, and sustained-eye-closure state logic.
- Preserved actual prototype and demonstration photographs.
- Individual team-member contribution details require author confirmation.

**Validation boundary.** The repository supports source and physical-prototype review. End-to-end latency, sensitivity, specificity, false-alarm rate, and driver/medical certification are not reported.

[Repository](https://github.com/Tontonjeong/Sleep-monitoring-and-prevention-device) · [Korean Portfolio](https://tontonjeong.github.io/Sleep-monitoring-and-prevention-device/) · [English Portfolio](https://tontonjeong.github.io/Sleep-monitoring-and-prevention-device/en/) · [Detailed Notion Page](https://app.notion.com/p/3ab518ac7a5981579714fd0ab395ac09)

## 5. Defense Systems Engineering

Three educational case studies apply a common sequence: **problem definition → requirements/assumptions → engineering decision → quantitative analysis → verification → limitations**.

- **Counter-UAS:** academic threat envelope, distributed/layered architecture, threshold/objective requirements, verification traceability.
- **EW Jammer:** Spot/Barrage/DRFM trade-off and independently checked fictional S-band link-budget calculation.
- **KF-21 R&M:** classroom dataset cleaning from 18 to 15 records, MTBF 200 h, MTTR 7.13 h, Ao 96.56%, aircraft-level drill-down.

These are not official weapon-system specifications, performance claims, or operational procedures. [Detailed Notion Case Studies](https://app.notion.com/p/3ab518ac7a5981c0aecfff5207b14f54)

## Selected First-Author Publications: 2

1. **Biomedical AI · Embedded Sensing** — “CNN 기반 HRV 분석을 통한 인지 과제 수행 능력 예측에 관한 연구 / Classification of Cognitive Task Performance using HRV Features: A Convolutional Neural Network Approach.” First author; Dankook University. [Paper](https://github.com/Tontonjeong/PPG-HRV-Cognitive-Load-CNN/blob/main/references/paper.pdf)
2. **Radar · Biomedical Signal Processing** — “Analysis of Aortic Valve Opening and Closure Using Cardiac Signals Acquired by Non-Contact FMCW Radar.” First author; 2026; Dankook University. [Repository citation](https://github.com/Tontonjeong/fmcw-radar-aoac-cardiac-analysis#citation)

Venue, DOI, issue, and page details are omitted where the public evidence does not verify them.

## Evidence Policy

1. Source availability is not the same as executed PASS.
2. Simulation, synthesis, PPA, and hardware measurement are separate states.
3. Numerical claims require a public log, CSV, waveform, photo, report, or reproducibility script.
4. Missing tools or data are marked **BLOCKED** or **Not reported**.
5. Hardware photos demonstrate setup/prototype presence, not accuracy or clinical validity.
6. Team contribution is not inferred where the source does not assign it.

Portfolio registry and incremental review rules: [`portfolio/portfolio_registry.yaml`](portfolio/portfolio_registry.yaml) · [`portfolio/MAINTENANCE.md`](portfolio/MAINTENANCE.md)
