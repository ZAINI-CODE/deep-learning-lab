# Lab 03 · MNIST digit recognition

Show nine MNIST digits. Check the MLP parameter count and compare batch sizes 64 and 256 over five epochs.

## Part A

Dividing by 255 gives pixel values from 0 to 1. Each training row holds 784 pixels.

## Part B

One bias per unit gives 109,386 parameters in total. The layer counts agree with the Keras summary.

## Part C

Each run used the same starting weights, 54,000 training images and 6,000 validation images. The test accuracies were 97.38% for 64 and 96.94% for 256.

## Conclusion

Batch size 64 gave 844 updates per epoch against 211 for size 256. The accuracy difference (64 minus 256) was 0.44 percentage points.

## Tables

[samples](tables/samples.csv)

[parameters](tables/parameters.csv)

[batch 64 history](tables/batch_64_history.csv)

[batch 256 history](tables/batch_256_history.csv)

[comparison](tables/comparison.csv)

![digits](figures/digits.png)

![batch 64 curves](figures/batch_64_curves.png)

![batch 256 curves](figures/batch_256_curves.png)
