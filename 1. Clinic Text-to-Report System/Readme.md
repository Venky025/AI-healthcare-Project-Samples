# Clinical Text-to-Report System

## Overview
This project provides a **clinical data extraction and report generation system**.
It extracts entities such as **patient name, age, blood type, vitals, and other medical measurements** from raw text using a custom **NER module** and generates **professional PDF reports**.

The repository contains:
- **`NER_module.py`** — Handles clinical Named Entity Recognition post-processing logic.
- **`Pdf.py`** — Generates detailed PDF reports from extracted entities.
- **`app.py`** and **`app.kv`** — Core Kivy/KivyMD application files managing the UI and flow.
- **`Faker.ipynb`** — Generates synthetic datasets for fine-tuning and testing.
- **`Data/`** — Includes anonymized or synthetic data samples.
- **`Output PDFs/`** — Stores example generated PDF reports.
- **`UI Screenshots/`** — Contains visuals of the application interface.
- **`requirements.txt`** — Lists Python dependencies for setting up the environment.
- **`README.md`** — Project overview and documentation.

> **Note:** full models **not included** for privacy reasons.

---

## Features
- Extracts **patient details, vitals, and lab measurements** from text input
- Handles **Conflicts and overlapping** of several input data like circumferences and find them accurately
- Generates **PDF reports** with optional doctor info and logo
- Lightweight **Kivy + KivyMD GUI** for data input and report preview

---

## Repository Structure
```
├── Data/ # Sample/anonymized CSVs
├── Output PDFs/ # Generated PDF reports
├── UI Screenshots/ # Photos of application UI
├── app.kv # kv file for Kivy program
├── app.py # Kivy/KivyMD application
├── Faker.ipynb # Synthetic data generation using Faker
├── NER_module.py # Clinical NER post-processing logic
├── Pdf.py # PDF generation module
├── README.md
└── requirements.txt # Python package dependencies
```

## Installation

1. **Clone the repository**

git clone <your-repo-url>
cd <your-repo-folder>

2. Install dependencies:

pip install -r requirements.txt

## Usage

1. import modules and Run

from NER_module import entity_extraction
from Pdf import generate_pdf

text = "Patient name Sri Venkat, age 22, Height 180cm, Weight 90kg."
entities = entity_extraction(text)
generate_pdf(entities)

2. Run the GUI:

python app.py
