"""Run all programs of this chapter in order, in one shared namespace (as in the book)."""
import os, runpy
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import matplotlib
matplotlib.use("Agg")
PROGRAMS = ['program_8_1.py', 'program_8_2.py', 'program_8_3.py', 'program_8_4.py', 'program_8_5.py', 'program_8_6.py', 'program_8_7.py', 'program_8_8.py']
ns = {}
for f in PROGRAMS:
    print(f"\n===== {f} =====")
    ns = runpy.run_path(f, init_globals=ns, run_name="__main__")
