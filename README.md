# BMX Club Points Calculator

L2 Computing Assessment — Elvis Xu, 2026

A Python program that calculates BMX racing points for a team, with screen output, PANDA tables, and file export.

## Running

```bash
cd versions
python v3_refined.py
```

## Requirements

- Python 3.8+
- pandas

Install pandas: `pip install pandas`

## Features

- Rider placement input (1–50, 0=DNQ)
- Points: 1st=5pts, 2nd=3pts, 3rd=1pt, other=0pt
- PANDA DataFrame screen display
- Export to .txt, .csv, and .html (PANDA table)
- Input validation: blank, non-integer, out-of-range
- Restart loop (process multiple teams)

## Files

- `v3_refined.py` — Final submission code
- `v1_basic.py` — Basic version (1 team, 2 riders, 2 races)
- `v2_flexible.py` — Flexible version (variable riders/races)
- `docs/` — Testing Plan, Testing Log, Algorithm Template, PPT Documentation
