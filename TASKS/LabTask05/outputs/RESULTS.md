# Lab 05 · Multiclass classification with softmax

Use one-hot labels to classify wine. Check the layer sizes, test accuracy, confusion matrix and first three predictions. When can we use sparse labels?

## Part A

The 1 marks the correct class. I scaled the data using training statistics and kept 36 samples for testing.

## Part B

Each output unit has one bias. Keras confirms 275 trainable parameters. The one-hot targets use categorical cross-entropy.

## Part C

The largest softmax probability gives the prediction. The model got 36 of 36 right, or 100.00%.

## Conclusion

For integer targets 0, 1 and 2, sparse_categorical_crossentropy avoids the one-hot conversion. The output still has three probabilities.

## Tables

[one hot](tables/one_hot.csv)

[parameters](tables/parameters.csv)

[training](tables/training.csv)

[confusion](tables/confusion.csv)

[probabilities](tables/probabilities.csv)

![confusion](figures/confusion.png)
