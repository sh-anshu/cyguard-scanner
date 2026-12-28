# From input to an explanation

The [Streamlit UI](../views/check.py), [FastAPI service](../api/main.py) and [command line](../simulator/simulate.py) share an [analysis engine](../src/pipeline/engine.py).

1. **Read.** Convert .eml content or local QR image bytes to text and links. Reject invalid files. Do not execute embedded content.
2. **Normalize.** Detect zero-width characters, mixed scripts and a limited set of look-alike letters. Keep evidence counts. Extract and deduplicate links.
3. **Score.** A calibrated linear SVM scores TF-IDF text features. A random forest scores URL structure. Additional rules identify pressure cues and mismatches with known brand domains.
4. **Combine.** Weight the available evidence. Optional domain registration age can contribute if the lookup succeeds. Missing signals leave the denominator. The app warns when it uses a fallback.
5. **Explain.** Return reasons, recommended actions, per-link scores, an evidence graph and optional SHAP attributions. The UI offers a short report without the original input or a full private JSON export.

## Interpreting the number

The [configuration](../config/risk_weights.json) assigns 30% to URL structure, 20% to message classification, 20% to brand mismatch, 15% to pressure and 15% to the pressure and URL interaction. This intermediate score contributes 70% to the final score when both domain age and obfuscation are present. Each of those contributes 15%. Missing signals are omitted and remaining weights rescaled.

| Score | API code | UI wording |
|---|---|---|
| 0 through 29 | SAFE | Few warning signs |
| Above 29 through 59 | SUSPICIOUS | Check the sender |
| Above 59 through 100 | CRITICAL | Strong warning signs |

The SAFE code exists for API compatibility. It cannot verify authenticity. A low score still warrants an independent check before acting on an unexpected request.

Text feature contributions describe the first SVM estimator's margin relative to an empty TF-IDF vector. URL contributions describe the forest output against its baseline. Neither plot decomposes the entire risk score. See [evaluation](evaluation.md) for test scope.
