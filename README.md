# Credit Card Customer Churn Analysis and Prediction

Analyze credit card customer attrition with Python and SQL, compare churn classifiers, and explore the results in an interactive Power BI dashboard.

**Status:** Exploratory analysis, SQL segmentation, Logistic Regression and Random Forest evaluation, prediction exports, and the four-page Power BI dashboard are complete.

**[Download the Power BI dashboard](dashboard/Churn-Dashboard.zip?raw=true)** · [Dashboard files and opening instructions](dashboard/README.md)

| Notebook | Contents | Open |
| --- | --- | --- |
| [01_data_analysis.ipynb](01_data_analysis.ipynb) | Data checks, preparation, charts, and SQL segmentation | [Google Colab](https://colab.research.google.com/github/mehakgupta0406/credit-card-customer-churn/blob/main/01_data_analysis.ipynb) |
| [02_model_training.ipynb](02_model_training.ipynb) | Train/test split, encoding, Logistic Regression, Random Forest, evaluation, and exports | [Google Colab](https://colab.research.google.com/github/mehakgupta0406/credit-card-customer-churn/blob/main/02_model_training.ipynb) |

## Business objective

Identify customer characteristics and account activity patterns associated with churn. Estimate churn risk to help a retention team prioritize customers for investigation and outreach.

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

## Modeling workflow

The modeling notebook loads `bank_churn_prepared.csv`, containing 10,127 rows and 22 columns after removing the two supplied classifier outputs and adding `Churn`.

1. Separated **19 input features** from the target. Excluded `CLIENTNUM`, `Attrition_Flag`, and `Churn` from model inputs.
2. Created a stratified **80/20 split** with `random_state=42`: **8,101 training customers** and **2,026 test customers**.
3. Identified **14 numerical** and **5 categorical** columns.
4. Applied `OneHotEncoder(handle_unknown="ignore")` to categorical columns and passed numerical columns through unchanged, producing **37 encoded features**.
5. Fitted the encoder on training data only and reused it for the test set.
6. Trained a pipeline with `StandardScaler(with_mean=False)` and `LogisticRegression(class_weight="balanced", max_iter=2000, random_state=42)`.
7. Learned scaling from training data only, then evaluated predictions and ranking scores on the held-out test set.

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

## Random Forest and Power BI results

Both models were evaluated on the same 2,026 held-out test customers at their default decision settings.

| Model | Accuracy | Churn precision | Churn recall | Churn F1 |
| --- | ---: | ---: | ---: | ---: |
| Logistic Regression | 85.5% | 53.2% | 81.8% | 0.645 |
| Random Forest | 94.8% | 92.6% | 73.2% | 0.818 |

Random Forest caught **238 of 325 churners**, missed **87**, and produced **19 false alarms**. Logistic Regression caught more churners, while Random Forest produced more reliable alerts. The preferred approach depends on the cost of missed churn and the team's contact capacity.

The [Power BI dashboard](dashboard/README.md) includes **Customer overview**, **Model performance**, **What the forest learned**, and **Test customer explorer** pages. It uses a sage, white, blue, and teal palette, with KPI cards, bar and line charts, donuts, filters, and tooltips.

To open it, **[download the ZIP](dashboard/Churn-Dashboard.zip?raw=true)**, extract it completely, and open **Churn.pbip** in Power BI Desktop. Keep the accompanying report and model folders together. The package includes the exported data snapshot; see the [opening instructions and data notes](dashboard/README.md).

## Run the notebooks

1. Download and unzip `BankChurners.csv` from the dataset source.
2. Open `01_data_analysis.ipynb` in Jupyter or Google Colab.
3. Place the CSV in the notebook's working directory. In Colab, upload it to the session's Files panel.
4. Run the analysis cells from top to bottom.
5. At the end of the analysis notebook, export the prepared data:

```python
df.to_csv("bank_churn_prepared.csv", index=False)
```

6. Open `02_model_training.ipynb` and place the exported CSV in its working directory. For separate Colab sessions, download the prepared CSV from the analysis session and upload it to the modeling session.
7. Run the modeling cells from top to bottom.

For a local environment:

```bash
pip install pandas matplotlib scikit-learn jupyter jinja2
jupyter notebook
```

SQLite support is included with Python. The analysis notebook creates `customer_churn.db`; rerunning the table-loading cell replaces the `customers` table. The CSV must be downloaded separately.

## Next steps

- Validate model and threshold choices using cross-validation on training data.
- Explore decision thresholds using validation data and an explicit retention-contact capacity or cost assumption.
- Assess probability calibration before treating model scores as probabilities.
- Validate future churn performance with dated customer outcomes and measure retention impact.

## Limitations

The dataset is a customer snapshot without a dated sequence of outcomes. It supports retrospective churn classification, but cannot verify whether currently existing customers later leave or establish a specific future prediction window.

The classes are imbalanced, so accuracy alone is insufficient. Class-weighted model scores should not be treated as calibrated future churn probabilities without additional assessment. Retention impact would require a separate experiment.
