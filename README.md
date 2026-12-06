# Mental Health Score Prediction

A Machine Learning based web application that predicts students' mental health scores using social media usage patterns and lifestyle factors.

## Project Overview

This project uses Machine Learning to estimate a student's mental health score based on factors such as daily social media usage, sleep hours, physical activity, academic details, and other lifestyle habits.

The application provides an interactive interface built with Streamlit and a prediction API developed using FastAPI.

## Features

- Predict student mental health scores.
- Interactive web interface using Streamlit.
- FastAPI backend for model predictions.
- Machine Learning model integration.
- User-friendly prediction interface.
- Organized project structure.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- FastAPI
- Joblib

## Project Structure

```text
Mental_Health_Score_Prediction/
│
├── backend/
│   └── main.py
│
├── dataset/
│   └── Student Social Media And Mental Health Impact.csv
│
├── models/
│   └── Mental_Health_Model.pkl
│
├── notebooks/
│   └── Mental_Health_Score_Prediction.ipynb
│
├── app.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/chauhanrashmi78/Mental_Health_Score_Prediction.git
```

### 2. Navigate to Project Folder

```bash
cd Mental_Health_Score_Prediction
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

### 1. Start FastAPI Backend

Open a terminal and run:

```bash
uvicorn backend.main:app --reload
```

Backend API:

```text
http://127.0.0.1:8000
```

### 2. Start Streamlit Frontend

Open another terminal and run:

```bash
streamlit run app.py
```

The application will open in your browser.

## Disclaimer

This project is developed for educational and learning purposes only. The predicted score is not a medical diagnosis and should not be used as a substitute for professional mental health assessment.

## Author

**Rashmi Chauhan**

GitHub: [chauhanrashmi78](https://github.com/chauhanrashmi78)
