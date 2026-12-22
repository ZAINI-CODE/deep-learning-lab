# Lab 04 · Binary classification and decision thresholds

Predict malignant tumours. Compare recall, confusion matrices and classification reports at thresholds 0.5 and 0.3.

## Part A

Stratification preserves class proportions. The scaler uses the training means and standard deviations for both sets.

## Part B

The model uses 32 and 16 ReLU units, then a sigmoid. It minimizes binary cross-entropy. I reserved 20% of the training split for validation.

## Part C

Lowering the cutoff changed malignant recall from 92.86% to 95.24%. False alarms changed from 1 to 2.

## Conclusion

For this test set I would use 0.3. It caught 40 malignant cases and missed 2. I prioritized recall and used fewer false alarms to break a tie.

## Tables

[classes](tables/classes.csv)

[tumour history](tables/tumour_history.csv)

[report 0.5](tables/report_0.5.csv)

[report 0.3](tables/report_0.3.csv)

[thresholds](tables/thresholds.csv)

![tumour curves](figures/tumour_curves.png)

![threshold 0.5](figures/threshold_0.5.png)

![threshold 0.3](figures/threshold_0.3.png)
