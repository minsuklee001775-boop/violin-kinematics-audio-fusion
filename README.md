# Kinematic Extraction and Bayesian Modeling Pipeline
**MSc Performance Science Thesis Repository | Royal College of Music**

This repository contains the data extraction and statistical modeling pipeline ($N=100$) developed to analyze biomechanical constraints and acoustic features in high-load motor tasks. The computational methodology provides the baseline architecture for subsequent research in clinical ergonomics and Healthcare HCI.

## 1. Pipeline Architecture
The pipeline replaces observational assessment with automated variable extraction:

* **Kinematic Tracking:** Utilized `YOLOv8-Pose` for 2D markerless spatial tracking. 
  * *Spatial Occupancy* ($X_{Spatial}$): Measures proximal joint displacement.
  * *Kinematic Jerk* ($X_{Jerk}$): Derived via Savitzky-Golay filtering to measure the rate of change of acceleration (indexing muscular co-contraction).
* **Acoustic Integration:** Extracted spectral features using PCA. Computed acousto-kinematic synchronization ($X_{Sync}$) via Dynamic Time Warping (DTW).
* **Statistical Modeling:** Deployed a Bayesian Generalized Linear Mixed Model (GLMM), evaluated via Pareto Smoothed Importance Sampling (PSIS-LOO), to analyze within-subject variance.

## 2. Empirical Findings

* **Synchronization Ceiling:** Acousto-kinematic synchronization ($X_{Sync}$) exhibited a statistical ceiling effect. It functions as a baseline prerequisite for the task, not a variable determining higher evaluative outcomes.
* **Biomechanical Anchoring:** Introduction of higher mechanical task constraints resulted in a statistically significant reduction in $X_{Spatial}$. This quantitative contraction indicates the active freezing of proximal degrees of freedom to maintain distal motor precision.
* **Kinematic Variance:** Increases in $X_{Jerk}$, representing biomechanical inefficiency and unmanaged mechanical energy, negatively correlated with evaluative success. Intra-individual system stability was the primary determinant of the outcome.

## 3. Extension to Healthcare HCI
This methodology—quantifying physical tension via kinematic jerk and spatial occupancy—is directly translated into my PhD proposal. The architecture will be adapted to process native sensor data from clinical control interfaces (e.g., robotic surgical consoles) to trigger adaptive haptic interventions upon breaching predefined kinematic variance thresholds.
