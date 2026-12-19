import os
import joblib  # For .joblib files

# Get the correct base directory for the 'cancer' app
BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # Points to 'cancer/'

# Define the correct paths for the ML models
model_paths = {
    "lung": os.path.join(BASE_DIR, 'ml_models', 'resnet_lung.joblib'),
    "breast": os.path.join(BASE_DIR, 'ml_models', 'resnet_model_breast.joblib'),
    "vgg": os.path.join(BASE_DIR, 'ml_models', 'vgg_model.joblib'),
}

# Ensure the models exist before loading
for name, path in model_paths.items():
    if not os.path.exists(path):
        raise FileNotFoundError(f"Error: Model file not found -> {path}")

# Load the models
model1 = joblib.load(model_paths["lung"])
model2 = joblib.load(model_paths["breast"])
model3 = joblib.load(model_paths["vgg"])

# Prediction functions
def predict_model1(data):
    return model1.predict([data])

def predict_model2(data):
    return model2.predict([data])

def predict_model3(data):
    return model3.predict([data])
