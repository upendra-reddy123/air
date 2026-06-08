import pandas as pd
import numpy as np
import pickle
import os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score

def train_and_evaluate_models(data_path="dataset.csv", model_path="models.pkl"):
    """
    Loads dataset.csv, preprocesses the features, trains ML models,
    outputs comprehensive evaluation metrics, and serializes the trained models.
    """
    print(f"Loading dataset from: {os.path.abspath(data_path)}")
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"Dataset not found at {data_path}. Please run dataset_generator.py first.")
        
    df = pd.read_csv(data_path)

    # 1. Feature and Target Isolation
    numerical_features = ['Arriving_Flights_Per_Hour', 'Departing_Flights_Per_Hour', 'Active_Runways', 'Peak_Hour']
    categorical_features = ['Weather_Condition', 'Day_of_Week']
    
    X = df[numerical_features + categorical_features]
    
    # Target 1: Delay in minutes (for Linear Regression)
    y_delay = df['Predicted_Delay_Minutes']
    
    # Target 2: Congestion Level (for Logistic Regression: Low=0, High=1)
    y_congestion = df['Congestion_Level'].map({'Low': 0, 'High': 1})

    # 2. Train-Test Split (80% Training, 20% Testing)
    X_train, X_test, y_train_delay, y_test_delay = train_test_split(
        X, y_delay, test_size=0.2, random_state=42
    )
    # Align the train-test split for logistic regression target using same random_state
    _, _, y_train_cong, y_test_cong = train_test_split(
        X, y_congestion, test_size=0.2, random_state=42
    )

    # 3. Data Preprocessing Pipeline
    # Attempt to handle sparse output compatibility across scikit-learn versions safely
    try:
        encoder = OneHotEncoder(sparse_output=False, handle_unknown='ignore')
    except TypeError:
        # Fallback for older scikit-learn versions
        encoder = OneHotEncoder(sparse=False, handle_unknown='ignore')

    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), ['Arriving_Flights_Per_Hour', 'Departing_Flights_Per_Hour', 'Active_Runways', 'Peak_Hour']),
            ('cat', encoder, categorical_features)
        ]
    )

    # 4. Feature Preprocessing
    print("Preprocessing features (scaling numerical inputs and encoding categorical inputs)...")
    X_train_processed = preprocessor.fit_transform(X_train)
    X_test_processed = preprocessor.transform(X_test)

    # 5. Model 1: Linear Regression (Flight Delay Prediction)
    print("Training Linear Regression model...")
    lr_model = LinearRegression()
    lr_model.fit(X_train_processed, y_train_delay)
    
    # Predict and Evaluate Delay
    y_pred_delay = lr_model.predict(X_test_processed)
    mae_delay = mean_absolute_error(y_test_delay, y_pred_delay)
    mse_delay = mean_squared_error(y_test_delay, y_pred_delay)
    rmse_delay = np.sqrt(mse_delay)
    r2_delay = r2_score(y_test_delay, y_pred_delay)

    # 6. Model 2: Logistic Regression (Congestion Level Classification)
    print("Training Logistic Regression model...")
    log_reg_model = LogisticRegression(max_iter=1000, random_state=42)
    log_reg_model.fit(X_train_processed, y_train_cong)
    
    # Predict Class and Probabilities
    y_pred_cong = log_reg_model.predict(X_test_processed)
    y_prob_cong = log_reg_model.predict_proba(X_test_processed)[:, 1] # Probability of High Congestion (class 1)
    
    # Evaluate Congestion Prediction
    acc_cong = accuracy_score(y_test_cong, y_pred_cong)
    prec_cong = precision_score(y_test_cong, y_pred_cong)
    rec_cong = recall_score(y_test_cong, y_pred_cong)
    f1_cong = f1_score(y_test_cong, y_pred_cong)
    auc_cong = roc_auc_score(y_test_cong, y_prob_cong)

    # 7. Print Evaluation Reports (Academic/Viva Quality)
    print("\n" + "="*50)
    print("      EVALUATION METRICS & RESULTS FOR VIVA      ")
    print("="*50)
    print("\n--- MODEL 1: LINEAR REGRESSION (Delay Prediction) ---")
    print(f"Mean Absolute Error (MAE)  : {mae_delay:.4f} minutes")
    print(f"Mean Squared Error (MSE)   : {mse_delay:.4f}")
    print(f"Root Mean Squared Error (RMSE): {rmse_delay:.4f} minutes")
    print(f"R-squared Score (R²)       : {r2_delay:.4f} ({r2_delay*100:.2f}% variance explained)")

    print("\n--- MODEL 2: LOGISTIC REGRESSION (Congestion Level Classification) ---")
    print(f"Accuracy Score             : {acc_cong:.4f} ({acc_cong*100:.2f}%)")
    print(f"Precision Score            : {prec_cong:.4f}")
    print(f"Recall Score (Sensitivity) : {rec_cong:.4f}")
    print(f"F1-Score                   : {f1_cong:.4f}")
    print(f"ROC-AUC Score              : {auc_cong:.4f}")
    print("="*50 + "\n")

    # 8. Serialization of Artifacts
    # Save the preprocessing pipeline, models, and feature metadata in a pickle file
    model_data = {
        'preprocessor': preprocessor,
        'lr_model': lr_model,
        'log_reg_model': log_reg_model,
        'numerical_features': numerical_features,
        'categorical_features': categorical_features
    }

    with open(model_path, 'wb') as f:
        pickle.dump(model_data, f)
    print(f"Models and preprocessor serialized successfully to: {os.path.abspath(model_path)}")

if __name__ == "__main__":
    train_and_evaluate_models()
