# docscan - starter repository

A small document-detection API. The model is a stub: it holds memory and takes
time like a real model, but needs no GPU and no downloads.

| Path | Used in |
|---|---|
| app/ | Task 1 |
| jenkins/Jenkinsfile | Task 2 |
| k8s/ | Task 3 |
| nginx/ | Task 4 |
| terraform/ | Task 5 |

## Application settings
| Variable | Default | Meaning |
|---|---|---|
| MODEL_NAME | none (required) | Name of the loaded model |
| MODEL_LOAD_MB | 150 | Memory the model holds. Do not change |
| INFERENCE_SECONDS | 8 | Time one detection takes. Do not change |
| RELEASE_ID | unset | Your release id, shown by /version |

Endpoints: GET /health, GET /ready, GET /version, GET /metrics, POST /detect (form field "file").
The app listens on port 8734.

Run `git init` and commit these files unchanged before you start.
