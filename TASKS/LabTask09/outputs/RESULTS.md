# Lab 09 · Cleaning, encoding and scaling the Titanic data

Clean the Titanic data. Find and cap fare outliers, add family size, encode categories and scale the 80/20 split without test leakage.

## Part A

Removing 107 duplicates prevents repeated rows from crossing the split. The median age of 28 resists extreme values. The most frequent port, S, fills missing codes. I dropped deck because 688 records have no value.

## Part B

IQR = 31.85415 − 8.05000 = 23.80415. Q1 − 1.5 × IQR and Q3 + 1.5 × IQR give -27.656225 and 67.560375. I capped 108 fares and kept every remaining record.

## Part C

Family size counts siblings or spouses, parents or children and the passenger. I encoded sex and port, aligned the test columns and excluded alive because it reveals survival.

## Conclusion

The training matrix has shape (627, 11) and the test matrix has shape (157, 11). Using the training means and scales keeps test information out of preprocessing.

## Tables

[cleaning](tables/cleaning.csv)

[limits](tables/limits.csv)

[shapes](tables/shapes.csv)

[features](tables/features.csv)

![fares](figures/fares.png)
