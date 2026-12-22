# Lab 07 · Fashion-MNIST with a CNN and an MLP

Compare a CNN and an MLP on Fashion-MNIST after five epochs. Which classes does the CNN mix up most? Show five mistakes.

## Part A

Each image has shape (28, 28, 1). Two convolution and pooling blocks reduce it to a 5 by 5 map with 16 channels before flattening.

## Part B

Both models used 54,000 training and 6,000 validation images. The CNN scored 87.00% and the MLP scored 86.31% on the test set.

## Part C

The most confused pair was T-shirt and Shirt. The CNN made 68 errors in one direction and 174 in the other, for 242 in total.

## Conclusion

The CNN used 27,562 parameters compared with 50,890 in the MLP. The difference in test accuracy (CNN minus MLP) was 0.69 percentage points.

## Tables

[layers](tables/layers.csv)

[cnn history](tables/cnn_history.csv)

[mlp history](tables/mlp_history.csv)

[comparison](tables/comparison.csv)

[confusion](tables/confusion.csv)

[mistakes](tables/mistakes.csv)

![cnn curves](figures/cnn_curves.png)

![mlp curves](figures/mlp_curves.png)

![confusion](figures/confusion.png)

![mistakes](figures/mistakes.png)
