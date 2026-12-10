# Task 1 – Container Hardening and CVE Remediation

## 1. Image and runtime details

| Item | Original version | Hardened version |
|---|---|---|
| Base image | `python:3.9` | `python:3.15.3-alpine3.25` |
| Python runtime | Python 3.9 (original base tag) | Python 3.15.3 (verified in built image) |
| Alpine release | Not applicable (Debian-based Python image) | Alpine 3.25.0 (verified in built image) |
| Application dependencies | Older pins listed below | Updated pins listed below |
| Runtime user | Root by default | `appuser` (UID 100, group `appgroup`, GID 101) |
| Application port | Gunicorn bound to 8734; Dockerfile exposed 5000 | Gunicorn bound to and Dockerfile exposes 3000 |
| Runtime configuration | Hard-coded `API_TOKEN` in Dockerfile; all files copied into image | Runtime settings supplied through environment; only requirements and `app.py` copied |

Image under assessment: `docscan:TP-7F3K9`  
Release ID tested: `TP-7F3K9`

## 2. Dockerfile comparison

| Original finding / configuration | Severity | Change made | Result / rationale |
|---|---|---|---|
| Floating, older Python 3.9 base image | High | Changed to `python:3.15.3-alpine3.25` | Uses a specific Python and Alpine version, making the base more current and reproducible. |
| Container ran as root by default | High | Created `appgroup` and `appuser`; added `USER appuser` | Verified at runtime as UID 100 / GID 101. |
| `API_TOKEN` hard-coded in Dockerfile | Critical | Removed it from the Dockerfile | No application token is baked into the image configuration. Do not put real secrets in the image or repository; supply required secrets at runtime from a secret store. |
| `COPY . .` copied the entire build context, potentially including `.env` and other local files | High | Replaced with targeted copies of `requirements.txt` and `app.py` | Reduces unnecessary files in the image. `.env` is excluded from version control via `.gitignore`; keep it out of the Docker build context as well. |
| Installed `curl`, `vim`, and `net-tools` in the runtime image | Medium | Removed these packages | Reduces unnecessary runtime utilities and attack surface. |
| No explicit Alpine package upgrade step | Medium | Added `apk update && apk upgrade --no-cache` | Applies available package updates from the configured Alpine 3.25 repositories at build time. |
| No Python/pip runtime optimizations | Low | Added `PYTHONDONTWRITEBYTECODE`, `PYTHONUNBUFFERED`, and `PIP_NO_CACHE_DIR` | Avoids bytecode/cache artifacts and improves log visibility. |
| Dockerfile exposed port 5000 while Gunicorn listened on 8734 | Medium | Aligned the hardened image to port 3000 for this run | The application was tested through host port 3000 mapped to container port 3000. Update any other deployment manifests/proxy configuration to use the same container port. |

## 3. Dependency comparison

| Package | Original pin | Hardened pin | Change |
|---|---:|---:|---|
| Flask | 2.2.2 | 3.1.3 | Upgraded |
| Werkzeug | 2.2.2 | 3.1.9 | Upgraded |
| Gunicorn | 20.1.0 | 23.0.0 | Upgraded |
| Pillow | 9.0.0 | 13.0.0 | Upgraded |
| setuptools | Not pinned in original requirements | 84.1.0 | Pinned in hardened build |

The Dockerfile also upgrades pip and installs the pinned setuptools and wheel before installing application requirements.

## 4. Verification performed

The built image was verified with the following results:

| Check | Observed result |
|---|---|
| Image tag | `docscan:TP-7F3K9` |
| Python version | `3.15.3` |
| Alpine release | `3.25.0` |
| Runtime identity | `uid=100(appuser) gid=101(appgroup)` |
| `/health` | `200`, `{"status":"ok"}` |
| `/ready` | Ready; model `docscan-model` |
| `/version` | Release `TP-7F3K9`, model `docscan-model` |
| `/detect` | `200` for a 100 × 100 PNG test upload |
| Docker image listing | Disk usage `137MB`; content size `35.3MB` |

The application was started with `MODEL_NAME=docscan-model` and `RELEASE_ID=TP-7F3K9`. `MODEL_NAME` is required by the application at startup.

## 5. Vulnerability scan comparison and remaining findings

### Before remediation

The original Trivy baseline report recorded 17,059 vulnerability findings across severities:

| Severity | Baseline count |
|---|---:|
| Critical | 239 |
| High | 2,985 |
| Medium | 9,752 |
| Low | 3,749 |
| Unknown | 334 |

The original Grype output also identified vulnerable versions of the application packages, including Flask 2.2.2, Werkzeug 2.2.2, Gunicorn 20.1.0 and Pillow 9.0.0, along with operating-system and Python runtime packages.

## 6. Evidence files

The assessment evidence should include:

- `scans/before/trivy.txt`
- `scans/before/grype.txt`
- `scans/after/trivy-image-scan.txt`
- `scans/after/trivy-sbom-scan.txt`
- `scans/after/grype-scan.txt`
- `build/before-build.txt`
- `runtime-verification.txt`
- `detect-test.txt`
- `original-Dockerfile.txt`
- `original-requirements.txt`
