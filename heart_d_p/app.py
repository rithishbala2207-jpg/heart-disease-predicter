from flask import Flask, request, jsonify, render_template
import pickle
import pandas as pd
import numpy as np

app = Flask(__name__)

# Predefined feature order to match training DataFrame exactly
FEATURES = ['age', 'sex', 'dataset', 'cp', 'trestbps', 'chol', 'fbs', 
            'restecg', 'thalch', 'exang', 'oldpeak', 'slope', 'ca', 'thal']

# Load the pipeline once at server startup
def load_trained_pipeline():
    try:
        with open('heart_model.pkl', 'rb') as f:
            pipeline = pickle.load(f)
        return pipeline
    except Exception as e:
        print(f"Error loading model: {e}")
        return None

model_pipeline = load_trained_pipeline()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if model_pipeline is None:
        return jsonify({'status': 'error', 'message': 'Model not loaded.'}), 500
    
    try:
        data = request.get_json()

        # 1. Convert numeric fields to float/int
        numeric_fields = ['age', 'trestbps', 'chol', 'thalch', 'oldpeak', 'ca']
        for field in numeric_fields:
            if data.get(field) is not None:
                data[field] = float(data[field])

        # 2. Convert yes/no fields to boolean (matching user logic)
        # Note: If frontend sends "Yes"/"No", we convert here.
        # If frontend sends "True"/"False", this logic needs to be consistent.
        data['fbs'] = (data.get('fbs') == "Yes")
        data['exang'] = (data.get('exang') == "Yes")

        # 3. Create dataframe with strict column order
        input_df = pd.DataFrame([data])[FEATURES]

        # 4. Predict
        prediction = int(model_pipeline.predict(input_df)[0])
        probabilities = model_pipeline.predict_proba(input_df)[0]
        prob = probabilities[prediction]

        return jsonify({
            "status": "success",
            "prediction": "Heart Disease Detected" if prediction == 1 else "No Heart Disease",
            "probability": f"{round(prob * 100, 2)}%"
        })

    except Exception as e:
        import traceback
        print(traceback.format_exc())
        return jsonify({"status": "error", "message": str(e)}), 400

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)
