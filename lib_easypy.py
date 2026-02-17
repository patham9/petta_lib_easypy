import ast
from pathlib import Path
import os
import sys
sys.path.insert(0, os.getcwd())

def emit(func, module):
    name = func.name
    args = [a.arg for a in func.args.args]
    metta_args = " ".join(f"${a}" for a in args)
    py_args    = " ".join(f"${a}" for a in args)
    return f"(= ({name} {metta_args}) (py-call ({module}.{name} {py_args})))"

def pyimport(pyfile):
    module = Path(pyfile).stem
    tree = ast.parse(Path(pyfile).read_text())
    code = ""
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            code += emit(node, module) + "\n"
    return code
