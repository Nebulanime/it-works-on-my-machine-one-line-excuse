# It Works on My Machine: One Line Excuse
# Specific: exact versions (22.17.0 vs 18.12.1), hardware (M2 Mac vs AMD EPYC), location (us-east-1), time (3:45 AM), year (2023)
# Relatable: version mismatches between dev and production are extremely common
# Funny: the implication that production is stuck in 2023

import os

EXCUSE = "I tested with Node 22.17.0 on my M2 Mac at 3:45 AM, but the AMD EPYC production server in us-east-1 is still on Node 18.12.1 from 2023."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(EXCUSE)
