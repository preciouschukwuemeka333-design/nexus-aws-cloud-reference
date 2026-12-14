# Reference verification
- Python unittest: 4/4 passed (normal migration, failure/retry, rerun/unique keys, digest changes), rerun before publication.
- Local migration: 10,000 source, target and matching rows; same source and target SHA-256; injected failure recovered in wave 3. See local-test-evidence.json.
- Reference browser Chromium: normal run, injected failure/recovery, evidence export, reset, local report import and 390px responsive width passed.
- JavaScript syntax and Python cloud handler compilation passed in original reference.
- Render reported static site deployment live; external browser verification not yet complete.
- Not executed: actual AWS provisioning, IAM policy integration, cloud Lambda invocation, SAM validation, live AWS costs, Docker build, remote GitHub CI and production load/security testing. No production readiness certification.
