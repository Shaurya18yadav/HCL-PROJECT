"""
Execute Jupyter Notebook Script
Executes all cells in notebooks/IT_Help_Desk_Analysis.ipynb
and saves rendered outputs directly in the notebook file.
"""

import os
import nbformat
from nbclient import NotebookClient

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTEBOOK_PATH = os.path.join(BASE_DIR, "notebooks", "IT_Help_Desk_Analysis.ipynb")

print(f"[INFO] Reading notebook from: {NOTEBOOK_PATH}")
with open(NOTEBOOK_PATH, "r", encoding="utf-8") as f:
    nb = nbformat.read(f, as_version=4)

client = NotebookClient(nb, timeout=600, kernel_name="python3")
print("[INFO] Executing notebook cells...")
client.execute()

with open(NOTEBOOK_PATH, "w", encoding="utf-8") as f:
    nbformat.write(nb, f)

print(f"[SUCCESS] Notebook executed and outputs saved to: {NOTEBOOK_PATH}")
