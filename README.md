# Cloud Security Incident Response Runbook with Automated Alerting

A college assignment demonstrating a cloud security incident response workflow for a simulated AWS environment. It includes a response runbook, an AWS CloudFormation monitoring template, an SNS alert topic, a Lambda alert handler, two safe remediation playbooks, and manual intervention guidance.

> **Safety and cost note:** This is an educational starter project. Review all resources and costs before deploying to AWS. The CloudFormation template creates a deliberately vulnerable *simulated* S3 bucket configuration for demonstration. Do not upload real or sensitive data. The Lambda playbooks are designed to report findings and demonstrate guarded remediation logic; they do not automatically delete data or change production permissions.

## Project structure

```text
Cloud_Security_Incident_Response_Runbook/
├── README.md
├── runbook/
│   └── incident_response_runbook.md
├── cloudformation/
│   └── security_monitoring_stack.yaml
├── lambda/
│   ├── alert_handler.py
│   └── remediation_playbooks.py
├── docs/
│   ├── manual_intervention_guidelines.md
│   └── architecture.md
├── tests/
│   └── test_playbooks.py
└── requirements.txt
```

## Scenario

A simulated AWS S3 bucket is found to have an unsafe public-access configuration, or an unusual API activity alert is raised. The response team uses CloudWatch, EventBridge, SNS and Lambda to receive alerts, investigate the event, and apply controlled response steps.

## Main components

- **Amazon S3:** simulated resource being monitored.
- **Amazon CloudWatch:** receives and displays monitoring information.
- **Amazon EventBridge:** routes matching security events.
- **Amazon SNS:** sends alert notifications to subscribed responders.
- **AWS Lambda:** processes alerts and invokes safe playbook logic.
- **AWS CloudFormation:** provisions the demonstration stack as infrastructure as code.

## Requirements

- Python 3.10 or later
- AWS account and AWS CLI only if you choose to deploy the template
- `pytest` to run the local tests

Install test dependency:

```bash
pip install -r requirements.txt
```

Run local tests:

```bash
pytest -q
```

## AWS deployment (optional)

1. Sign in to the AWS Console and open CloudFormation.
2. Create a stack using `cloudformation/security_monitoring_stack.yaml`.
3. Review every resource and permission shown by CloudFormation before creating the stack.
4. After deployment, open the SNS topic and subscribe an email address you control.
5. Confirm the subscription from your email.
6. Review CloudWatch and EventBridge resources created by the stack.
7. For a classroom demonstration, publish a sample notification to the SNS topic. Do not generate real suspicious traffic or test against systems you do not own.

The Lambda source in `lambda/` is a teaching reference. To connect it to a deployed Lambda, package and configure it according to the AWS Lambda console instructions, then review its execution role and environment variables. Do not grant broad administrator permissions.

## Incident response workflow

1. **Detection:** receive an EventBridge/CloudWatch alert.
2. **Analysis:** validate the event, identify the affected resource, and assess impact.
3. **Containment:** restrict exposure using approved, reversible controls.
4. **Eradication:** remove the underlying misconfiguration or compromised access path.
5. **Recovery:** restore approved service settings and verify normal operation.
6. **Lessons learned:** document the timeline and preventive actions.

See `runbook/incident_response_runbook.md` for the full procedure.

## Important limitations

This project is a simulation and learning reference, not a production security product. The CloudFormation stack is intentionally minimal. A real environment needs organization-specific logging, least-privilege IAM, encryption, retention policies, change approval, incident ownership, and tested backups.
