# Lab 11 · Handbook retrieval with MiniLM and FAISS

Split a sample handbook into overlapping chunks. Compare three questions with MiniLM and use FAISS to find the top three attendance matches.

## Part A

A step of 250 characters leaves 50 shared characters in adjacent 300-character windows. The handbook produced 3 chunks.

## Part B

MiniLM produced 384 values per chunk. The dot product of normalized vectors equals cosine similarity. Larger scores mean closer matches.

## Part C

Chunk 1 ranked first with score 0.5284. Only the first chunk contains the attendance percentage.

## Conclusion

The sample rule requires 75% attendance. Asking for three matches returns every chunk here, so the other two are not evidence for the answer.

## Tables

[rules](tables/rules.csv)

[chunks](tables/chunks.csv)

[scores](tables/scores.csv)

[retrieval](tables/retrieval.csv)

![similarity](figures/similarity.png)
