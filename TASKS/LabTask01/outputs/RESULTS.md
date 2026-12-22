# Lab 01 · TensorFlow and Keras basics

Learn the Lahore taxi fare from trips of 1 to 10 km. What does a 12.5 km trip cost? Compare two training lengths.

## Part A

Both float32 tensors changed from (10,) to (10, 1). Each row pairs a distance with its fare.

## Part B

I used SGD at 0.024 and mean squared error. After 1,000 epochs the model learned a rate of 30.0003 and a fixed charge of 49.9982.

## Part C

The true fare is 50 + 30 × 12.5 = Rs. 425. The absolute error fell from Rs. 12.9294 to Rs. 0.0014 after 900 extra epochs.

## Conclusion

The neuron predicts Rs. 425.00 for a 12.5 km trip.

## Tables

[trips](tables/trips.csv)

[training](tables/training.csv)

[loss](tables/loss.csv)

[prediction](tables/prediction.csv)

![loss](figures/loss.png)
