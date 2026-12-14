# Twelve lab modules — original rebuild curriculum

Reference is a worked example; student rebuild starts from empty folder. Instructor demonstrates and explains each command, student repeats, verifies and independently modifies it. Each module earns pass only with evidence, explanation and a reproducible result. Suggested rubric: execution 30, understanding 25, troubleshooting 20, tests 15, documentation 10; 90/100 plus critical cost/security/integrity gates. No automatic credit for the reference.

| Module | Core tools | Hands-on result / gate | Scope |
|---|---|---|---|
| 1 Fundamentals | VS Code, Git, Python, AWS CLI | Explain cloud/shared responsibility; verify tool versions and account eligibility | Local; AWS identity optional |
| 2 Networking | Linux shell, ipaddress, VPC, CIDR | Design non-overlapping subnets; explain routes, NAT, ACL and security groups | Local design, live VPC optional |
| 3 Compute | Python, Lambda, EC2 | Run Python handler logic; contrast EC2/Linux/SSH and serverless | Local, AWS optional |
| 4 Storage | S3, EBS, EFS | Produce JSONL artifact; explain bucket encryption, private access and storage choices | Local + AWS template |
| 5 Databases | SQLite, SQL, DynamoDB, RDS | Build source/target, count distinct IDs, explain SQL vs NoSQL | Local + AWS template |
| 6 Migration | Python, Boto3, DMS concepts | Reconcile 10,000 synthetic rows and all five hashes | Local tested; AWS optional |
| 7 Security | IAM, MFA, KMS concepts | Review scope of access, no credentials, block public S3 | Template review; AWS optional |
| 8 IaC | SAM, YAML, CloudFormation, Terraform concepts | Explain each resource, validate template, review change set | AWS CLI validation pending |
| 9 DevOps | Docker, Git, GitHub Actions | Run tests in local container, inspect CI workflow | Docker/remote CI pending |
| 10 Observability | CloudWatch, structured logs | Identify injected failure and trace successful retry | Local tested; AWS logs optional |
| 11 Resilience/FinOps | Transactions, rollback, AWS Budgets concepts | Demonstrate rollback, compare hashes, cleanup plan | Local tested; AWS cost verification pending |
| 12 Portfolio | HTML, CSS, JS, Markdown | Export evidence, explain architecture, rebuild one wave unaided | Browser demo + independent assessment |

Stretch labs (separate, not implemented): EKS/Kubernetes, ECS, Terraform provisioning, Ansible, GitLab/Jenkins, API Gateway auth, RDS, DMS, Direct Connect, multi-region failover, WAF, GuardDuty, Prometheus/Grafana, SQS/EventBridge. Do not imply all these tools are deployed or mastered. Teach by local exercises or approved AWS labs, not uncontrolled provisioning.

Habits: check identity and region, estimate cost, use synthetic data, plan changes, commit small changes, verify actual outputs, inject a safe failure, recover, document decisions, clean resources, never store credentials. Maintain learning-log.md in the learner's own repo with date, command, explanation, outcome, error/solution and next checkpoint.
