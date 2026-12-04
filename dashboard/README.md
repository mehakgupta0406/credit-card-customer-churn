# Power BI customer churn dashboard

[Download the complete dashboard ZIP](Churn-Dashboard.zip?raw=true).

## Open the report

1. Download the ZIP, then use **Extract All**. Do not open the project from inside the ZIP.
2. Open **Churn.pbip** in Power BI Desktop on Windows, keeping the Report and SemanticModel folders beside it.
3. Use the page tabs, filters, and chart tooltips to explore the results.

This is an editable Power BI project, rather than a PBIX file. Use a recent Power BI Desktop version that supports PBIP, PBIR, and TMDL project files. If Desktop asks for the relevant preview features, enable them in its settings and restart. To share a PBIX, open this project and use **File > Save as**.

The ZIP includes the loaded model cache. When opening the source project from a Git clone, select **Refresh** to load the embedded snapshot. Local Desktop settings and caches are excluded from the Git source files.

## Report pages

| Page | Contents |
| --- | --- |
| Customer overview | Customer and churn KPIs, product relationships, inactivity groups, status donut, age groups, and segment filters |
| Model performance | Logistic Regression versus Random Forest, precision/recall/F1, prediction mistakes, and an outcomes donut |
| What the forest learned | Four importance summary cards, the top 10 features, top-five mix donut, and ranked detail table |
| Test customer explorer | Customer-level baseline test predictions, result and card filters, scores, and outcome summaries |
| Calibrated validation | Selected-threshold KPI cards, precision/recall chart, caught/missed/false-alarm count chart, calibration summary, and decision takeaway |

## Calibrated validation page

![Calibrated validation: two comparison charts, calibration summary, and decision takeaway](screenshots/calibrated-validation-hd.png)

The page compares **0.50** with the training-selected **0.11** threshold for the same sigmoid-calibrated Random Forest. KPI cards show the 0.11 policy; both charts compare the two policies. Hover over bars for details. The calibration table shows mean log loss and Brier score across five training folds for the four model candidates.

| Reused-test outcome | Threshold 0.50 | Threshold 0.11 |
| --- | ---: | ---: |
| Churn recall | 82.15% | 93.85% |
| Churn precision | 88.70% | 77.81% |
| Churners caught | 267 | 305 |
| Churners missed | 58 | 20 |
| False alarms | 34 | 87 |
| Customers flagged | 301 | 392 |
| Illustrative cost units | 324 | 187 |

The takeaway panel highlights **38 more churners caught**, **53 extra false alarms**, and **91 additional reviews**. Cost units use `5 × missed churners + false alarms`: the 42.3% reduction is an illustrative scenario, not measured savings. Model selection and threshold selection use training validation outcomes; the existing test set has already been examined. Actual costs, contact capacity, and fresh dated outcomes are needed before operational use.

## Data and interpretation

The report contains an embedded snapshot of the notebook exports, also included under **Source data**. Refresh reloads that snapshot; it does not retrain models or import later CSV edits. The original dataset is [Credit Card Customers by Sakshi Goyal](https://www.kaggle.com/datasets/sakshigoyal7/credit-card-customers).

- Full dataset: **10,127 customers**, including **1,627 churners**.
- Held-out test set: **2,026 customers**, including **325 churners**.
- Random Forest: **238 caught**, **87 missed**, **19 false alarms**, **1,682 correct stays**.

The inactivity line joins customer groups, not dates. This snapshot measures retrospective classification; it does not establish a future prediction window. The first four pages retain the original baseline model results. The fifth page uses Random Forest with sigmoid calibration from notebook 03. At 0.11 it caught 305 churners, missed 20, and raised 87 false alarms; at 0.50 it caught 267, missed 58, and raised 34 false alarms. The 0.11 threshold was selected on training out-of-fold scores using illustrative 5:1 missed-churn/false-alarm costs. The 2,026 test customers have already been examined: these are reused-test comparisons, not a new independent assessment. Calibration CV tables show training fold means, not final independent performance estimates. Model scores are not verified future churn probabilities. Feature importance describes use in this trained model and does not establish causes or effect direction. The top-five donut shows shares within those five features.
