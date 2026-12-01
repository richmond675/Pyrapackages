try:
    import pandas
    print("Pyra Code: pandas is ready!")
except ImportError:
    print("Pyra Code: pandas is NOT installed.")
    print("Install it with: pip install pandas")
    pandas = None
