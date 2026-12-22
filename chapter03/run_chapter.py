"""Run all programs of this chapter in order, in one shared namespace (as in the book)."""
import os, runpy
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import matplotlib
matplotlib.use("Agg")
PROGRAMS = ['program_3_1.py', 'program_3_2.py', 'program_3_3.py']
ns = {}
for f in PROGRAMS:
    print(f"\n===== {f} =====")
    ns = runpy.run_path(f, init_globals=ns, run_name="__main__")
