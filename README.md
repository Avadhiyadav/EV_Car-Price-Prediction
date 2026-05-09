# EV Range Predictor

This project contains an interactive web application that predicts the range of an electric vehicle based on its specifications, using a Machine Learning model. 

The application is built with **Django** for the backend, **scikit-learn** for the ML model, and Vanilla CSS/HTML for a sleek, modern front-end user interface.

## Project Structure

```text
Internship/
├── manage.py                   # Django management script
├── db.sqlite3                  # Django default database
├── requirements.txt            # Python dependencies
├── README.md                   # This file
│
├── ev_project/                 # Django core configuration folder
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── predictor/                  # Django app for the range prediction
│   ├── ev_model.joblib         # The exported Gradient Boosting machine learning model
│   ├── views.py                # Core logic for handling user input and generating predictions
│   ├── urls.py                 # App routing
│   └── templates/
│       └── predictor/
│           └── index.html      # The web interface template
│
└── ml_training/                # Machine learning development folder
    ├── ev.py                   # Script for training, evaluating, and exporting models
    └── electric_vehicles_spec_2025.csv  # Dataset used for training
```

## Setup Instructions

1. **Ensure Python is installed** (version 3.8+ recommended).
2. **Install the dependencies:**
   Open a terminal in the root directory (`Internship/`) and run:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run the Web Application

To launch the web interface, run the Django development server from the root directory:
```bash
python manage.py runserver
```

Once the server is running, open your web browser and navigate to:
[http://localhost:8000/](http://localhost:8000/)

Enter the specifications of an EV to get a real-time range estimation!

## How to Retrain the Model

If you have updated the dataset (`electric_vehicles_spec_2025.csv`) with new cars, you can retrain the model to capture the latest trends:

1. Navigate to the `ml_training` directory:
   ```bash
   cd ml_training
   ```
2. Run the machine learning script:
   ```bash
   python ev.py
   ```
   *This script will train Linear Regression, Random Forest, and Gradient Boosting models, select the one with the highest accuracy, and output a new `ev_model.joblib` file.*
3. Move the newly generated model into the web app's directory to apply the updates:
   ```bash
   move ev_model.joblib ..\predictor\
   ```
4. Restart your Django server.
