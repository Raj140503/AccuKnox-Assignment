# StudentScoreAnalytics – Student Performance Analysis

A Python-based data analytics application that retrieves student examination records from a REST API, validates and processes academic scores, calculates performance averages, and generates visual insights using Matplotlib.

## Project Overview

StudentScoreAnalytics demonstrates an end-to-end data analytics workflow using Python, REST API integration, Pandas, and data visualization.

The application retrieves student records from a public API, cleans and validates subject scores, calculates individual student averages and the overall class average, and generates a bar chart highlighting the top-performing students.

## Features

- **REST API Integration:** Retrieves student examination records from an external API.
- **Data Cleaning:** Handles missing, invalid, and inconsistent score values.
- **Data Validation:** Validates required columns and ensures scores fall within the expected range of 0–100.
- **Data Processing:** Calculates individual student averages across available subjects.
- **Class Performance Analysis:** Computes the overall class average.
- **Data Visualization:** Generates a bar chart showing the top 20 students.
- **Performance Benchmarking:** Displays the class average as a reference line.
- **Logging and Error Handling:** Tracks API requests and application execution.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3 | Application development |
| Requests | REST API communication |
| Pandas | Data cleaning and analysis |
| Matplotlib | Data visualization |
| Logging | Execution monitoring |

## Project Structure

```text
StudentScoreAnalytics/
│
├── app.py                      # Main application
├── requirements.txt            # Python dependencies
├── student_score_analysis.png  # Generated performance chart
├── README.md                   # Project documentation
└── .gitignore                  # Git ignored files
```

## API Information

**API Provider:** Sling Academy

**Endpoint:**

```text
https://api.slingacademy.com/v1/sample-data/files/student-scores.json
```

The API provides student examination records containing:

- Student first name and last name
- Mathematics score
- History score
- Physics score
- Chemistry score
- Biology score
- English score
- Geography score

## Installation and Setup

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

### 4. Activate the virtual environment

**Windows PowerShell:**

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

## Data Analysis Workflow

The application follows these steps:

1. **Data Retrieval:** Connects to the student scores API and retrieves student records.
2. **Data Validation:** Checks the response structure and required subject columns.
3. **Data Cleaning:** Converts score fields into numeric values and handles invalid or missing records.
4. **Performance Calculation:** Calculates individual student averages across subjects.
5. **Class-Level Analysis:** Computes the overall average score across valid student records.
6. **Visualization:** Displays the top 20 students using a bar chart and compares their performance against the class average.

## Visualization

The application generates a chart named `student_score_analysis.png`.

The visualization includes:
- Top 20 students ranked by average examination scores.
- Individual average scores.
- A dashed reference line representing the overall class average.
- Student names and performance comparisons.

![Student Score Analysis](student_score_analysis.png)

## Example Execution

```text
Connecting to student scores API...
Successfully retrieved 2000 student records.

========== STUDENT DATASET ==========
Total students retrieved: 2000
```

The application subsequently processes the records, calculates averages, and generates the performance chart.

## Key Concepts Demonstrated

- REST API integration
- Data ingestion and processing
- Data cleaning and validation
- Exploratory data analysis
- Pandas DataFrame operations
- Statistical average calculations
- Data visualization
- Error handling and logging

## Author

**Raj Patil**

GitHub: https://github.com/Raj140503

---

**Project:** StudentScoreAnalytics  
**Purpose:** Student performance analysis and data visualization using Python.
