"""Run every lab notebook from top to bottom and fail if any cell raises an error."""
import pathlib, sys
import nbformat
from nbclient import NotebookClient

root = pathlib.Path(__file__).resolve().parents[1]
notebooks = sorted(root.glob("START-HERE.ipynb")) + sorted(root.glob("Chapter-*/*.ipynb"))
failed = []
for path in notebooks:
    nb = nbformat.read(path, as_version=4)
    try:
        NotebookClient(nb, timeout=900, kernel_name="python3", resources={"metadata": {"path": str(path.parent)}}).execute()
        print("PASS", path.relative_to(root))
    except Exception as error:  # report every failing notebook, not just the first
        print("FAIL", path.relative_to(root), "-", type(error).__name__, str(error)[:500])
        failed.append(path)
sys.exit(1 if failed else 0)
