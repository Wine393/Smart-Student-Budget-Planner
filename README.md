# 💸 Smart Student Budget Planner

An interactive Jupyter dashboard that turns a university student's weekly spending into budget insights using linear algebra and statistics.

**Academic project** · Group 7 · Mathematics for Engineering 2 · Mae Fah Luang University

![Dashboard overview](images/overview.png)

## Problem

Many university students receive a fixed monthly allowance but struggle to manage it. Money goes to food, transportation and daily expenses, often without them noticing how quickly it disappears. This project helps students living in dormitories or off campus see where their money goes, without needing financial expertise.

## Features

- Expense tracking over 4 weeks in 3 categories (Food, Transportation, Social)
- Recommended budget using a 50:30:20 split, compared with actual spending
- Early warnings: **Safe** (under 80% of allowance), **Warning** (80% or more), **Danger** (over allowance)
- Unusual-week detection with an adjustable Z-score threshold
- Next-week spending forecast
- Four charts, automatic insights and a downloadable HTML report
- Input validation for empty, negative and non-numeric values

## Mathematics used

| Concept | Application | Formula |
|---|---|---|
| Matrix operations | Weekly and category totals from a 4×3 expense matrix `W` | `W · 1`, column sums |
| Cumulative series | Running spending compared with an even budget pace | `Cₖ = T₁ + … + Tₖ` |
| Linear equations | 50:30:20 allocation, adapted to Food, Transportation and Social | `x = A⁻¹B` |
| Descriptive statistics | Weekly variation | mean, variance, standard deviation |
| Z-score | Flags unusual weeks | `Z = (x − μ) / σ` |
| Least-squares regression | Week 5 forecast | `β = (XᵀX)⁻¹Xᵀy` |

The budget allocation solves this system, where F, T and S are the Food, Transportation and Social budgets:

```
F + T + S = Allowance
F − (5/3)T = 0
T − (3/2)S = 0
```

## Getting started

Requires Python 3.9 or later.

```bash
git clone https://github.com/<your-username>/smart-student-budget-planner.git
cd smart-student-budget-planner
pip install -r requirements.txt
jupyter notebook budget_planner.ipynb
```

Choose **Run All**, enter your allowance and weekly expenses, then click **Analyze Budget**. The dashboard is interactive, so it appears only when the notebook is running, not in GitHub's preview.

## Example

Allowance: **฿10,000**

| Week | Food | Transportation | Social | Total |
|---|---|---|---|---|
| 1 | 950 | 500 | 350 | 1,800 |
| 2 | 1,000 | 550 | 350 | 1,900 |
| 3 | 950 | 500 | 350 | 1,800 |
| 4 | 1,000 | 550 | 350 | 1,900 |

Result: ฿7,400 spent, ฿2,600 remaining (**Safe**), weekly mean ฿1,850, standard deviation ฿50, Week 5 forecast ฿1,900.

![Budget analysis charts](images/charts.png)

## Project structure

```
├── budget_planner.ipynb   # Dashboard and math engine
├── requirements.txt
├── docs/presentation.pdf  # Project slides
└── images/                # README screenshots
```

## Limitations

- Fixed at 4 weeks and 3 categories
- The forecast uses only 4 data points, so it shows a rough trend rather than an exact prediction
- With 4 weeks the largest possible |Z| is about 1.73, so only extreme weeks are flagged
- Assumes one fixed monthly allowance

## Team (Group 7)

- Wine Lin Kar
- Sai Phone Htet
- Hein Htet Zaw
- Eaint Thet Hmue
- Si Thu Phyo

---

*Developed for coursework and educational purposes. It is not financial advice.*
