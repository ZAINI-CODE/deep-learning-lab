<p align="center"><img src="docs/images/lgu.png" alt="Lahore Garrison University" width="120"></p>
<h1 align="center">Deep Learning Lab</h1>
<p align="center">Twelve implemented lab exercises · Google Colab and Jupyter<br>Muhammad Zain · FA-23-BSCS-530 · Section L</p>

## Overview

Twelve Deep Learning Lab tasks for Lahore Garrison University. Each task folder contains a notebook, Word report, output archive, metrics, tables and figures. Existing implementations and task folders are preserved.

Computer Vision work has a separate repository: [Computer Vision Lab manuals and assignments (private; access required)](https://github.com/ZAINI-CODE/computer-vision-lab), with the Task 1 reference PDF, original manuals 02–14, their notebooks and Word reports, and four assignments.

## Task index

| Task | Topic | Recorded result | Notebook | Word report | Results |
| --- | --- | --- | --- | --- | --- |
| [01](TASKS/LabTask01/) | TensorFlow and Keras basics | Learned fare rule predicts about Rs. 425.00 for 12.5 km | [Notebook](TASKS/LabTask01/Fa-23-BSCS-530_LabTask01.ipynb) | [Word](TASKS/LabTask01/Fa-23-BSCS-530_LabTask01.docx) | [Summary](TASKS/LabTask01/outputs/RESULTS.md) |
| [02](TASKS/LabTask02/) | Hidden layers and forward propagation | Two moons: 86% single neuron; 98% MLP | [Notebook](TASKS/LabTask02/Fa-23-BSCS-530_LabTask02.ipynb) | [Word](TASKS/LabTask02/Fa-23-BSCS-530_LabTask02.docx) | [Summary](TASKS/LabTask02/outputs/RESULTS.md) |
| [03](TASKS/LabTask03/) | MNIST digit recognition | Test accuracy 96.96% at batch 64; 96.93% at 256 | [Notebook](TASKS/LabTask03/Fa-23-BSCS-530_LabTask03.ipynb) | [Word](TASKS/LabTask03/Fa-23-BSCS-530_LabTask03.docx) | [Summary](TASKS/LabTask03/outputs/RESULTS.md) |
| [04](TASKS/LabTask04/) | Binary classification and thresholds | Malignant recall 92.86% → 95.24% at cutoff 0.3 | [Notebook](TASKS/LabTask04/Fa-23-BSCS-530_LabTask04.ipynb) | [Word](TASKS/LabTask04/Fa-23-BSCS-530_LabTask04.docx) | [Summary](TASKS/LabTask04/outputs/RESULTS.md) |
| [05](TASKS/LabTask05/) | Multiclass softmax classification | 36/36 test examples correct on recorded split | [Notebook](TASKS/LabTask05/Fa-23-BSCS-530_LabTask05.ipynb) | [Word](TASKS/LabTask05/Fa-23-BSCS-530_LabTask05.docx) | [Summary](TASKS/LabTask05/outputs/RESULTS.md) |
| [06](TASKS/LabTask06/) | Convolution, padding, stride and pooling | Hand checks passed; CNN has 18,816 parameters | [Notebook](TASKS/LabTask06/Fa-23-BSCS-530_LabTask06.ipynb) | [Word](TASKS/LabTask06/Fa-23-BSCS-530_LabTask06.docx) | [Summary](TASKS/LabTask06/outputs/RESULTS.md) |
| [07](TASKS/LabTask07/) | Fashion-MNIST CNN and MLP | CNN 87.00%; MLP 86.31% test accuracy | [Notebook](TASKS/LabTask07/Fa-23-BSCS-530_LabTask07.ipynb) | [Word](TASKS/LabTask07/Fa-23-BSCS-530_LabTask07.docx) | [Summary](TASKS/LabTask07/outputs/RESULTS.md) |
| [08](TASKS/LabTask08/) | Titanic exploratory analysis | 891 records, 107 duplicates; survival by sex and class | [Notebook](TASKS/LabTask08/Fa-23-BSCS-530_LabTask08.ipynb) | [Word](TASKS/LabTask08/Fa-23-BSCS-530_LabTask08.docx) | [Summary](TASKS/LabTask08/outputs/RESULTS.md) |
| [09](TASKS/LabTask09/) | Data cleaning, encoding and scaling | Train/test shapes (627, 11) and (157, 11) | [Notebook](TASKS/LabTask09/Fa-23-BSCS-530_LabTask09.ipynb) | [Word](TASKS/LabTask09/Fa-23-BSCS-530_LabTask09.docx) | [Summary](TASKS/LabTask09/outputs/RESULTS.md) |
| [10](TASKS/LabTask10/) | Class imbalance and image augmentation | Fraud recall: 38.10% baseline; 71.43% oversampling; 66.67% SMOTE | [Notebook](TASKS/LabTask10/Fa-23-BSCS-530_LabTask10.ipynb) | [Word](TASKS/LabTask10/Fa-23-BSCS-530_LabTask10.docx) | [Summary](TASKS/LabTask10/outputs/RESULTS.md) |
| [11](TASKS/LabTask11/) | MiniLM and FAISS handbook retrieval | Top attendance match score 0.5284 | [Notebook](TASKS/LabTask11/Fa-23-BSCS-530_LabTask11.ipynb) | [Word](TASKS/LabTask11/Fa-23-BSCS-530_LabTask11.docx) | [Summary](TASKS/LabTask11/outputs/RESULTS.md) |
| [12](TASKS/LabTask12/) | Handbook chatbot and evaluation | Retrieval 5/5 test questions; no-retrieval 2/5 | [Notebook](TASKS/LabTask12/Fa-23-BSCS-530_LabTask12.ipynb) | [Word](TASKS/LabTask12/Fa-23-BSCS-530_LabTask12.docx) | [Summary](TASKS/LabTask12/outputs/RESULTS.md) |

The figures below are linked from the committed task outputs. All reported metrics come from the corresponding RESULTS.md files and describe those saved runs; scores can vary with runtime and training randomness.

## Figures

Task 02 compares a single neuron and an MLP on the same two-moons split.

![Task 02 decision boundaries](TASKS/LabTask02/outputs/figures/boundaries.png)

Task 07's confusion matrix shows the classes the CNN mixes up.

![Task 07 confusion matrix](TASKS/LabTask07/outputs/figures/confusion.png)

Task 11 records the similarity of handbook chunks to the query.

![Task 11 similarity plot](TASKS/LabTask11/outputs/figures/similarity.png)

## Organization

TASKS/LabTask01 through LabTask12 each contain the notebook, Word report and outputs folder. Each outputs folder contains results, metrics, tables and figures. The matching ZIP packages the output folder. TASKS/_build contains the source and utilities used for the existing reports. docs/images holds the README figures and university logo.

## Setup and run

Google Colab is the simplest option: open a task notebook and run its cells in order. For local use, create a Python 3.12 virtual environment, then run:

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt
    python -m jupyter lab

On Linux or macOS, activate with source .venv/bin/activate. Datasets such as MNIST and Fashion-MNIST load through their libraries. Retrieval tasks may need internet access for model files on the first run. Task-specific setup notes are inside the notebooks.

## Technologies

TensorFlow/Keras, NumPy, pandas, Matplotlib, seaborn, scikit-learn, imbalanced-learn, FAISS, ONNX Runtime, Gradio, Jupyter and python-docx. Exact local dependencies are listed in requirements.txt.

## Verification and course materials

- [Verification summary](TASKS/verification.csv)
- [Colab run timings](TASKS/colab-runs.csv)
- [Official Deep Learning task sheet](TASKS/DL%20Lab%20Tasks.pdf)
- [Combined Word reports](All%20Lab%20Reports.docx)
- [Computer Vision Lab manuals, notebooks and assignments (private; access required)](https://github.com/ZAINI-CODE/computer-vision-lab)

---
**Course:** Deep Learning Lab · **Department:** Computer Science · **Lahore Garrison University, Lahore**
