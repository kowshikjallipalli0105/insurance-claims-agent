# Autonomous Insurance Claims Processing Agent

## Overview
This project implements a lightweight autonomous agent that processes FNOL
(First Notice of Loss) documents and routes insurance claims automatically.

## Features
- Extracts key claim fields from ACORD FNOL PDF
- Identifies missing mandatory information
- Applies business routing rules
- Produces explainable JSON output

## Tech Stack
- Python
- pdfplumber
- Rule-based decision engine

## How to Run
1. Install dependencies:
   pip install -r requirements.txt

2. Place FNOL PDF inside sample_input/

3. Run:
   python main.py

4. Output is generated in output.json

## Routing Rules
- Damage < 25,000 → Fast-track
- Missing fields → Manual Review
- Fraud keywords → Investigation Flag
- Injury claims → Specialist Queue
