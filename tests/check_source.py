"""Private smoke/diagnostic tests using recovered source definitions, not full model evaluation."""
import ast
import json
from pathlib import Path
import math
import tempfile
import os
import re
import numpy as np
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
NB = next(ROOT.glob("*.ipynb"))
CELLS = json.loads(NB.read_text())["cells"]
def original_cell(idx):
    return next("".join(c["source"]) for c in CELLS if c.get("metadata", {}).get("original_cell_index")==idx)
def load_functions(cell, names, namespace):
    """Only compile explicitly identified original definitions (no notebook top-level execution)."""
    tree = ast.parse(original_cell(cell))
    defs = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in names]
    assert {d.name for d in defs} == set(names)
    module = ast.Module(body=defs, type_ignores=[])
    exec(compile(ast.fix_missing_locations(module), str(NB), "exec"), namespace)
    return namespace

g={"pd":pd}
g["pops"]=pd.DataFrame([{**{"Country Name":"Example","Country Code":"EXT"},**{str(y):y for y in range(1990,2021)}}])
exec(compile(original_cell(70),str(NB),"exec"),g)
exec(compile(original_cell(69),str(NB),"exec"),g)
assert len(g["pop_years_T"])==31
assert int(g["pop_years_T"].iloc[0]["Population"])==1990
print("PASS: original population subset and transpose cells on one synthetic country; no energy source data or statistical conclusions.")
