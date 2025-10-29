"""
FAST Training Script - Creates carbon prediction model in seconds
"""
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder
import joblib
import os

print("⚡ FAST Model Training - Creating carbon_model.pkl...")

# Load dataset - go up two levels to project root
data_path = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'noida_carbon_workload_dataset.csv')
print(f"📂 Looking for dataset at: {data_path}")
df = pd.read_csv(data_path)
print(f"✅ Loaded {len(df)} samples")

# Encode categorical variables
label_encoders = {}
for col in ['location', 'model_type']:
    if col in df.columns:
        le = LabelEncoder()
        df[col + '_encoded'] = le.fit_transform(df[col])
        label_encoders[col] = le

# Define features
feature_columns = [
    'job_size', 
    'schedule_hour', 
    'num_tasks', 
    'renewable_fraction',
    'location_encoded',
    'model_type_encoded',
    'carbon_intensity'
]

X = df[feature_columns]
y = df['carbon_emissions']

# Use LinearRegression - MUCH FASTER than RandomForest
print("🚀 Training Linear Regression model (fast)...")
model = LinearRegression()
model.fit(X, y)
print("✅ Model trained!")

# Calculate simple accuracy
train_score = model.score(X, y)
print(f"📊 Training R² Score: {train_score:.4f}")

# Save model
model_data = {
    'model': model,
    'feature_columns': feature_columns,
    'label_encoders': label_encoders,
    'model_type': 'LinearRegression',
    'train_score': train_score
}

output_path = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'carbon_model.pkl')
joblib.dump(model_data, output_path)
print(f"💾 Model saved to: {output_path}")
print("=" * 60)
print("✅ COMPLETE! Your carbon_model.pkl is ready to use!")
print("⚡ This took just a few seconds instead of minutes!")
