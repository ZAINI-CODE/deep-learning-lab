# Deep Learning Lab

**Muhammad Zain** · Fa-23/BSCS/530 · Section L  
Department of Computer Science, Lahore Garrison University

These 12 independent exercises cover neural networks, data preparation and a handbook search tool. Each folder includes an executed notebook, a Word report and the underlying results. The [official task sheet](TASKS/DL%20Lab%20Tasks.pdf) defines the questions.

[Combined Word report](All%20Lab%20Reports.docx) · [Colab execution times](TASKS/colab-runs.csv) · [Verification results](TASKS/verification.csv)

## Task index

Choose a task number to browse its files. Open **Word** or **ZIP** and select **Download raw file** on GitHub. The ZIP contains the output folder only. Use **Code → Download ZIP** on the repository home page for the entire project.

| Task | Topic | Code | Report | Outputs | Findings |
| --- | --- | --- | --- | --- | --- |
| [01](TASKS/LabTask01/) | TensorFlow and Keras basics | [Notebook](TASKS/LabTask01/Fa-23-BSCS-530_LabTask01.ipynb) | [Word](TASKS/LabTask01/Fa-23-BSCS-530_LabTask01.docx) | [ZIP](TASKS/LabTask01/Fa-23-BSCS-530_LabTask01_outputs.zip) | [Results](TASKS/LabTask01/outputs/RESULTS.md) |
| [02](TASKS/LabTask02/) | Hidden layers and forward propagation | [Notebook](TASKS/LabTask02/Fa-23-BSCS-530_LabTask02.ipynb) | [Word](TASKS/LabTask02/Fa-23-BSCS-530_LabTask02.docx) | [ZIP](TASKS/LabTask02/Fa-23-BSCS-530_LabTask02_outputs.zip) | [Results](TASKS/LabTask02/outputs/RESULTS.md) |
| [03](TASKS/LabTask03/) | MNIST digit recognition | [Notebook](TASKS/LabTask03/Fa-23-BSCS-530_LabTask03.ipynb) | [Word](TASKS/LabTask03/Fa-23-BSCS-530_LabTask03.docx) | [ZIP](TASKS/LabTask03/Fa-23-BSCS-530_LabTask03_outputs.zip) | [Results](TASKS/LabTask03/outputs/RESULTS.md) |
| [04](TASKS/LabTask04/) | Binary classification and decision thresholds | [Notebook](TASKS/LabTask04/Fa-23-BSCS-530_LabTask04.ipynb) | [Word](TASKS/LabTask04/Fa-23-BSCS-530_LabTask04.docx) | [ZIP](TASKS/LabTask04/Fa-23-BSCS-530_LabTask04_outputs.zip) | [Results](TASKS/LabTask04/outputs/RESULTS.md) |
| [05](TASKS/LabTask05/) | Multiclass classification with softmax | [Notebook](TASKS/LabTask05/Fa-23-BSCS-530_LabTask05.ipynb) | [Word](TASKS/LabTask05/Fa-23-BSCS-530_LabTask05.docx) | [ZIP](TASKS/LabTask05/Fa-23-BSCS-530_LabTask05_outputs.zip) | [Results](TASKS/LabTask05/outputs/RESULTS.md) |
| [06](TASKS/LabTask06/) | Convolution, padding, stride and pooling | [Notebook](TASKS/LabTask06/Fa-23-BSCS-530_LabTask06.ipynb) | [Word](TASKS/LabTask06/Fa-23-BSCS-530_LabTask06.docx) | [ZIP](TASKS/LabTask06/Fa-23-BSCS-530_LabTask06_outputs.zip) | [Results](TASKS/LabTask06/outputs/RESULTS.md) |
| [07](TASKS/LabTask07/) | Fashion-MNIST with a CNN and an MLP | [Notebook](TASKS/LabTask07/Fa-23-BSCS-530_LabTask07.ipynb) | [Word](TASKS/LabTask07/Fa-23-BSCS-530_LabTask07.docx) | [ZIP](TASKS/LabTask07/Fa-23-BSCS-530_LabTask07_outputs.zip) | [Results](TASKS/LabTask07/outputs/RESULTS.md) |
| [08](TASKS/LabTask08/) | Exploring Titanic passenger records | [Notebook](TASKS/LabTask08/Fa-23-BSCS-530_LabTask08.ipynb) | [Word](TASKS/LabTask08/Fa-23-BSCS-530_LabTask08.docx) | [ZIP](TASKS/LabTask08/Fa-23-BSCS-530_LabTask08_outputs.zip) | [Results](TASKS/LabTask08/outputs/RESULTS.md) |
| [09](TASKS/LabTask09/) | Cleaning, encoding and scaling the Titanic data | [Notebook](TASKS/LabTask09/Fa-23-BSCS-530_LabTask09.ipynb) | [Word](TASKS/LabTask09/Fa-23-BSCS-530_LabTask09.docx) | [ZIP](TASKS/LabTask09/Fa-23-BSCS-530_LabTask09_outputs.zip) | [Results](TASKS/LabTask09/outputs/RESULTS.md) |
| [10](TASKS/LabTask10/) | Fraud recall and image augmentation | [Notebook](TASKS/LabTask10/Fa-23-BSCS-530_LabTask10.ipynb) | [Word](TASKS/LabTask10/Fa-23-BSCS-530_LabTask10.docx) | [ZIP](TASKS/LabTask10/Fa-23-BSCS-530_LabTask10_outputs.zip) | [Results](TASKS/LabTask10/outputs/RESULTS.md) |
| [11](TASKS/LabTask11/) | Handbook retrieval with MiniLM and FAISS | [Notebook](TASKS/LabTask11/Fa-23-BSCS-530_LabTask11.ipynb) | [Word](TASKS/LabTask11/Fa-23-BSCS-530_LabTask11.docx) | [ZIP](TASKS/LabTask11/Fa-23-BSCS-530_LabTask11_outputs.zip) | [Results](TASKS/LabTask11/outputs/RESULTS.md) |
| [12](TASKS/LabTask12/) | Handbook chatbot and evaluation | [Notebook](TASKS/LabTask12/Fa-23-BSCS-530_LabTask12.ipynb) | [Word](TASKS/LabTask12/Fa-23-BSCS-530_LabTask12.docx) | [ZIP](TASKS/LabTask12/Fa-23-BSCS-530_LabTask12_outputs.zip) | [Results](TASKS/LabTask12/outputs/RESULTS.md) |

## Selected results

With 400 points for training and 100 for testing, the single neuron scored 86.0%. The hidden layer bent the boundary around the moons and scored 98.0%.

![Decision boundaries for the same two moons](docs/images/boundaries.png)

On MNIST, both batch sizes used the same starting weights, 54,000 training images and 6,000 validation images. The test accuracies were 96.96% for 64 and 96.93% for 256.

On Fashion-MNIST, both models used 54,000 training and 6,000 validation images. The CNN scored 87.00% and the MLP scored 86.31% on the test set. The most confused pair was T-shirt and Shirt. The CNN made 68 errors in one direction and 174 in the other, for 242 in total.

![Five Fashion-MNIST mistakes with both labels](docs/images/mistakes.png)

Lowering the cutoff changed malignant recall from 92.86% to 95.24%. False alarms changed from 1 to 2. This is a classroom exercise.

The handbook example uses ten fictional rules. The first chunk contains the attendance rule. The chatbot answered all three supported questions and returned Unknown for the other two. Its no-retrieval baseline always returns Unknown.

![Cosine similarity between questions and chunks](docs/images/similarity.png)

## Install and run

The submitted notebooks ran in Google Colab with Python 3.13.18. Each ran from its first cell in an independent Jupyter kernel via nbclient. The following setup is for local reruns. Use a 64-bit Python 3.12 environment. No GPU or paid model API is required. Start in the repository root.

```powershell
python -m venv .venv
./.venv/Scripts/Activate.ps1
python -m pip install -r requirements.txt
python -m jupyter lab
```

On Linux, activate the environment with `source .venv/bin/activate`. For the screenshots in Tasks 6 and 12, Windows uses installed Microsoft Edge. On Linux install the Playwright browser with `python -m playwright install --with-deps chromium` before running those tasks.

Open the notebook in its own task directory and run all cells in order. Each run writes relative to the working directory. Keep a copy of the saved run before replacing it. Task 12 starts a local Gradio server and uses a browser to capture an answer. Stop the kernel when finished.

Keras loads MNIST and Fashion-MNIST. Seaborn loads Titanic. Scikit-learn supplies the other datasets and simulations. Tasks 11 and 12 use the tokenizer and ONNX weights of [all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) with FAISS. First use requires internet access unless the data are cached. An optional `LAB_ASSETS` directory can hold `tokenizer.json` and `onnx/model.onnx` for offline model loading. Task 12 rebuilds the index itself.

## Project layout

```text
TASKS/
  DL Lab Tasks.pdf
  _build/                     Notebook sources, runner, Word generator and checks
  verification.csv            Checks for the submitted runs
  LabTask01/                  Same structure through LabTask12
    Fa-23-BSCS-530_LabTask01.ipynb
    Fa-23-BSCS-530_LabTask01.docx
    Fa-23-BSCS-530_LabTask01_outputs.zip
    outputs/
      RESULTS.md              Findings and links
      metrics.json            Environment, numerical records and conclusions
      tables/                 CSV exports
      figures/                PNG plots and screenshots
docs/images/                  Selected notebook figures and LGU emblem
```

The root files named Deep Learning Lab preserve the earlier single-notebook experiment. Use All Lab Reports.docx and the individual folders for the latest Colab results. Package versions for each task are recorded in its metrics.json.

For a fresh Colab runtime install missing packages before the first cell. Tasks 6 and 12 need Playwright and Chromium. Tasks 11 and 12 need FAISS, ONNX Runtime and the MiniLM tokenizer. Task 12 also uses Gradio. The screenshot steps run inside the hosted environment. Training scores can vary on another runtime.

For Tasks 6 and 12, run these commands in a Colab setup cell.

```python
%pip install playwright
!python -m playwright install --with-deps chromium
```

For Tasks 11 and 12, install the retrieval packages. Only Task 12 needs Gradio.

```python
%pip install onnxruntime faiss-cpu tokenizers==0.22.2 huggingface-hub==0.36.0 gradio==5.49.1
```

## Rebuild and verify

Run these commands in order from the project root. Omit the task numbers on the first two commands to rebuild all 12. The verifier checks all tasks.

```bash
python TASKS/_build/build.py 1 2
python TASKS/_build/reports.py 1 2
python TASKS/_build/verify.py
python TASKS/_build/combine.py
```

The runner executes each Python cell in order in a fresh task namespace and captures its printed output and plots with nbformat. The numbered text sources hold the title, objective, data, headings, libraries, setup and three parts. Shared code in `common.txt` and `finish.txt` handles exports. To change an implementation, edit its source, rebuild and review the results. The Word generator selects excerpts from the executed code. Update its selection if a line changes.

The [verification ledger](TASKS/verification.csv) records 60 code cells, 23 PNGs, 48 CSV files and 95 archived artifacts. The checker compares CSV values, notebook images, report tables, calculations and ZIP contents. Some checks are specific to this dataset and expected answers. Hardware, package versions and training order can change scores. Review new measurements before updating the examples above.

## Run notes and use

Without retrieved text the extractor always says Unknown. It got 2/5 correct that way and 5/5 with retrieval. For the bus question at 0.40 it returned ‘The library opens at 8 am and closes at 6 pm from Monday to Friday.’. At 0.50 it returned ‘Unknown’. The first runs of Tasks 6 and 12 stopped because Chromium lacked libatk. After installing the browser dependencies, both ran again from the beginning. All submitted notebooks completed without cell exceptions.

This private repository contains student details and course material. Keep the course sheet and LGU emblem under their original terms. No redistribution license is granted here. See [contribution notes](CONTRIBUTING.md).
