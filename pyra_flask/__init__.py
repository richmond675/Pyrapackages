try:
    import flask
    print("Pyra Flask is ready")
except ImportError:
    print("Flask not installed")

def create_app():
    return "Flask app ready"
