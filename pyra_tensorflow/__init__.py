try:
    import tensorflow as tf
    print("Pyra TensorFlow is ready")
except ImportError:
    print("TensorFlow not installed")

def build_model():
    return "Model ready"
