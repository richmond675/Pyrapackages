try:
    import sklearn
    print("Pyra Sklearn is ready")
except ImportError:
    print("Sklearn not installed")

def train_model():
    return "Model training ready"
