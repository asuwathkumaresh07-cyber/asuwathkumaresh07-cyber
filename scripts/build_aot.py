"""Rebuild the current cinematic AoT profile."""
from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).with_name('build_aot_v3.py')), run_name='__main__')
