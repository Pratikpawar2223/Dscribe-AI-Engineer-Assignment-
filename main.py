import json
from pathlib import Path
from src.agent import run_agent

pdf_path = 'data/patient 2 (1)(1).pdf'

summary, trace = run_agent(pdf_path)

Path('outputs').mkdir(exist_ok=True)

with open('outputs/discharge_summary.json', 'w') as f:
    f.write(summary.model_dump_json(indent=4))

with open('outputs/trace.txt', 'w') as f:
    f.write('\n'.join(trace))

print('Done')
