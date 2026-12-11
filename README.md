# Week 1 Assessment: HR Analysis

## Setup
```bash
python -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt jupyter
```
Create a `.env` file containing `API_KEY=your_key`.

## Run
```bash
python src/task1.py
python src/task2.py
```
Open `notebooks/analysis.ipynb` and click Run All.

## Decisions
- Secrets are kept in `.env`, which Git ignores.
- Missing salaries are filled with the median, which extreme values affect less.
- Charts use the original data, not the test data with missing values.

## Findings
1. Finance has the highest average salary (90,000), with only 1 employee.
2. IT is the largest department (3 employees), averaging about 67,667.
3. Sales has the lowest average salary (41,000).
4. Chennai has 4 of the 8 employees.
5. Marketing has a budget but no employees.
