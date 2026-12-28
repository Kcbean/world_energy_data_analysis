# Running the code

Create a virtual environment, install packages inferred from the recorded imports, and start JupyterLab from this repository directory.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.in jupyterlab
jupyter lab
```

Exact historical package versions were not recorded. A full run has not been reproduced; only the synthetic check below has been executed in the audit environment. Authorised dataset access and compatible dependencies are prerequisites. Run the notebook step by step; do not commit generated output or raw data.

```sh
python tests/check_source.py
```
