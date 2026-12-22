"""Run all programs of this chapter in order, in one shared namespace (as in the book)."""
import os, runpy
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import matplotlib
matplotlib.use("Agg")
PROGRAMS = ['program_6_1.py', 'program_6_2.py', 'program_6_3.py', 'program_6_4.py', 'program_6_5.py', 'program_6_6.py', 'program_6_7.py', 'program_6_8.py']
ns = {}
for f in PROGRAMS:
    print(f"\n===== {f} =====")
    ns = runpy.run_path(f, init_globals=ns, run_name="__main__")
