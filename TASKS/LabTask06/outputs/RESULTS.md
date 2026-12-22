# Lab 06 · Convolution, padding, stride and pooling

Find the vertical edges, check each CNN layer size and apply 2 by 2 max pooling with stride 2.

## Part A

With stride 1 and no padding, 5 − 3 + 1 = 3. Each window subtracts the left column from the right. The sums are 3 × (10 − 0) = 30, 30 and 3 × (10 − 10) = 0. All three rows match.

## Part B

Same padding keeps 28, pooling halves it to 14, valid convolution gives 14 − 3 + 1 = 12 and pooling gives 6. The counts are (9 + 1) × 32 = 320 and (9 × 32 + 1) × 64 = 18,496. Pooling adds no weights.

## Part C

The upper blocks give max(1,3,4,6) = 6 and max(2,1,5,2) = 5. The lower blocks give max(7,2,3,8) = 8 and max(9,1,4,6) = 9.

## Conclusion

The two nonzero output columns locate the vertical edge. The CNN has 18,816 parameters.

## Tables

[edges](tables/edges.csv)

[layers](tables/layers.csv)

[pool](tables/pool.csv)

![edges](figures/edges.png)

![check](figures/check.png)
