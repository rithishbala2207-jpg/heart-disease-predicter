# Heart Disease Prediction AI Web Application

This project is a complete end-to-end AI system that predicts the likelihood of heart disease in a patient based on medical parameters. It using a **Decision Tree Classifier** trained on the UCI Heart Disease dataset.

## Project Structure
- `app.py`: Flask backend API.
- `train_model.py`: Script to train the Decision Tree model and evaluate its performance.
- `generate_data.py`: Script to generate a synthetic dataset (used if the original CSV is missing).
- `heart_disease_uci.csv`: The dataset used for training.
- `heart_model.pkl`: The serialized trained model.
- `templates/index.html`: Modern, responsive frontend interface.
- `static/`: Contains CSS and JS for the frontend.
- `requirements.txt`: List of Python dependencies.

## Features
- **AI Model**: Decision Tree Classifier with classification report, accuracy, and confusion matrix.
- **Preprocessing**: Handles missing values, performs one-hot encoding for categorical features, and binarizes the target.
- **Web Interface**: Clean, medical-style UI with blue theme.
- **Dynamic Predictions**: Real-time fetching of predictions from the Flask backend.
- **Prediction Probability**: Shows the confidence score of the AI's prediction.
- **Input Validation**: Ensures medical parameters are within realistic ranges.
- **Visualizations**: Automatically generates Decision Tree and Feature Importance plots.

## Installation & Setup

### 1. Pre-requisites
- Python 3.8 or above installed.
- Pip package manager.

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Train the Model
Run the following command to train the model and generate the serialization file:
```bash
python train_model.py
```
*Note: If `heart_disease_uci.csv` is missing, run `python generate_data.py` first.*

### 4. Run the Application (Localhost)
Start the Flask server:
```bash
python app.py
```
Open your browser and navigate to `http://localhost:5000`.

## Deployment Guide

### Deploying to Render
1. Connect your GitHub repository to Render.
2. Select "Web Service".
3. Use the following settings:
   - **Environment**: `Python`
   - **Build Command**: `pip install -r requirements.txt && python train_model.py`
   - **Start Command**: `gunicorn app:app`
4. Set the port to `5000`.

### Deploying to HuggingFace Spaces
1. Create a new Space on HuggingFace and select **Docker** or **Streamlit/Flask** SDK.
2. If using Docker, create a `Dockerfile`:
   ```dockerfile
   FROM python:3.9
   WORKDIR /app
   COPY . .
   RUN pip install -r requirements.txt
   RUN python train_model.py
   EXPOSE 7860
   CMD ["python", "app.py"]
   ```
3. Set the server to run on `0.0.0.0` and port `7860`.

## Screenshots
Below are the key visualizations generated during model training:
1. **Decision Tree Visualization**: Located at `static/images/decision_tree.png`.
2. **Feature Importance Plot**: Located at `static/images/feature_importance.png`.

## License
MIT License. For educational purposes only.
