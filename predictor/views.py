import os
import joblib
import pandas as pd
from django.shortcuts import render
from django.conf import settings

# Load the model once when the app starts
MODEL_PATH = os.path.join(settings.BASE_DIR, 'predictor', 'ev_model.joblib')
try:
    model = joblib.load(MODEL_PATH)
except Exception as e:
    model = None
    print(f"Error loading model: {e}")

def index(request):
    prediction = None
    if request.method == 'POST':
        if model:
            try:
                # Extract features from POST request
                brand = request.POST.get('brand', '')
                top_speed_kmh = float(request.POST.get('top_speed_kmh', 0))
                battery_capacity_kwh = float(request.POST.get('battery_capacity_kwh', 0))
                efficiency_wh_per_km = float(request.POST.get('efficiency_wh_per_km', 0))
                acceleration_0_100_s = float(request.POST.get('acceleration_0_100_s', 0))
                drivetrain = request.POST.get('drivetrain', '')
                car_body_type = request.POST.get('car_body_type', '')

                # Create DataFrame with the exactly matching columns
                data = {
                    'brand': [brand],
                    'top_speed_kmh': [top_speed_kmh],
                    'battery_capacity_kwh': [battery_capacity_kwh],
                    'efficiency_wh_per_km': [efficiency_wh_per_km],
                    'acceleration_0_100_s': [acceleration_0_100_s],
                    'drivetrain': [drivetrain],
                    'car_body_type': [car_body_type]
                }
                df = pd.DataFrame(data)

                # Make prediction
                pred = model.predict(df)
                prediction = round(pred[0], 2)
            except Exception as e:
                prediction = f"Error processing input: {e}"
        else:
            prediction = "Model not loaded properly on the server."

    return render(request, 'predictor/index.html', {'prediction': prediction})
