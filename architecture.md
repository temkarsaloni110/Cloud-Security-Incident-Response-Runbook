# Solution Architecture

## Logical flow

```text
AWS API activity / S3 configuration event
                 |
                 v
          Amazon EventBridge
                 |
                 v
             Amazon SNS
                 |
                 v
        Email notification to responder

CloudWatch: monitoring, logs and operational visibility
AWS Lambda: alert formatting and playbook selection
CloudFormation: repeatable infrastructure deployment
```

## Component responsibilities

| Component | Responsibility |
|---|---|
| S3 | Example cloud resource whose configuration is monitored |
| EventBridge | Matches selected S3 API events |
| SNS | Delivers an alert to the subscribed responder |
| Lambda | Formats event details and can dispatch a reviewed playbook |
| CloudWatch | Provides logs and monitoring visibility |
| CloudFormation | Defines the stack as code |

## Design principles

- Human approval for potentially disruptive remediation.
- Least-privilege access.
- No real customer data in the demo.
- Evidence preservation before containment where feasible.
- Repeatable infrastructure through CloudFormation.
