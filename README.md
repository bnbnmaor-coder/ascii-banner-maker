# ASCII Banner Maker:
A small command-line tool that turns text into big ASCII art, using the `pyfiglet` package.

## Install:
pip install -r requirements.txt


## Run:
python app.py Hello


## Test:
pip install -r requirements-dev.txt
pytest


## CI:
On every push to `main`, GitHub Actions installs the dependencies, runs flake8 (lint), pytest (unit tests) and bandit (security scan).