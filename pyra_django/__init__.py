try:
    import django
    print("Pyra Django is ready")
except ImportError:
    print("Django not installed")

def create_project():
    return "Django project ready"
