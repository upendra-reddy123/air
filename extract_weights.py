import pickle
import numpy as np

with open("models.pkl", "rb") as f:
    model_data = pickle.load(f)

preprocessor = model_data['preprocessor']
lr_model = model_data['lr_model']
log_reg_model = model_data['log_reg_model']

# Numerical scaling parameters
num_transformer = preprocessor.named_transformers_['num']
means = num_transformer.mean_
scales = num_transformer.scale_

# Categorical one-hot categories
cat_transformer = preprocessor.named_transformers_['cat']
categories = cat_transformer.categories_

print("=== SCALER PARAMETERS ===")
print("Numerical features:", ['Arriving_Flights_Per_Hour', 'Departing_Flights_Per_Hour', 'Active_Runways', 'Peak_Hour'])
print("Means:", list(means))
print("Scales:", list(scales))

print("\n=== CATEGORIES ===")
print("Weather categories:", list(categories[0]))
print("Day of week categories:", list(categories[1]))

print("\n=== LINEAR REGRESSION (DELAY) ===")
print("Intercept:", lr_model.intercept_)
print("Coefficients:", list(lr_model.coef_))

print("\n=== LOGISTIC REGRESSION (CONGESTION) ===")
print("Intercept:", list(log_reg_model.intercept_))
print("Coefficients:", list(log_reg_model.coef_[0]))
