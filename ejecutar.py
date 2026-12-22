
import argparse
from pathlib import Path
import nbformat
from IPython.core.interactiveshell import InteractiveShell
from IPython.utils.capture import capture_output

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('etapa', choices=('E2', 'E3'))
    etapa = parser.parse_args().etapa
    path = Path(__file__).parent / 'entregas' / etapa / 'src' / 'proyecto.ipynb'
    notebook = nbformat.read(path, as_version=4)
    shell = InteractiveShell.instance()
    for index, cell in enumerate((c for c in notebook.cells if c.cell_type == 'code'), 1):
        print(f'{etapa} · celda {index}', flush=True)
        with capture_output() as output:
            result = shell.run_cell(cell.source, store_history=True)
        result.raise_error()
        cell.execution_count = index
        cell.outputs = []
        for stream in ('stdout', 'stderr'):
            if value := getattr(output, stream):
                cell.outputs.append(nbformat.v4.new_output('stream', name=stream, text=value))
        for item in output.outputs:
            cell.outputs.append(nbformat.v4.new_output('display_data', data=item.data, metadata=item.metadata))
    nbformat.validate(notebook)
    nbformat.write(notebook, path)

if __name__ == '__main__':
    main()
