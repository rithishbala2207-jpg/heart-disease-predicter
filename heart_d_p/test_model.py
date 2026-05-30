import pickle
import pandas as pd
import numpy as np

with open('heart_model.pkl', 'rb') as f:
    model = pickle.load(f)

# TEST PROFILE: Matches the screenshot's 'healthy' parameters
data = {
    'age': 45.0,
    'sex': 'Male',
    'dataset': 'Cleveland',
    'cp': 'non-anginal pain',
    'trestbps': 120.0,
    'chol': 180.0,
    'fbs': False, # Result of (data.get('fbs') == "Yes") in app.py
    'restecg': 'normal',
    'thalch': 172.0,
    'exang': False, # Result of (data.get('exang') == "Yes") in app.py
    'oldpeak': 0.0,
    'slope': 'upsloping',
    'ca': 0.0,
    'thal': 'normal'
}

FEATURES = ['age', 'sex', 'dataset', 'cp', 'trestbps', 'chol', 'fbs', 
            'restecg', 'thalch', 'exang', 'oldpeak', 'slope', 'ca', 'thal']

input_df = pd.DataFrame([data])[FEATURES].copy()

# Ensure we send the correct types that the pipeline expects
# num_cols = ['age', 'trestbps', 'chol', 'thalch', 'oldpeak', 'ca']
# cat_cols = ['sex', 'dataset', 'cp', 'restecg', 'slope', 'thal', 'fbs', 'exang']
# The pipeline handles this but let's be safe.

prediction = int(model.predict(input_df)[0])
probabilities = model.predict_proba(input_df)[0]

print(f"Prediction: {'DISEASE' if prediction == 1 else 'NO DISEASE'}")
print(f"Confidence: {probabilities[prediction]*100:.2f}%")
