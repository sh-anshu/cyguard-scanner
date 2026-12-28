# Portfolio release

- Added separate email and QR inputs, file-size guidance, clear controls and a short download without submitted content.
- Changed the default domain lookup setting for the UI, API, CLI and optional extension. The external lookup is opt-in.
- Removed generated models and runtime logs from version control. Clean checkouts can train the demo classifiers during first use.
- Corrected the text attribution baseline and clarified when technical explanations are unavailable.
- Added link-limit notices and distinguished an explicitly supplied URL from a link extracted from a message.
- Made the container health check follow the selected UI or API service.
- Replaced three assertions that always passed with checks that can fail. Added tests for lookup consent, attribution, input handling and page rendering.

See [evaluation](evaluation.md) for results and constraints.
