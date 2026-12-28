# Evaluation and limits

## Software verification

A local Python 3.12 run of the [test suite](../tests/) passed 271 tests. They cover parsing, validation, QR decoding, score boundaries, missing models, API behaviour, input changes, domain lookup controls, explanations and training. One warning concerned a deprecated HTTP test client in the local FastAPI stack. Run `python verify_project.py` to train missing demo models and run the suite.

The browser checks included rendering the home page at 390 and 1,340 pixels wide, running a sample message and clearing a previous result. On a clean checkout, the first scan built the models. Email and QR uploads, direct URL checks and the input-free JSON downloads also passed in the browser. The browser extension and the Docker image have separate runtimes. Their end-to-end behaviour was not tested in this run.

## Model data

| Model | Demo rows | Exact duplicates discarded | Train | Held out |
|---|---:|---:|---:|---:|
| Message text | 760 | 125 | 476 | 159 |
| URL | 1,000 | 183 | 612 | 205 |

The included generators vary a small number of templates. The split is stratified by class after exact duplicate removal. Similar templates can still occur in both sets. Both component classifiers scored 1.0 on accuracy in this demo split, which is too easy to establish generalisation. The combined score has no measured real-world detection rate.

The models can miss a malicious message, flag legitimate mixed-language text or misread a new domain. An older domain can also host harmful content. The brand list is finite and some messages have no available domain data.

## Next evaluation

Use an independent labelled dataset with appropriate permissions. Group related campaigns and domains before splitting, reserve a later time window, and compare text alone, URLs alone and the combined score. Report class counts, precision, recall, false-positive rate, calibration and latency alongside failures and missing lookups. Keep the decision thresholds fixed during final evaluation.
