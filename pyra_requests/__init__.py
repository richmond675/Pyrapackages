try:
    import requests
    print("Pyra Requests is ready")
except ImportError:
    print("Requests not installed")

def get_data(url):
    return f"Getting data from {url}"
