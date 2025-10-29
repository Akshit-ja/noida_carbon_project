import joblib
import os

print("\n" + "="*60)
print("🔍 MODEL VERIFICATION")
print("="*60 + "\n")

model_path = 'data/carbon_model.pkl'

if not os.path.exists(model_path):
    print("❌ ERROR: Model file not found!")
    print(f"   Looking for: {os.path.abspath(model_path)}")
    exit(1)

# Load model
model_data = joblib.load(model_path)
print("✅ Model loaded successfully!")
print(f"\n📊 Model Details:")
print(f"   • Type: {model_data.get('model_type', 'Unknown')}")
print(f"   • Training R² Score: {model_data['train_score']:.4f} ({model_data['train_score']*100:.2f}%)")
print(f"   • Features: {len(model_data['feature_columns'])} features")
print(f"\n🎯 Feature Names:")
for i, feat in enumerate(model_data['feature_columns'], 1):
    print(f"   {i}. {feat}")

print(f"\n📁 Model Location:")
print(f"   {os.path.abspath(model_path)}")

file_size = os.path.getsize(model_path) / 1024
print(f"\n💾 File Size: {file_size:.2f} KB")

print("\n" + "="*60)
print("✅ Model is ready to use in your backend!")
print("="*60 + "\n")
