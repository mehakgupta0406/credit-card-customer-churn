# Model validation results

Verified by a [successful fresh Linux run](https://github.com/mehakgupta0406/credit-card-customer-churn/actions/runs/47101733108) on December 3, 2026, using source commit `a84e8a3d2c8b36d8e9e93f6e75da8f1caf7c00c5`.

**[Executed notebook](03_model_validation.executed.ipynb)** · **[Complete results ZIP](model-validation-results.zip?raw=true)** · **[Run configuration and metrics](validation_summary.json)**

## Cross-validation and calibration

Five outer stratified folds compare the original model pipelines with sigmoid calibration. Each calibrated model uses three inner training folds. All preprocessing stays within the appropriate fitting fold. The selected candidate is **Random Forest with sigmoid calibration**, based on the lowest mean outer-fold log loss.

| Candidate | Mean validation log loss | Mean validation average precision |
| --- | ---: | ---: |
| Logistic Regression, uncalibrated | 0.3476 | 0.7483 |
| Logistic Regression, sigmoid | 0.2371 | 0.7483 |
| Random Forest, uncalibrated | 0.1358 | 0.9401 |
| Random Forest, sigmoid | 0.1112 | 0.9401 |

For Random Forest, mean Brier score decreased from **0.03781 to 0.03095**. Lower Brier score and log loss indicate better overall probability quality; these metrics include discrimination as well as calibration. The plot provides a separate reliability view.

![Training out-of-fold calibration curves for all four candidates](calibration_curves.png)

See [per-fold metrics](cv_fold_metrics.csv), [fold means and standard deviations](cv_summary.csv), and [pooled out-of-fold metrics](oof_metrics.csv). Standard deviations are descriptive, not confidence intervals. Pooled ranking metrics can differ from averages of per-fold ranking metrics.

## Threshold selection

An illustrative cost of **5 units per missed churner** and **1 unit per false alarm** selected a threshold of **0.11**, using training out-of-fold scores. The grid uses increments of 0.005. The threshold was frozen before the reused-test evaluation.

![Illustrative training cost across decision thresholds, with 0.11 selected](threshold_cost.png)

The table compares two thresholds for the **same calibrated Random Forest**, fitted on all 8,101 training rows. It is different from the original uncalibrated Random Forest reported in the dashboard.

| Reused-test outcome | Threshold 0.50 | Selected threshold 0.11 |
| --- | ---: | ---: |
| Accuracy | 95.46% | 94.72% |
| Churn precision | 88.70% | 77.81% |
| Churn recall | 82.15% | 93.85% |
| Churn F1 | 0.8530 | 0.8508 |
| Caught churners | 267 | 305 |
| Missed churners | 58 | 20 |
| False alarms | 34 | 87 |
| Correct stays | 1,667 | 1,614 |
| Customers flagged | 301 | 392 |
| Illustrative cost: 5 × missed + false alarms | 324 | 187 |

The selected threshold caught **38 additional churners** and produced **53 additional false alarms**. Its lower illustrative cost depends on the assumed cost weights. It does not maximize accuracy or F1 and is not a universal best cutoff. Full figures are in [reused_test_comparison.csv](reused_test_comparison.csv).

## Scope and reproducibility

- The 2,026-customer test set contains 325 churners and has already been examined in this project. These are **reused-test comparisons**, not a fresh untouched assessment.
- Neither candidate nor threshold selection uses test labels. Training validation outcomes do guide selection, so their selection scores are not independent final performance estimates.
- Calibration describes this historical snapshot, not verified probabilities of future churn. Relative costs are illustrative, not measured bank costs or retention treatment effects.
- The Power BI dashboard retains the original baseline snapshot on its first four pages and reports these extended results on a separate Calibrated validation page.
- The JSON records Python and scientific library versions. The complete ZIP includes training out-of-fold scores, test predictions, threshold-search results, plots, and the executed notebook. Rerun [notebook 03](../03_model_validation.ipynb) or the [workflow](../.github/workflows/model-validation.yml) to regenerate them.
