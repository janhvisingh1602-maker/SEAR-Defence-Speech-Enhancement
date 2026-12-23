# SEAR: Speech Enhancement and Adaptive Residual Cleaning for Defence Communication

**Smart India Hackathon (SIH) 2026 — Problem Statement 26052 (DRDO / Department of Defence Production)**  
**Team / Authors:** Venkatesh Prasath, Janhvi Singh, R S Rithesh, Varunkumar, Nithya, Megarunnisha  
**Tech Stack:** Python, PyTorch, ONNX Runtime, MATLAB / GNU Octave, NVIDIA Jetson Xavier / ZedBoard

---

## 1. Overview
**SEAR (Speech Enhancement and Adaptive Residual Cleaning)** is a real-time, low-latency hybrid noise-reduction framework designed to preserve voice intelligibility in extreme battlefield acoustic environments—including stationary engine/rotor hum, non-stationary missile/turbine whine and sirens, and impulsive gunfire and artillery bursts.

The architecture pairs dual-microphone **Huber-robust Filtered-x Normalized Least Mean Squares (FxNLMS)** adaptive residual filtering with a lightweight causal **Hybrid Grouped Temporal Convolutional Recurrent Network (H-GTCRN)** operating on Short-Time Fourier Transform (STFT) time-frequency representations (`16 kHz` sampling, `32 ms` frames, `8 ms` hop).

---

## 2. System Architecture & Signal Processing Pipeline

![SEAR System Architecture](images/01_sear_system_architecture.png)

### Four-Stage Processing Flow
![SEAR Four-Stage Pipeline](images/02_sear_four_stage_pipeline.png)

### Software Prototype Signal Flow & Neural Masking Network
| Streaming Signal Processing Flow | Causal Recurrent Spectral Mask Network |
| :---: | :---: |
| ![Signal Processing Flowchart](images/05_signal_processing_flowchart.png) | ![Neural Network Architecture](images/04_gru_network_architecture.png) |

---

## 3. Before & After Spectral Comparison (`defence_sound.mp3`)

![Before and After Spectrogram](images/03_before_after_spectrogram.png)

* **Top Panel (Noisy Input):** Continuous machine-gun fire (`2–11 s`), impulsive gunshots, and rising missile whine mask the speech spectrum across all frequencies (`Estimated SNR: 7.6 dB`).
* **Bottom Panel (Enhanced Output):** Broadband gunfire and background noise are suppressed by **~28.2 dB** in speech pauses (`Estimated SNR: 20.5 dB`), preserving underlying speech formants.

### Listen to Audio Demos (Use Headphones)
* **Noisy Input Audio:** [`audio_samples/noisy_input_sample.wav`](audio_samples/noisy_input_sample.wav)
* **Enhanced Output Audio:** [`audio_samples/enhanced_output_sample.wav`](audio_samples/enhanced_output_sample.wav)

---

## 4. Experimental Results & Embedded Benchmark

### A. Controlled Evaluation (`0 dB` & `+5 dB` Input SNR)

| Noise Condition | Input SNR | Output SNR (dB) | STOI (Noisy → Enh) | PESQ-WB (Noisy → Enh) | PESQ-NB (Noisy → Enh) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Gunshots (Impulsive)** | 0 dB | `0.0 → 6.8 dB` | `0.794 → 0.841` | `1.15 → 1.34` | `1.38 → 1.69` |
| **Gunshots (Impulsive)** | +5 dB | `5.0 → 8.8 dB` | `0.856 → 0.894` | `1.26 → 1.54` | `1.52 → 2.07` |
| **Helicopter Rotor** | +5 dB | `5.0 → 7.7 dB` | `0.874 → 0.869` | `1.12 → 1.36` | `1.51 → 1.70` |
| **Battlefield Mix** | 0 dB | `0.0 → 3.6 dB` | `0.671 → 0.691` | `1.05 → 1.15` | `1.17 → 1.39` |
| **Battlefield Mix** | +5 dB | `5.0 → 5.4 dB` | `0.789 → 0.781` | `1.08 → 1.26` | `1.28 → 1.62` |
| **Machine-Gun Bursts** | 0 dB | `0.0 → 3.1 dB` | `0.659 → 0.692` | `1.06 → 1.13` | `1.15 → 1.34` |

### B. Embedded Real-Time Benchmark (NVIDIA Jetson Xavier, ONNX Runtime)
![Jetson Xavier Real-Time Benchmark](images/07_jetson_xavier_benchmark.png)

* **File Processing Speed:** `18.3 s` battlefield recording processed in **`1.52 s`** (**Real-Time Factor `RTF = 0.083`** — **12x faster than real time**).
* **Frame Latency & CPU Load:** Mean **`0.645 ms`** per `8 ms` audio frame (`99th percentile: 0.865 ms`, **`8.1%` CPU load**).

---

## 5. Datasets & Google Drive Access

Because full multi-hour speech and defence-noise training corpora exceed GitHub's 100 MB single-file limit, sample audio pairs are hosted directly in `audio_samples/` while the full training/evaluation datasets are stored on Google Drive:

* **Full Dataset (Google Drive):** *[Paste your shared Google Drive folder link here]*
* **Corpora Referenced:** Clean speech from **CMU ARCTIC** and **MS-SNSD** (Edinburgh VCTK + PTDB-TUG), synthetic multi-class defence noise bank (gunshots, machine gun, artillery, helicopter, missile whine, drones, sirens, armoured vehicles), and held-out **ESC-50** environmental clips.
* **Automated Download Script:**
  ```bash
  pip install gdown
  python scripts/download_datasets.py
  ```

---

## 6. Repository Structure & Documentation

```text
sear-defence-speech-enhancement/
├── README.md                                       # Project overview, architecture, metrics & dataset links
├── .gitignore                                      # Ignores large raw dataset archives (>100 MB)
├── audio_samples/
│   ├── noisy_input_sample.wav                      # Battlefield noisy input sample
│   └── enhanced_output_sample.wav                  # SEAR noise-cancelled output sample
├── docs/
│   ├── Abstract.pdf                                # Project abstract
│   ├── Technical_Guide_README.pdf                  # 11-page technical walkthrough & implementation guide
│   └── SEAR_Journal_Revised_Architecture.docx      # Full research paper manuscript
├── images/                                         # Architecture diagrams, spectrograms & Jetson benchmarks
└── scripts/
    └── download_datasets.py                        # Google Drive dataset download helper
```
