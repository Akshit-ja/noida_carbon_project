"""
Train and save the carbon prediction ML model
Uses the Noida Carbon Workload dataset
"""
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import joblib
import os

print("🔧 Training Carbon Prediction Model...")
print("=" * 60)

# Load dataset
data_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'noida_carbon_workload_dataset.csv')
print(f"📊 Loading dataset from: {data_path}")
df = pd.read_csv(data_path)
print(f"✅ Loaded {len(df)} samples")
print(f"Features: {list(df.columns)}")
print()

# Prepare features
print("🔄 Preparing features...")

# Encode categorical variables
label_encoders = {}
for col in ['location', 'model_type']:
    if col in df.columns:
        le = LabelEncoder()
        df[col + '_encoded'] = le.fit_transform(df[col])
        label_encoders[col] = le

# Define features and target
feature_columns = [
    'job_size', 
    'schedule_hour', 
    'num_tasks', 
    'renewable_fraction',
    'location_encoded',
    'model_type_encoded',
    'carbon_intensity'
]

# Check which features exist
available_features = [col for col in feature_columns if col in df.columns or col.replace('_encoded', '') in df.columns]
print(f"Available features: {available_features}")

X = df[available_features]
y = df['carbon_emissions']

print(f"✅ Feature matrix shape: {X.shape}")
print(f"✅ Target vector shape: {y.shape}")
print()

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(f"📊 Training samples: {len(X_train)}")
print(f"📊 Testing samples: {len(X_test)}")
print()

# Train Random Forest model
print("🌲 Training Random Forest Regressor...")
model = RandomForestRegressor(
    n_estimators=100,
    max_depth=20,
    min_samples_split=5,
    min_samples_leaf=2,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)
print("✅ Model trained!")
print()

# Evaluate
train_score = model.score(X_train, y_train)
test_score = model.score(X_test, y_test)
print(f"📈 Training R² Score: {train_score:.4f}")
print(f"📈 Testing R² Score: {test_score:.4f}")
print()

# Feature importance
feature_importance = pd.DataFrame({
    'feature': available_features,
    'importance': model.feature_importances_
}).sort_values('importance', ascending=False)

print("🎯 Feature Importance:")
print(feature_importance.to_string(index=False))
print()

# Save model
model_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'carbon_model.pkl')
print(f"💾 Saving model to: {model_path}")

# Save model with metadata
model_data = {
    'model': model,
    'feature_columns': available_features,
    'label_encoders': label_encoders,
    'train_score': train_score,
    'test_score': test_score
}

joblib.dump(model_data, model_path)
print("✅ Model saved successfully!")
print()

# Test prediction
print("🧪 Testing prediction...")
sample = X_test.iloc[0:1]
prediction = model.predict(sample)[0]
actual = y_test.iloc[0]
print(f"Sample prediction: {prediction:.2f} kg CO₂")
print(f"Actual value: {actual:.2f} kg CO₂")
print(f"Error: {abs(prediction - actual):.2f} kg CO₂")
print()

print("=" * 60)
print("✨ Model training complete!")
print(f"📁 Model location: {model_path}")
print("🚀 Ready to use in the backend!")
