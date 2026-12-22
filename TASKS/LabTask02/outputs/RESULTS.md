# Lab 02 · Hidden layers and forward propagation

Compare a single neuron and an MLP on two moons. Check the forward pass for [1, 2]. Why use ReLU?

## Part A

With 400 points for training and 100 for testing, the single neuron scored 86.0%. The hidden layer bent the boundary around the moons and scored 98.0%.

## Part B

The sums are 1 × 0.5 + 2 × 0.25 = 1 and −1 + 2 × 0.5 + 0.5 = 0.5. Using 1/(1 + exp(−z)) gives 0.731059 and 0.622459. Their difference goes into the last sigmoid, giving 0.527123.

## Part C

ReLU is cheap to compute. Its slope is 1 for positive inputs, which lets gradients pass through. For negative inputs it returns 0.

## Conclusion

Without activations, the layers reduce to one linear rule with a bias. Its straight boundary cannot follow both curves.

## Tables

[accuracy](tables/accuracy.csv)

[forward](tables/forward.csv)

[relu](tables/relu.csv)

![boundaries](figures/boundaries.png)
