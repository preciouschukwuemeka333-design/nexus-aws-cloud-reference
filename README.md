# NEXUS Global Enterprise — AWS migration reference

Reference edition, separate from the learner's future independent build. 10,000 fictional customer records. No real customer data, credentials, paid resources, or claims of live AWS deployment.

## Start here (no installation)
Open `web/index.html` in any modern browser. Run migration, inject failure, reset or export evidence. This is an in-memory browser demonstration, not a connection to AWS. Import `docs/local-test-evidence.json` to display the actual Python run report.

## Actual local migration (Python 3.11+)
```sh
python -m unittest discover -s tests -v
python migration.py --inject-failure
```
On Windows, `py` can replace `python`. Generated `output/` contains the source and target SQLite databases, JSON Lines export and reconciliation report. This intentionally resets its own synthetic tables. Never point it at a real database.

## Optional cloud lab — not deployed or verified
Read `docs/AWS-LAB.md` before running anything. AWS charges can apply; no cloud deployment is required to run the reference. The SAM template creates a private S3 bucket, DynamoDB table, a restricted-concurrency Lambda function and log group. Invoke privately via IAM, not a public endpoint. The cloud code is not integration tested. Production rollout needs security review, operational controls, load testing and a business-specific migration strategy.

## Optional Docker
`docker build -t nexus-cloud-lab .` then `docker run --rm nexus-cloud-lab` (local image download requires network). Docker not tested in the authoring environment.

## GitHub and Render
This public reference is separate from the student's future original build. Render publishes only web/. No automatic AWS deployment. To run locally, clone this repository and follow the instructions above. See docs/LEARNING-PATH.md, docs/AWS-LAB.md and docs/QA.md. The public site is a browser simulation, not live AWS infrastructure.
