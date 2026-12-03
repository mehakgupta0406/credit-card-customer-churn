"""Execute the validation notebook with a fresh kernel and retain its outputs."""
from pathlib import Path
import nbformat
from nbclient import NotebookClient

root = Path(__file__).resolve().parents[1]
notebook = nbformat.read(root / '03_model_validation.ipynb', as_version=4)
for cell in notebook.cells:
    if cell.cell_type == 'code':
        cell.outputs = []
        cell.execution_count = None
try:
    NotebookClient(
        notebook, timeout=1200, kernel_name='python3',
        resources={'metadata': {'path': str(root)}}
    ).execute()
finally:
    output = root / 'validation_results'
    output.mkdir(exist_ok=True)
    nbformat.write(notebook, output / '03_model_validation.executed.ipynb')
print((output / 'validation_summary.json').read_text(encoding='utf-8'))
