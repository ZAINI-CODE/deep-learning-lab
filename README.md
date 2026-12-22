# Deep Learning Lab

**Muhammad Zain** · Fa-23/BSCS/530 · Section L · Computer Science, Lahore Garrison University

[Task guide](#task-guide) · [Results](#results) · [All outputs](docs/outputs.md) · [Setup](#setup) · [Verification](#verification) · [Repository map](#repository-map)

Twelve independent Python notebooks explore how neural networks learn, how data preparation affects evaluation, and how retrieval changes a chatbot’s answers. Each notebook includes its saved run. Start with the [course questions](TASKS/DL%20Lab%20Tasks.pdf) or read the [combined Word report](All%20Lab%20Reports.docx).

![Two moons test set with the straight decision boundary of a single neuron and the curved boundary of an MLP](TASKS/LabTask02/outputs/figures/boundaries.png)

**Task 02 · What does a hidden layer change?** On the same 100 test points, the single neuron classified 86 correctly. The multilayer perceptron followed the two curves and classified 98 correctly. [Compare the models](TASKS/LabTask02/outputs/tables/accuracy.csv)

## Task guide

Select a **topic** to open its executed notebook, a **result** to inspect the supporting CSV, or a **number** to browse the task folder. The [output index](docs/outputs.md) links every figure, metrics file, table folder and ZIP.

| Lab | Notebook | Saved result | Report |
| :-- | :-- | :-- | :-- |
| [01](TASKS/LabTask01/) | [Taxi fare regression](TASKS/LabTask01/Fa-23-BSCS-530_LabTask01.ipynb) | [Rs. 425.00 for 12.5 km](TASKS/LabTask01/outputs/tables/prediction.csv) | [Findings](TASKS/LabTask01/outputs/RESULTS.md) · [Word](TASKS/LabTask01/Fa-23-BSCS-530_LabTask01.docx) |
| [02](TASKS/LabTask02/) | [Two moons and hidden layers](TASKS/LabTask02/Fa-23-BSCS-530_LabTask02.ipynb) | [86% → 98% test accuracy](TASKS/LabTask02/outputs/tables/accuracy.csv) | [Findings](TASKS/LabTask02/outputs/RESULTS.md) · [Word](TASKS/LabTask02/Fa-23-BSCS-530_LabTask02.docx) |
| [03](TASKS/LabTask03/) | [MNIST batch size](TASKS/LabTask03/Fa-23-BSCS-530_LabTask03.ipynb) | [96.96% vs 96.93%](TASKS/LabTask03/outputs/tables/comparison.csv) | [Findings](TASKS/LabTask03/outputs/RESULTS.md) · [Word](TASKS/LabTask03/Fa-23-BSCS-530_LabTask03.docx) |
| [04](TASKS/LabTask04/) | [Binary classification thresholds](TASKS/LabTask04/Fa-23-BSCS-530_LabTask04.ipynb) | [3 → 2 missed positives](TASKS/LabTask04/outputs/tables/thresholds.csv) | [Findings](TASKS/LabTask04/outputs/RESULTS.md) · [Word](TASKS/LabTask04/Fa-23-BSCS-530_LabTask04.docx) |
| [05](TASKS/LabTask05/) | [Wine classification](TASKS/LabTask05/Fa-23-BSCS-530_LabTask05.ipynb) | [36/36 test predictions correct](TASKS/LabTask05/outputs/tables/confusion.csv) | [Findings](TASKS/LabTask05/outputs/RESULTS.md) · [Word](TASKS/LabTask05/Fa-23-BSCS-530_LabTask05.docx) |
| [06](TASKS/LabTask06/) | [Convolution and pooling](TASKS/LabTask06/Fa-23-BSCS-530_LabTask06.ipynb) | [18,816 CNN parameters](TASKS/LabTask06/outputs/tables/layers.csv) | [Findings](TASKS/LabTask06/outputs/RESULTS.md) · [Word](TASKS/LabTask06/Fa-23-BSCS-530_LabTask06.docx) |
| [07](TASKS/LabTask07/) | [Fashion-MNIST classifiers](TASKS/LabTask07/Fa-23-BSCS-530_LabTask07.ipynb) | [87.00% CNN vs 86.31% MLP](TASKS/LabTask07/outputs/tables/comparison.csv) | [Findings](TASKS/LabTask07/outputs/RESULTS.md) · [Word](TASKS/LabTask07/Fa-23-BSCS-530_LabTask07.docx) |
| [08](TASKS/LabTask08/) | [Titanic exploration](TASKS/LabTask08/Fa-23-BSCS-530_LabTask08.ipynb) | [714 ages recorded in 891 rows](TASKS/LabTask08/outputs/tables/summary.csv) | [Findings](TASKS/LabTask08/outputs/RESULTS.md) · [Word](TASKS/LabTask08/Fa-23-BSCS-530_LabTask08.docx) |
| [09](TASKS/LabTask09/) | [Titanic preprocessing](TASKS/LabTask09/Fa-23-BSCS-530_LabTask09.ipynb) | [627 train and 157 test rows](TASKS/LabTask09/outputs/tables/shapes.csv) | [Findings](TASKS/LabTask09/outputs/RESULTS.md) · [Word](TASKS/LabTask09/Fa-23-BSCS-530_LabTask09.docx) |
| [10](TASKS/LabTask10/) | [Fraud recall and augmentation](TASKS/LabTask10/Fa-23-BSCS-530_LabTask10.ipynb) | [71.43% recall with oversampling](TASKS/LabTask10/outputs/tables/recall.csv) | [Findings](TASKS/LabTask10/outputs/RESULTS.md) · [Word](TASKS/LabTask10/Fa-23-BSCS-530_LabTask10.docx) |
| [11](TASKS/LabTask11/) | [Handbook search](TASKS/LabTask11/Fa-23-BSCS-530_LabTask11.ipynb) | [Chunk 1 ranked first at 0.5284](TASKS/LabTask11/outputs/tables/retrieval.csv) | [Findings](TASKS/LabTask11/outputs/RESULTS.md) · [Word](TASKS/LabTask11/Fa-23-BSCS-530_LabTask11.docx) |
| [12](TASKS/LabTask12/) | [Handbook chatbot](TASKS/LabTask12/Fa-23-BSCS-530_LabTask12.ipynb) | [5/5 answers scored correct](TASKS/LabTask12/outputs/tables/evaluation.csv) | [Findings](TASKS/LabTask12/outputs/RESULTS.md) · [Word](TASKS/LabTask12/Fa-23-BSCS-530_LabTask12.docx) |

## Results

### Image classification

On MNIST, increasing the batch size from 64 to 256 reduced the number of updates per epoch from 844 to 211. Test accuracy differed by just **0.03 percentage points** after five epochs with the same starting weights. [Training curves for 64](TASKS/LabTask03/outputs/figures/batch_64_curves.png) · [Training curves for 256](TASKS/LabTask03/outputs/figures/batch_256_curves.png)

On Fashion-MNIST, the CNN reached **87.00%** with 27,562 parameters. The MLP reached **86.31%** with 50,890. The CNN confused T-shirt and Shirt 242 times across both directions in the [confusion matrix](TASKS/LabTask07/outputs/tables/confusion.csv).

![Five Fashion-MNIST errors showing the predicted and true labels](TASKS/LabTask07/outputs/figures/mistakes.png)

### Finding rare cases

In the [threshold experiment](TASKS/LabTask04/outputs/tables/thresholds.csv), lowering the cutoff from 0.5 to 0.3 caught one more positive case out of 42 and raised false alarms from one to two. This exercise uses a classroom dataset.

Task 10 changed the training distribution while keeping the same 21 positive cases in the synthetic fraud test set. [View the sampling counts and recall](TASKS/LabTask10/outputs/tables/recall.csv).

| Training set | Fraud cases found | Recall |
| :-- | --: | --: |
| Original | 8 / 21 | 38.10% |
| Random oversampling | 15 / 21 | 71.43% |
| SMOTE | 14 / 21 | 66.67% |

### Handbook retrieval

MiniLM embeds each of three overlapping chunks from a fictional handbook into 384 dimensions. FAISS ranked the chunk containing the attendance rule first. The extractor quotes a rule when its score reaches 0.50 and returns **Unknown** otherwise.

![Similarity of three questions to the three handbook chunks](TASKS/LabTask11/outputs/figures/similarity.png)

The [five-question evaluation](TASKS/LabTask12/outputs/tables/evaluation.csv) includes three supported questions and two outside the handbook. Always answering Unknown scored **2/5**. With retrieval the system scored **5/5** on this small example. At a [lower cutoff of 0.40](TASKS/LabTask12/outputs/tables/cutoff.csv), a bus question incorrectly returned library hours. [See the Gradio conversation](TASKS/LabTask12/outputs/figures/chat.png).

## Technologies

| Purpose | Tools |
| :-- | :-- |
| Training and evaluation | TensorFlow, Keras, scikit-learn, imbalanced-learn |
| Data and visualization | NumPy, pandas, Matplotlib, seaborn |
| Search and chat | Hugging Face tokenizers, ONNX Runtime, FAISS, Gradio |
| Execution and reporting | JupyterLab, nbformat, Playwright, Pillow, python-docx |

## Setup

To read the results, open any notebook or findings page above. For a local rerun, use 64-bit Python 3.12 and Git. Start in a fresh clone so the submitted outputs remain available.

```bash
git clone https://github.com/ZAINI-CODE/deep-learning-lab.git
cd deep-learning-lab
python -m venv .venv
```

Activate with `.\.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` on Linux. Then install the [local dependencies](requirements.txt).

```bash
python -m pip install -r requirements.txt
python -m jupyter lab
```

1. Open a notebook inside its own task directory, for example [Task 01](TASKS/LabTask01/). Run all cells in order. Relative writes can replace the task’s saved outputs.
2. Allow first-run downloads for MNIST, Fashion-MNIST, Titanic and [MiniLM](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2). For offline model loading, point `LAB_ASSETS` at a directory containing `tokenizer.json` and `onnx/model.onnx`.
3. Tasks 06 and 12 capture browser screenshots. Windows uses installed Edge. On Linux run `python -m playwright install --with-deps chromium` before starting these tasks. Task 12 rebuilds its own index and starts a local Gradio app. Stop its kernel when finished.

## Verification

Run this from the repository root to check the saved submission without retraining models. The verifier rewrites [verification.csv](TASKS/verification.csv).

```bash
python TASKS/_build/verify.py
```

The 12 submitted runs passed checks covering **60 code cells**, **23 PNGs**, **48 CSV tables** and **95 files inside the output archives**. The checker compares notebook sources and images, numerical records, Word tables and ZIP contents. These counts overlap because each ZIP includes the corresponding output files.

The [Colab log](TASKS/colab-runs.csv) records Python 3.13.18. The submitted runs used independent kernels through nbclient. Tasks 06 and 12 were restarted after installing missing Chromium libraries. Each task’s `metrics.json` records its package versions. The local environment differs from Colab, so training results can vary.

## Repository map

```text
All Lab Reports.docx            Combined submission
TASKS/
├── DL Lab Tasks.pdf            Course questions
├── LabTask01/ … LabTask12/     One directory per exercise
│   ├── *.ipynb                 Executed notebook
│   ├── *.docx                  Individual report
│   ├── *_outputs.zip           Portable copy of outputs/
│   └── outputs/
│       ├── RESULTS.md          Findings and supporting links
│       ├── metrics.json        Run environment and measurements
│       ├── figures/            Plots and screenshots
│       └── tables/             CSV exports
├── _build/                     Sources, runner and report tools
├── colab-runs.csv              Execution times
└── verification.csv            Per-task checks
docs/                           Output index and report assets
archive/                        Earlier notebook and report
requirements.txt                Local environment
```

The [archive](archive/) preserves the earlier combined experiment. Use [TASKS](TASKS/) for the submitted runs. See [contribution notes](CONTRIBUTING.md) for rebuilding reports and notebooks.

The course sheet and LGU emblem remain subject to their original terms. No redistribution license is granted here.
