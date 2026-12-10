# PROG8431 – Group Presentation 2: Classification (Logistic Regression and Naïve Bayes) · Group 5

| Team member | Student ID |
|:--|--:|
| Juan Antonio Sainz Galvez | 9072844 |
| Ved Vishal Patel | 9111628 |

## Goal
Using the Ontario property dataset from Workshop C, predict whether a listing is **high-priced** (above the median price)
from its location and community characteristics, with the two classifiers demonstrated in class (Logistic Regression
and Naïve Bayes), and compare them on the train and test confusion matrices.

## Project structure
```
GroupPresentation2/
├── GroupPresentation2_Classification.ipynb   # main notebook (also used for the 7-minute presentation)
├── src/data_preparation.py                   # Section C: loading, cleaning and integration of the data
├── src/model_evaluation.py                   # shared helper: confusion matrix + metrics for both models
├── data/                                     # three source files (same as Workshop C)
├── requirements.txt
├── GroupPresentation2_Classification.md      # seven-minute run sheet (speaker notes)
└── setup_env.bat                             # creates .venv in this folder and installs requirements.txt
```

## How to run (Windows, VS Code)
1. Double-click `setup_env.bat` once (creates `.venv` here and registers the kernel).
2. Open `GroupPresentation2_Classification.ipynb` in VS Code, select **Python (PROG8431 Group Presentation 2)**.
3. **Restart → Run All.** The last cell of Section C prints `model_df ready`.

## Data
| Source | File |
|:--|:--|
| Ontario Residential Property Data – Kaggle (mnabaee/ontarioproperties) | `data/properties.csv` |
| Statistics Canada – Census Profile 2021, census subdivisions | `data/census_2021_csd_ontario.csv` |
| Wikidata – inception date (P571) of each municipality | `data/municipality_inception_dates.csv` |

## Work split
| Order | Member | Sections |
|:-:|:--|:--|
| 1 | Antonio | A–F: title, setup, data cleaning, shared evaluation helper, binary target, train/test split, Logistic Regression |
| 2 | Ved | G–H: Naïve Bayes, comparison table, seven-minute run sheet |
| 3 | Antonio | I–J: best classifier, conclusions; final run and D2L submission |
