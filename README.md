# Credit Card Customer Churn Analysis & Prediction

**Python · SQL · Machine Learning · Power BI**

An end-to-end project that explores credit card customer churn, compares Logistic Regression and Random Forest, and presents the findings in a five-page interactive Power BI dashboard.

**Status:** Exploratory analysis, SQL segmentation, Logistic Regression and Random Forest evaluation, prediction exports, extended validation (cross-validation, sigmoid calibration, and training-only threshold selection), and the five-page Power BI dashboard are complete.

**[Download the Power BI dashboard](dashboard/Churn-Dashboard.zip?raw=true)** · [Dashboard files and opening instructions](dashboard/README.md)

[![Customer overview dashboard preview](dashboard/screenshots/customer-overview.png)](#power-bi-dashboard)

**Preview all five pages:** [Customer overview](dashboard/screenshots/customer-overview.png) · [Model performance](dashboard/screenshots/model-performance.png) · [Feature importance](dashboard/screenshots/feature-importance.png) · [Test customer explorer](dashboard/screenshots/test-customer-explorer.png) · [Calibrated validation](dashboard/screenshots/calibrated-validation-hd.png)

**Calibrated validation dashboard**

[![Calibrated validation dashboard: selected-threshold KPIs, outcome comparison charts, calibration metrics, and decision takeaway](dashboard/screenshots/calibrated-validation-hd.png)](dashboard/screenshots/calibrated-validation-hd.png)

| Notebook | Contents | Open |
| --- | --- | --- |
| [01_data_analysis.ipynb](01_data_analysis.ipynb) | Data checks, preparation, charts, and SQL segmentation | [Google Colab](https://colab.research.google.com/github/mehakgupta0406/credit-card-customer-churn/blob/main/01_data_analysis.ipynb) |
| [02_model_training.ipynb](02_model_training.ipynb) | Train/test split, encoding, Logistic Regression, Random Forest, evaluation, and exports | [Google Colab](https://colab.research.google.com/github/mehakgupta0406/credit-card-customer-churn/blob/main/02_model_training.ipynb) |
| [03_model_validation.ipynb](03_model_validation.ipynb) | Training-only cross-validation, sigmoid calibration, threshold selection, and reused-test evaluation | [Google Colab](https://colab.research.google.com/github/mehakgupta0406/credit-card-customer-churn/blob/main/03_model_validation.ipynb) |

## Business objective

Customer churn means a customer stops using a company's services. This project examines account activity and customer characteristics associated with leaving, and compares models that could help a retention team prioritize customers for investigation.

The dataset already records who stayed and who left. The models learn from a training group, then predict outcomes for a separate test group. Comparing these predictions with the known outcomes shows how well each model performs on unseen customers from this dataset.

The analysis addresses:

- How common is churn?
- How do transaction activity and inactivity differ between existing and attrited customers?
- How does churn vary by card category, product count, contact frequency, credit utilization, and account tenure?
- How effectively can a model identify churned customers while limiting false alarms?

## Dataset

Source: [Credit Card Customers by Sakshi Goyal on Kaggle](https://www.kaggle.com/datasets/sakshigoyal7/credit-card-customers), provided as `BankChurners.csv`.

The source file contains **10,127 customers and 23 columns**, covering demographics, account tenure, product relationships, transaction activity, credit limits, and utilization.

| Customer status | Customers | Share |
| --- | ---: | ---: |
| Existing Customer | 8,500 | 83.93% |
| Attrited Customer | 1,627 | 16.07% |

The derived target, `Churn`, is **1 for attrited customers** and **0 for existing customers**.

## Tools

| Tool | Role |
| --- | --- |
| Python and pandas | Data inspection, preparation, and analysis |
| Matplotlib | Comparison charts and confusion matrix |
| SQLite and SQL | Customer segmentation and churn-rate calculations |
| scikit-learn | Train/test splitting, encoding, scaling, classification, and evaluation |
| Power BI | Four-page interactive customer churn dashboard |

## Analysis completed

- Checked dataset dimensions, column types, blank values, and duplicate customer IDs.
- Found no blank values or duplicate customer IDs. Retained explicit `Unknown` categories in education, marital status, and income.
- Removed the two supplied `Naive_Bayes_Classifier...` columns to avoid target leakage in later modeling.
- Created the binary churn target.
- Plotted average transaction count, transaction amount, and inactive months by customer status.
- Loaded the prepared data into a SQLite `customers` table.
- Used SQL to calculate customer counts, churn counts, and churn rates across six segmentation dimensions, including account tenure.

## Key analysis findings

| Area | Observed result | Interpretation |
| --- | --- | --- |
| Product relationships | Churn is 27.84% for customers with two products versus 10.50% for those with six. | Fewer product relationships are generally associated with higher churn. |
| Contact frequency | Churn rises from 1.75% at zero contacts to 33.52% at five contacts. All 54 customers with six contacts churned. | The six-contact pattern needs investigation; contact reasons and timing are unavailable. |
| Credit utilization | Churn is 21.16% below 25% utilization, 6.11% at 50% to below 75%, and 15.69% at 75% and above. | The relationship is not consistently increasing or decreasing. |
| Card category | Platinum has 25% churn among only 20 customers. Blue accounts for 1,519 churned customers. | Compare group size and churn volume alongside rates. |
| Inactivity | Churn increases from 4.48% at one inactive month to 29.89% at four, then declines. | Inactivity alone does not explain churn. The zero-month group has only 29 customers. |

These findings describe associations. They do not establish the causes of churn or prove that a retention action will work.

## Business recommendations

These are proposed actions to test, based on observed associations rather than established causes.

- **Prioritize engagement reviews:** review low transaction activity and few product relationships alongside other signals. Test relevant service support or engagement outreach rather than assuming that selling another product prevents churn.
- **Investigate repeated contacts:** examine contact reasons, resolution quality, and timing for frequently contacting customers. The six-contact group contains only 54 customers, so validate the pattern before using it as a rule.
- **Compare segment size with churn volume:** prioritize investigation by both churn rate and affected customers. Blue cards account for 1,519 churners; the 25% Platinum rate is based on just 20 customers.
- **Match alerts to capacity:** the calibrated model at 0.11 flags 392 reused-test customers (305 caught, 87 false alarms), compared with 301 at 0.50 (267 caught, 34 false alarms). Choose an operating policy only after obtaining actual costs and contact capacity; the 5:1 weights are illustrative.
- **Measure retention impact:** evaluate on new dated outcomes, then run a controlled outreach pilot measuring incremental retention and net benefit before scaling.

## Modeling workflow

The modeling notebook loads `bank_churn_prepared.csv`, containing 10,127 rows and 22 columns after removing the two supplied classifier outputs and adding `Churn`.

1. Separated **19 input features** from the target. Excluded `CLIENTNUM`, `Attrition_Flag`, and `Churn` from model inputs.
2. Created a stratified **80/20 split** with `random_state=42`: **8,101 training customers** and **2,026 test customers**.
3. Identified **14 numerical** and **5 categorical** columns.
4. Applied `OneHotEncoder(handle_unknown="ignore")` to categorical columns and passed numerical columns through unchanged, producing **37 encoded features**.
5. Fitted the encoder on training data only and reused it for the test set.
6. Trained a pipeline with `StandardScaler(with_mean=False)` and `LogisticRegression(class_weight="balanced", max_iter=2000, random_state=42)`.
7. Learned scaling from training data only, then evaluated predictions and ranking scores on the held-out test set.
8. Trained `RandomForestClassifier(n_estimators=200, class_weight="balanced", random_state=42, n_jobs=-1)` on the encoded inputs.
9. Compared both models on the same test customers and exported predictions, model metrics, and feature importance for Power BI.

Class weighting gives more weight to the smaller churned group. It does not guarantee higher precision or calibrated probabilities.

## Logistic Regression results

Results below are from the saved modeling notebook outputs on **2,026 held-out customers**, including **325 churners**. Label-based metrics use the default **0.50 threshold**.

| Metric | Result |
| --- | ---: |
| Accuracy | 85.54% |
| Churn precision | 53.20% |
| Churn recall | 81.85% |
| Churn F1 score | 0.645 |
| Average precision | 0.731 |
| ROC-AUC | 0.921 |

Accuracy, precision, recall, and F1 above are calculated from the confusion-matrix counts; average precision and ROC-AUC are reported to three decimals in the notebook.

### Confusion matrix

| Actual outcome | Predicted stayed | Predicted churned |
| --- | ---: | ---: |
| Stayed | 1,467 | 234 |
| Churned | 59 | 266 |

The model identified **266 of 325 churners** and missed **59**. Of the **500 customers flagged**, **234 actually stayed**. This creates a practical tradeoff between finding potential churners and using retention-team capacity on false alarms.

Predicting that every test customer stayed would achieve **83.96% accuracy** but **zero churn recall**. The test-set average-precision baseline is approximately **0.160**, reflecting its churn proportion. ROC-AUC measures ranking rather than accuracy, and average precision is distinct from trapezoidal PR-AUC.

These results support model comparison; they do not establish a finalized operational model. Any threshold tuning or model selection should use training-set validation or cross-validation, preserving an untouched holdout for final assessment.

## Model comparison

Both models were evaluated on the same 2,026 held-out test customers at their default decision settings.

| Model | Accuracy | Churn precision | Churn recall | Churn F1 |
| --- | ---: | ---: | ---: | ---: |
| Logistic Regression | 85.5% | 53.2% | 81.8% | 0.645 |
| Random Forest | 94.8% | 92.6% | 73.2% | 0.818 |

Random Forest caught **238 of 325 churners**, missed **87**, and produced **19 false alarms**. Logistic Regression caught more churners, while Random Forest produced more reliable alerts. The preferred approach depends on the cost of missed churn and the team's contact capacity.

| Prediction outcome | Logistic Regression | Random Forest |
| --- | ---: | ---: |
| Correctly identified customers who left | 266 | 238 |
| Missed customers who left | 59 | 87 |
| False alarms: stayed but predicted to leave | 234 | 19 |
| Correctly identified customers who stayed | 1,467 | 1,682 |

**Precision** asks: of the customers flagged, how many actually left? **Recall** asks: of the customers who left, how many did we catch? **F1** combines precision and recall into one score.

Transaction amount and transaction count had the largest Random Forest importance scores, together accounting for approximately **39.1% of total feature importance**. These scores describe the trained model; they do not establish causes or show whether higher feature values increase churn.

## Extended model validation

[Notebook 03](03_model_validation.ipynb) adds three improvements to the original comparison:

- **Cross-validation:** five stratified outer folds compare both models. Preprocessing is fitted inside each fold, and the report shows fold means and standard deviations.
- **Probability calibration:** compares the original pipelines with sigmoid calibration fitted through three inner folds. Reliability curves, Brier score, and log loss assess probability quality. Calibration is tested rather than assumed to improve the model.
- **Threshold selection:** chooses a cutoff using training out-of-fold scores and an editable, illustrative cost assumption: a missed churner costs five units and a false alarm costs one. These are relative scenario weights, not measured financial costs.

The candidate is selected by lowest mean outer-fold log loss, with average precision as a tie-breaker. Its threshold is frozen before evaluating on the existing test set. **That test set has already been examined**, so new results are described as reused-test comparisons, not a fresh untouched final assessment. A new external dataset is needed for stronger independent validation.

Run notebook 03 independently with `bank_churn_prepared.csv`; from a Git clone it also finds the supplied snapshot. It writes separate metrics, predictions, calibration and threshold plots, and a versioned run summary to `validation_results/`. These exports also supply the separate Calibrated validation page in Power BI; the original pages retain their baseline results.

The [Model validation workflow](https://github.com/mehakgupta0406/credit-card-customer-churn/actions/workflows/model-validation.yml) runs it in a fresh Linux environment. A successful run provides the executed notebook and generated files under the **model-validation-results** artifact (retained for 30 days). The reference dependencies are in [requirements-validation.txt](requirements-validation.txt).

### Verified extended results

The [successful validation run](https://github.com/mehakgupta0406/credit-card-customer-churn/actions/runs/47101733108) selected **Random Forest with sigmoid calibration**. Its mean five-fold validation log loss decreased from **0.1358 to 0.1112**, and mean Brier score decreased from **0.03781 to 0.03095**, compared with the uncalibrated forest.

Using the illustrative 5:1 missed-churn versus false-alarm costs selected a **0.11 threshold from training scores**. For the same calibrated model on the reused test set:

| Policy | Churn recall | Churn precision | Caught | Missed | False alarms |
| --- | ---: | ---: | ---: | ---: | ---: |
| Default threshold 0.50 | 82.15% | 88.70% | 267 | 58 | 34 |
| Training-selected threshold 0.11 | 93.85% | 77.81% | 305 | 20 | 87 |

The selected threshold catches more churners while producing more false alarms. These are scenario-dependent reused-test results, not a guarantee of future performance. See the permanent [validation report, plots, and executed notebook](validation/README.md), or [download all validation results](validation/model-validation-results.zip?raw=true). The Power BI dashboard includes a separate Calibrated validation page; its original four pages retain their baseline results.

## Power BI dashboard

The dashboard uses a sage, white, blue, and teal palette, with KPI cards, bar charts, a line chart, donut charts, filters, and hover tooltips.

| Page | What you can explore |
| --- | --- |
| **Customer overview** | Customer totals, churn rate, product relationships, inactivity groups, age groups, and segment filters |
| **Model performance** | Model metrics, customers caught and missed, false alarms, and prediction outcomes |
| **What the forest learned** | Four importance summary cards, the top 10 features, a top-five mix donut, and a ranked table |
| **Test customer explorer** | Individual test predictions, actual outcomes, model scores, and result and card filters |
| **Calibrated validation** | Precision/recall and outcome comparison charts, selected-threshold KPIs, training CV calibration summary, and a decision takeaway panel |

### Dashboard screenshots

The customer overview preview appears at the top of this README. The remaining pages are shown below, including the separate calibrated validation comparison. Download the project to use the filters and tooltips.

#### Model performance

Compare both classifiers and inspect Random Forest's prediction outcomes.

![Model performance: Logistic Regression and Random Forest metrics, outcome donut, and prediction counts](dashboard/screenshots/model-performance.png)

#### What the forest learned

Explore the top features used by Random Forest, their combined importance, and ranked detail.

![Random Forest feature importance: summary cards, top 10 bar chart, top-five donut, and ranked table](dashboard/screenshots/feature-importance.png)

#### Test customer explorer

Inspect individual test predictions alongside actual outcomes and customer activity.

![Test customer explorer: customer predictions table, filters, prediction outcomes, recall, and false alarms](dashboard/screenshots/test-customer-explorer.png)

#### Calibrated validation

The fifth page compares thresholds **0.50** and **0.11** for the same sigmoid-calibrated Random Forest:

- **Four KPI cards:** selected-threshold recall (93.85%), precision (77.81%), customers flagged (392), and illustrative cost (187 units).
- **Two comparison charts:** precision and recall, plus counts of churners caught, missed churners, and false alarms under each threshold.
- **Calibration summary:** mean log loss and Brier score for four candidates across five training cross-validation folds. Lower scores are better.
- **Decision takeaway:** threshold 0.11 catches **38 additional churners**, produces **53 additional false alarms**, and requires **91 additional customer reviews**. Illustrative cost decreases from 324 to 187 units (42.3%).

The 0.11 threshold was chosen using training out-of-fold scores with illustrative 5:1 missed-churn/false-alarm costs. These are **reused-test comparisons**, not a fresh independent assessment or measured savings. Choose an operating policy using actual costs and contact capacity.

![Calibrated validation: KPI cards, precision/recall chart, outcome count chart, calibration summary, and decision takeaway](dashboard/screenshots/calibrated-validation-hd.png)

### Open the dashboard

1. **[Download the complete dashboard ZIP](dashboard/Churn-Dashboard.zip?raw=true)**.
2. Right-click the downloaded ZIP and select **Extract All**.
3. Open **Churn.pbip** from the extracted folder in Power BI Desktop on Windows.
4. Keep the accompanying **Churn.Report** and **Churn.SemanticModel** folders beside the project file.

This is an editable **Power BI project (.pbip)**. GitHub stores the files; open the project in Power BI Desktop to use the interactive visuals. The ZIP includes the loaded model cache. If opening the source project from a Git clone, select **Refresh** to load the embedded snapshot. See the [dashboard guide](dashboard/README.md) for compatibility and data notes.

The report embeds a snapshot of the supplied notebook exports. Refresh reloads that snapshot; it does not retrain the models or automatically import later CSV edits. The inactivity line connects customer groups, not dates.

## Repository contents

| File or folder | Purpose |
| --- | --- |
| [01_data_analysis.ipynb](01_data_analysis.ipynb) | Data preparation, visual exploration, and SQL segmentation |
| [02_model_training.ipynb](02_model_training.ipynb) | Logistic Regression, Random Forest, evaluation, feature importance, and exports |
| [03_model_validation.ipynb](03_model_validation.ipynb) | Cross-validation, probability calibration, and threshold selection |
| [requirements.txt](requirements.txt) | Python library requirements for running the notebooks locally |
| [requirements-validation.txt](requirements-validation.txt) | Reference dependencies used by the validation workflow |
| [validation/](validation/) | Verified validation results, calibration and threshold plots, and an executed notebook |
| [dashboard/](dashboard/) | Editable Power BI project, report definition, semantic model, and opening guide |
| [dashboard/Churn-Dashboard.zip](dashboard/Churn-Dashboard.zip?raw=true) | Complete downloadable dashboard package |
| [dashboard/screenshots/](dashboard/screenshots/) | Screenshots of all five dashboard pages |
| [dashboard/Source data/](dashboard/Source%20data/) | Prepared customers, test predictions, model comparison, and feature importance CSVs |

## Run the notebooks

1. Download and unzip `BankChurners.csv` from the dataset source.
2. Open `01_data_analysis.ipynb` in Jupyter or Google Colab.
3. Place the CSV in the notebook's working directory. In Colab, upload it to the session's Files panel.
4. Run the analysis cells from top to bottom. The final cell saves `bank_churn_prepared.csv` and downloads it automatically in Colab.
5. Open `02_model_training.ipynb` and place the exported CSV in its working directory. For separate Colab sessions, upload the prepared CSV from the analysis session to the modeling session.
6. Run the modeling cells from top to bottom. The notebook saves `churn_test_results.csv`, `model_comparison.csv`, and `feature_importance.csv`.

For a local environment:

```bash
python -m pip install -r requirements.txt
jupyter notebook
```

SQLite support is included with Python. The analysis notebook creates `customer_churn.db`; rerunning the table-loading cell replaces the `customers` table. The CSV must be downloaded separately.

Download cells detect whether Colab is available. In Colab they download the exports; locally they display the saved filenames and continue without requiring `google.colab`. Both notebooks must be run in order from a fresh session. The requirement ranges are not a version lock, so exact model scores can vary across library versions.

## Remaining improvements

- Replace illustrative threshold costs with bank-provided costs or contact capacity.
- Assess calibration and performance on a new independent, dated customer dataset.
- Validate future churn performance with dated customer outcomes and measure retention impact.

## Limitations

The dataset is a customer snapshot without a dated sequence of outcomes. It supports retrospective churn classification, but cannot verify whether currently existing customers later leave or establish a specific future prediction window.

The classes are imbalanced, so accuracy alone is insufficient. Notebook 03 evaluates calibration on this snapshot; it does not establish calibrated probabilities of future churn. Candidate and threshold selection use training validation outcomes, so those selection scores are not independent final estimates. Retention impact would require a separate experiment.
