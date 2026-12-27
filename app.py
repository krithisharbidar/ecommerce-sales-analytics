import subprocess
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
SRC_DIR = PROJECT_DIR / "data" / "src"

scripts = [
    "database.py",
    "analysis.py",
    "queries.py",
    "sales.py",
    "sales_analysis.py"
]

for script in scripts:
    script_path = SRC_DIR / script

    print(f"\nRunning {script}...")

    try:
        subprocess.run(
            [sys.executable, str(script_path)],
            check=True
        )
        print(f"{script} completed successfully!")

    except subprocess.CalledProcessError:
        print(f"Error while running {script}.")
        break

print("\nProject pipeline finished!")