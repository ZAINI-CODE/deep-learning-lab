# Lab 10 · Fraud recall and image augmentation

Compare fraud recall before and after random oversampling and SMOTE. Make eight variations of one Fashion-MNIST image.

## Part A

The original model found 8 of 21 test fraud cases. Recall was 38.10%.

## Part B

Random oversampling copied training examples and gave 71.43% recall. SMOTE interpolated between training examples and gave 66.67%. Both used the same test set.

## Part C

A horizontal flip changes the direction of the ankle boot. Rotation changes its angle and zoom changes its size. The eight images all come from one original.

## Conclusion

RandomOverSampler had the highest fraud recall on this split at 71.43%.

## Tables

[counts](tables/counts.csv)

[recall](tables/recall.csv)

![augmented](figures/augmented.png)
