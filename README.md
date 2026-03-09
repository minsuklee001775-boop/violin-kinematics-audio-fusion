# Decoding the Adjudicator’s Eye: Multimodal Sensory Integration in Musical Performance (Pilot Study)

This repository contains the end-to-end pilot pipeline ($N=14$) for my MSc Performance Science dissertation at the Royal College of Music. 

The objective is to computationally model human auditory and visual perception, specifically testing the **"Sight over Sound"** paradigm in elite musical adjudication by fusing visual kinematics and acoustic features.

## ⚙️ 1. Pipeline Architecture
Rather than relying on subjective observation, this study engineered an automated multimodal Machine Learning pipeline:
* **Visual Kinematics:** Extracted raw time-series via `MediaPipe` (0.10.14), normalized to spine length, and applied hierarchical smoothing (Butterworth low-pass & Savitzky-Golay filters) to derive velocity, acceleration, and kinematic jerk.
* **Acoustics:** Extracted concurrent spectral and temporal features (RMS Energy, Spectral Centroid, MFCCs) via `Librosa`.
* **Classification:** Evaluated Modalities via Non-parametric statistics (Mann-Whitney U) and Linear SVM with Leave-One-Out Cross-Validation (LOOCV).

## 📊 2. Key Pilot Findings

### A. The Tension of Constraints: Kinematic Jerk
Analysis revealed a profound trend connecting biomechanical constraints with movement efficiency. Under extreme technical constraints (Paganini Caprices), non-winners exhibited approximately **3x higher Kinematic Jerk** (R_Wrist_ISJ) compared to winners, quantitatively capturing the concept of *effortless mastery*.

![Kinematic Jerk Comparison](bach_Paga.png)

*(Note: General feature distributions and p-values are also visualized in `feature.png`)*

### B. Feature Importance: AI's Visual Preferences
A Random Forest baseline demonstrated that AI prioritizes *structural predictability* over the mere quantity of movement. **Kinematic Entropy (29.2%)** and **Spatial Occupancy Std (24.5%)** emerged as the strongest predictors of success.

![Feature Importance](feature%20importance.png)

### C. The Modality Question: Sight over Sound
A Linear SVM was trained to predict the competition outcome (Winner vs. Non-Winner) using distinct sensory modalities.

* **Visual-Only Model:** 64.3% Accuracy
* **Audio-Only Model:** 42.9% Accuracy
* **Fused Model:** 50.0% Accuracy

**Insight:** At the elite tier, where acoustic variance is heavily normalized, visual kinematics dominate the adjudicators' decision-making process. The performance drop in the Fused Model computationally replicates the human cognitive phenomenon of multisensory interference described in Tsay (2013).

![Modality Comparison](Prediction%20power.png)

## 🚀 3. Next Steps
The pilot confirms the mathematical robustness and conceptual validity of the extraction pipeline (no NaN/Inf explosions post-derivation). The next phase involves scaling the extraction to a global macro-dataset ($N=40$) to achieve robust statistical power and refine the fusion architectures.
