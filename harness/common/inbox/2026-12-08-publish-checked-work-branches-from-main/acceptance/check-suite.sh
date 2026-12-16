#!/usr/bin/env bash
set -euo pipefail

uv venv --python "$(command -v python3)" .pilot-venv
uv pip install --python .pilot-venv/bin/python pytest==8.4.2 ruff==0.11.13 mypy==1.16.1
.pilot-venv/bin/ruff check acceptance/route_checks.py acceptance/test_checked_main_route.py
.pilot-venv/bin/mypy acceptance/route_checks.py acceptance/test_checked_main_route.py
.pilot-venv/bin/python -m pytest -q acceptance/test_checked_main_route.py
