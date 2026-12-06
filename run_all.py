import subprocess
import sys

STEPS = [
    "workflow/1_collect_data.ipynb",
    "workflow/2_assess_quality.ipynb",
    "workflow/3_join_datasets.ipynb",
    "workflow/4_clean_data.ipynb",
    "workflow/5_analysis.ipynb",
]

if "--skip-download" in sys.argv:
    STEPS = STEPS[1:]

for step in STEPS:
    print("Running", step)
    subprocess.run(
        [sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook",
         "--execute", "--inplace", step],
        check=True,
    )

print("Done. Results are in the results/ folder.")