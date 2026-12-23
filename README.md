# US Births and Demographic Analytics — Power BI

**Bernardo Murillo · Mesa Community College · coursework recovered from Fall 2025 archives**

Combine disjoint reported demographic groups by year, using reported birth counts as weights for group average birth weight and maternal age. Original report includes six pages. Coverage and rounding of source aggregates limit interpretation; do not infer individual-level relationships.

## Recomputed findings

The source has 5,496 grouped records across 51 state-level areas and six years (2016–2021). Reported births decrease from 3,945,853 in 2016 to 3,664,277 in 2021; count-weighted group mean maternal age rises from 28.71 to 29.41. Unknown education categories are retained.

## Evidence

- [Recomputed summary](evidence/summary.json)

![Recomputed aggregate visualization](evidence/analysis.png)

- [Original workbook/report inventory](evidence/workbook-inventory.json)

The original source artifacts stay in the private semester backup. This repository contains an independently recomputed aggregate analysis, not a replacement Tableau/Power BI file. Desktop rendering, interactions, refresh and original calculations have not been retested. Review dataset and course permissions before making derived results public.

## Reproduce locally

Python 3.11+; run from this directory in PowerShell:

```powershell
python -m pip install -r requirements.txt
python scripts/prepare_data.py "C:\path\to\Fall Semester 2025.zip"
python scripts/analyze.py
python scripts/verify.py
```

The preparation script extracts only named original artifacts from your private archive into ignored directories. Open recovered original workbook/report files in private/ using the appropriate Desktop application; repoint the data source to the recovered files if necessary. Do not commit packaged files without inspecting embedded data.

## Verification and provenance

The original academic work was Bernardo Murillo's. ChatGPT prepared a new independent Python analysis, aggregate figure, documentation and reproducibility check. Original notebooks and their outputs are excluded when they contain raw records or local paths. The checks compare the rerun with captured aggregate results; they do not prove that the original visuals or measures were correct. No code license selected.

The Python analysis and aggregate comparison were rerun successfully during packaging (Python 3.11+, pandas 2.2.3, Matplotlib 3.10.8).
