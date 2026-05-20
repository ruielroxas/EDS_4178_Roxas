# Engineering Data Systems Pipeline (EDS)

## Student Info
* **Student Name:** Ruiel Roxas
* **Student ID:** TUPM-25-4178
* **Course:** Computer Programming 1
* **Academic Year:** 2026
* **Assigned Engineering Pillar:** Pillar 8 — AI Model Performance Metrics
* **Assigned Topic ID:** AIP-04: Token Generation Decay (Model Inference Logs)
* **Reporting Standard:** IEEE Two-Column Research Format

---

## What This Project Does
This project implements a robust, automated data engineering and analytics pipeline built completely inside an Object-Oriented Programming (OOP) framework in Python. The system is designed to ingest high-frequency typing and device telemetry logs, clean the records programmatically, perform numerical matrix computations using primitive NumPy array architectures, and auto-generate publication-grade visualizations.

By decoupling individual system tasks into modular modules, the pipeline acts as a scalable processing script capable of handling large telemetry arrays without experiencing software execution crashes.

---

## File Structure
The workspace is organized according to the mandatory structure required for software validation:

```text
EDS_4178_Roxas/
├── data/
│   ├── dataset_original.csv  
│   └── dataset_cleaned.csv   
├── outputs/
│   ├── static_histogram.png  
│   ├── static_boxplot.png    
│   ├── static_heatmap.png    
│   ├── animation_trend.html  
│   └── animation_distribution.html 
├── main.py                   
├── requirements.txt          
└── README.md                 