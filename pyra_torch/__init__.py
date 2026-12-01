try:
    import torch
    print("Pyra Code: torch is ready!")
except ImportError:
    print("Pyra Code: torch is NOT installed.")
    print("Install it with: pip install torch")
    torch = None
