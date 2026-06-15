import importlib
import sys

req = {
    "numpy": "nmerical computation ready",
    "pandas": "Data manipulation ready",
    "matplotlib": "Visualization ready",
}


def check_dependencies() -> bool:
    print("Checking dependencies:")
    a = True
    for p, m in req.items():
        try:
            module = importlib.import_module(p)
            version = getattr(module, "__version__", "unknown")
            print(f"[ok] {p} ({version}) - {m}")
        except ImportError:
            print(f"[MISSING] {m} - install it first")
            a = False
    if not a:
        print("\nInstall with pip")
        print("pip install -r reqirements.txt")
        print("\nor with poetry")
        print("poetry install")
        print("poetry run python3 loading.py")
    return a


def analyze() -> None:
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    print("\nAnalyzing Matrix data...")
    data = np.random.normal(50, 15, 1000)
    df = pd.DataFrame({"signal": data})
    print(f"Processing {len(df)} data points...")
    print("Generating visualization...")
    plt.figure()
    plt.hist(df["signal"], bins=30)
    plt.title("matrix signal dist")
    plt.xlabel("signal")
    plt.ylabel("freq")
    plt.savefig("matrix_analysis.png")
    print("\nAnalysis complete!")
    print("Results saved to: matrix_analysis.png")


if __name__ == "__main__":
    print("LOADING STATUS: Loading programs...")
    print()
    if not check_dependencies():
        sys.exit(1)
    analyze()
