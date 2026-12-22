# Updating a lab

Check the question in the course PDF. Edit the numbered source in TASKS/_build, run the task, regenerate the Word report and run the verifier. Review the figures and compare the report with metrics.json. Record failed experiments in the run notes. Keep model weights, private credentials and datasets out of Git.

## Rebuild the submission

From the repository root with the local environment active, run these commands in order. The first two commands replace generated files for Tasks 01 and 02. Omit the numbers to rebuild all tasks. Verification and the combined report always cover all twelve.

```bash
python TASKS/_build/build.py 1 2
python TASKS/_build/reports.py 1 2
python TASKS/_build/verify.py
python TASKS/_build/combine.py
```

The runner executes cells in order in a fresh namespace for each task. Check the code excerpts selected by reports.py after source edits. Review the [output index](docs/outputs.md) and README links if an export changes name. Keep the Colab log tied to its original runs.
