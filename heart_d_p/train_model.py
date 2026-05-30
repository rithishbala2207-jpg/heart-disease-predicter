import pandas as pd
import numpy as np
import pickle
import traceback
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

def train():
    try:
        print("Training with clean hand-crafted data...")
        df = pd.read_csv('heart_disease_uci.csv')
        
        # Select features manually to avoid mixed-type column issues
        FEATURES = ['age', 'sex', 'dataset', 'cp', 'trestbps', 'chol', 'fbs', 
                    'restecg', 'thalch', 'exang', 'oldpeak', 'slope', 'ca', 'thal']
        X = df[FEATURES].copy()
        
        # Convert target
        y = (df['num'] > 0).astype(int)

        # Build Preprocessing
        # Numeric: force to float
        num_cols = ['age', 'trestbps', 'chol', 'thalch', 'oldpeak', 'ca']
        for col in num_cols:
            X[col] = pd.to_numeric(X[col], errors='coerce')
        
        # Categorical: force to string
        cat_cols = ['sex', 'dataset', 'cp', 'restecg', 'slope', 'thal', 'fbs', 'exang']
        for col in cat_cols:
            X[col] = X[col].astype(str)

        preprocessor = ColumnTransformer(
            transformers=[
                ('num', SimpleImputer(strategy='median'), num_cols),
                ('cat', Pipeline(steps=[
                    ('imputer', SimpleImputer(strategy='most_frequent')),
                    ('onehot', OneHotEncoder(handle_unknown='ignore', sparse_output=False))
                ]), cat_cols)
            ]
        )

        model = Pipeline(steps=[
            ('preprocessor', preprocessor),
            ('classifier', RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42))
        ])

        model.fit(X, y)
        
        with open('heart_model.pkl', 'wb') as f:
            pickle.dump(model, f)
        print("✨ Model built and saved successfully.")

    except Exception:
        traceback.print_exc()

if __name__ == "__main__":
    train()
