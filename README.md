# CyGuard

**What made this message look suspicious?** CyGuard checks messages, email files, links and QR codes for signs of phishing. Each result explains the clues it found and suggests a way to verify the request.

[Open the hosted demo](https://cyguard-scanner.streamlit.app/) · [How it works](docs/architecture.md) · [Test results and limitations](docs/evaluation.md) · [Local API](#use-the-local-api)

![CyGuard home page showing the input form and three example checks](docs/images/home.png)

The hosted demo runs separately and may show an earlier version. If it is asleep, choose the wake-up button. Use the sample inputs for a first visit. The screenshots above and below show the version in this repository.

## Try it in a minute

1. Run **Account alert** to see a request that creates urgency and names a brand whose domain does not match the link.
2. Compare it with **Meeting update**. Notice which signals changed.
3. Open **See the technical details** to explore the links, score components and model explanations. Download a short summary to keep the result without the submitted content.

![Example assessment with a score, reasons and recommended actions](docs/images/result.png)

**This is an educational prototype.** Its classifiers use generated demo data. A low score can miss a scam, and a high score can flag a genuine message. The number describes the strength of the available signals. It is not a calibrated probability of fraud.

## Run locally

Use Python 3.12. From the repository root create a virtual environment and activate it with the command for your system.

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS or Linux
source .venv/bin/activate
```

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The first check builds missing demo models in a clean checkout. The repository contains training code and demo data instead of serialized Python objects. Run the commands below to train explicitly and test the code.

```bash
python -m training.train_all
python -m pytest -q
python -m simulator.simulate --all --offline
```

| Input | What happens |
|---|---|
| Message | Checks up to 5,000 characters and extracts links. |
| Link | Examines a web address up to 2,048 characters without visiting it. |
| Email | Parses the subject, body and HTML link targets from a .eml file up to 2 MB. Attachments are excluded. |
| QR code | Decodes PNG, JPEG or WebP images up to 5 MB with OpenCV. It never follows the decoded link. |

The detailed assessment uses one link. It scores up to five distinct candidates and normally selects the highest-scoring one. A separately supplied URL takes priority.

## Privacy and controls

- Hosted checks send input to the app server. Do not submit passwords, one-time codes, payment details or confidential messages.
- The web app and API skip external registration checks by default. Opting in sends the selected hostname to RDAP services. The local scanner does not visit the address.
- Editing a field clears the previous result. **Clear** also resets the input. The full technical JSON can include submitted text, links and decoded content. Keep it private.
- Use only model files you trained or trust. If a model cannot load, the app identifies its rule-based fallback.

## Use the local API

Train the models first. Start FastAPI on your own machine with `python -m uvicorn api.main:app --host 127.0.0.1 --port 8000`. Visit [the local API docs](http://127.0.0.1:8000/docs) and try POST /analyze with this example.

```json
{
  "text": "The meeting has moved to 3 pm tomorrow.",
  "source_type": "TEXT",
  "metadata": {"skip_domain_intelligence": true}
}
```

GET /health reports whether each model loaded. The optional [browser extension](extension/) sends the current tab URL to the local API when clicked. For a container build, run `docker build -t cyguard .` and `docker run --rm -p 127.0.0.1:8000:8000 cyguard`. For the UI, use `docker run --rm -e CYGUARD_SERVICE=ui -p 127.0.0.1:8501:8501 cyguard`.

## Implementation

The [pipeline](src/pipeline/engine.py) combines TF-IDF and a linear SVM, a random forest for URLs, and explicit checks for urgency, brand mismatches and hidden characters. The [training code](training/) and [tests](tests/) cover both learned and rule-based paths. The UI uses Streamlit and Plotly.

For practical advice on handling unexpected requests, see the [FTC guide to avoiding scams](https://consumer.ftc.gov/articles/how-avoid-scam).
