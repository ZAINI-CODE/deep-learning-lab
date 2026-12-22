# Deep Learning Lab

Muhammad Zain · Department of Computer Science · Lahore Garrison University

[View the notebook](Deep%20Learning%20Lab.ipynb) · [Download the Word report](Deep%20Learning%20Lab.docx)

The notebook contains 12 exercises. Each question is followed by one code cell and its saved results. The Word report includes the calculations, plots and explanations.

## Run in Google Colab

1. Download the notebook and open [Google Colab](https://colab.research.google.com/).
2. Choose **File → Upload notebook** and select `Deep Learning Lab.ipynb`.
3. Connect to a Python runtime and choose **Runtime → Run all**. Start at Task 1 because later cells reuse imports, functions and data.

A CPU runtime works. Keep internet access enabled for the datasets, MiniLM weights and packages installed in Tasks 11 and 12. The first download can take a few minutes. A Hugging Face account is optional for the public model.

Task 12 starts a Gradio demo. Colab may create a temporary public link. Use only the fictional handbook in the exercise and avoid entering personal information. Stop the runtime when finished.

## Exercises and results

All 12 code cells completed in the saved Google Colab run. Training results can vary slightly with the runtime.

| Task | Exercise | Result from the saved run |
| --- | --- | --- |
| 1 | Learn a taxi fare from trip records | Rs. 425.00 for 12.5 km |
| 2 | Compare decision boundaries on two moons | Single neuron 86%, MLP 98% |
| 3 | Recognize MNIST digits | Batch 64 scored 96.96%, batch 256 scored 96.93% |
| 4 | Compare two screening thresholds | Malignant recall rose from 92.9% to 95.2% |
| 5 | Classify wine samples | 36 of 36 test samples correct |
| 6 | Calculate convolution and max pooling | 18,816 trainable parameters |
| 7 | Classify Fashion-MNIST images | CNN 87.00%, MLP 86.31% |
| 8 | Explore Titanic passenger records | 891 records and 107 duplicate rows |
| 9 | Clean and scale the Titanic data | 627 training rows and 157 test rows with 11 features |
| 10 | Compare fraud recall and augment images | Random oversampling found 15 of 21 fraud cases |
| 11 | Retrieve handbook rules with MiniLM and FAISS | Chunk 1 contained the attendance rule |
| 12 | Test an extractive chatbot | Three handbook answers and two correct “Unknown” responses |

## Data and tools

The exercises use TensorFlow and Keras, NumPy, pandas, scikit-learn, imbalanced-learn, Matplotlib and Seaborn. The retrieval exercises use [all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2), ONNX Runtime, FAISS and Gradio.

The notebook fetches MNIST and Fashion-MNIST through Keras, Titanic through Seaborn, and the wine and breast cancer datasets through scikit-learn. The fraud records are simulated. The handbook rules are examples written for the lab and do not describe official university policy.
