# Lab 12 · Handbook chatbot and evaluation

Build an extractive handbook chatbot in Gradio. Show the sources and compare five answers with and without retrieval.

## Part A

The prompt puts the retrieved text beside the question. The extractor compares complete rules with the question and quotes the closest rule if its score reaches 0.50.

## Part B

The chat shows the answer and the matching chunk numbers, scores and source text. The screenshot shows the attendance question.

## Part C

Without retrieved text the extractor always says Unknown. It got 2/5 correct that way and 5/5 with retrieval. For the bus question at 0.40 it returned ‘The library opens at 8 am and closes at 6 pm from Monday to Friday.’. At 0.50 it returned ‘Unknown’.

## Conclusion

The handbook gives no bus schedule. Raising the cutoff rejected an unrelated rule in this test. I would test more questions outside the handbook and split on rule boundaries to avoid cutting sentences.

## Tables

[prompt](tables/prompt.csv)

[evaluation](tables/evaluation.csv)

[cutoff](tables/cutoff.csv)

![interface](figures/interface.png)

![chat](figures/chat.png)
