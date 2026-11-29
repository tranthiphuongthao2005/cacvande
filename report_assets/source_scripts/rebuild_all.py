"""Rebuild report_assets only from local saved evidence. No application execution."""
import os, subprocess,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent.parent
if __name__=='__main__':
    for name in ['audit_workspace.py','analyze_evidence.py','build_diagrams.py','build_charts.py','build_tables.py','build_algorithms.py','build_report.py','finalize_assets.py','verify_assets.py']:
        subprocess.run([sys.executable,'-B',str(HERE/name)],cwd=ROOT,check=True)
