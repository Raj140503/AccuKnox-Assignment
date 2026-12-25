# Student Score Analytics

A Python-based data analytics application that retrieves student examination records from a REST API, validates academic scores, calculates individual and overall averages, and generates a performance visualization.

## Features

- Fetches student examination records from an external REST API.
- Validates and processes student score data using Pandas.
- Handles missing, invalid, and out-of-range score values.
- Calculates individual student averages.
- Computes the overall class average.
- Identifies the top 20 students by average score.
- Generates a horizontal bar chart using Matplotlib.
- Includes logging and API error handling.

## Technology Stack

- Python 3.12
- Requests
- Pandas
- Matplotlib
- REST API

## Dataset

Source: [Sling Academy Student Scores API](https://api.slingacademy.com/v1/sample-data/files/student-scores.json)

The application retrieves student records containing scores across seven subjects.

## Project Structure

```text
StudentScoreAnalytics/
│
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
└── student_score_analysis.png
```

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/Raj140503/AccuKnox-Assignment.git
```

### 2. Navigate to the project directory

```bash
cd AccuKnox-Assignment/StudentScoreAnalytics
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

## Output

The application displays:
- Total records retrieved.
- Number of valid student records processed.
- Overall class average.
- Top five students by average score.

It also generates `student_score_analysis.png`, a chart showing the top 20 student averages against the overall class average.

## Purpose

This project demonstrates practical Python programming, REST API integration, data validation, data processing, statistical analysis, and data visualization.
