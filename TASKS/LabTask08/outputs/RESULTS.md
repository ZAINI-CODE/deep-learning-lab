# Lab 08 · Exploring Titanic passenger records

Explore the Titanic data. Check missing values and duplicates, plot the distributions and survival rates, and find five cleaning steps.

## Part A

The table has 891 rows and 15 columns. There are 107 duplicates. Only 203 rows have a deck. The mean fare of 32.20 is above the median of 14.45.

## Part B

The median age is 28. Most fares are below 50. Third class is largest with 491 passengers. There are 577 men. Survival was 74.2% for women and 18.9% for men. First class had 63.0% survival against 24.2% in third class.

## Part C

Fare and class number have correlation -0.55. The lower class numbers generally have higher fares.

## Conclusion

1. Remove duplicate rows. 2. Fill age gaps with the training median. 3. Use the most common training port for missing codes. 4. Drop deck because most entries are missing. 5. Cap extreme fares using the training quartiles.

## Tables

[columns](tables/columns.csv)

[summary](tables/summary.csv)

[rates](tables/rates.csv)

[correlations](tables/correlations.csv)

![distributions](figures/distributions.png)

![survival](figures/survival.png)

![correlation](figures/correlation.png)
