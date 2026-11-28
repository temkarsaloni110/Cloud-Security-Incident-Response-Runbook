# Cloud Security Incident Response Runbook

## 1. Purpose and scope

This runbook defines a repeatable response process for a simulated AWS cloud security incident. The primary example is an S3 bucket exposure alert. It also covers unusual API activity alerts. It is intended for a classroom demonstration and must be adapted before use in a real organization.

## 2. Roles

| Role | Responsibility |
|---|---|
| Incident coordinator | Owns the incident, assigns tasks and records decisions |
| Cloud administrator | Checks AWS resources and applies approved configuration changes |
| Security analyst | Validates alerts, investigates evidence and assesses impact |
| Service owner | Confirms business impact and approves recovery |
| Communications contact | Shares approved status updates |

For a small demonstration, one student may perform multiple roles, while recording which role is being performed.

## 3. Incident severity

| Severity | Example | Response priority |
|---|---|---|
| Critical | Confirmed unauthorized access to sensitive production data | Immediate escalation under organizational policy |
| High | Public exposure of a bucket containing non-public information | Urgent investigation and containment |
| Medium | Unsafe setting detected on a test resource with no sensitive data | Prompt correction and verification |
| Low | Informational alert or expected test event | Record and review |

## 4. Detection

**Objective:** identify a possible security incident quickly.

Sources:
- CloudWatch metrics, logs and alarms
- EventBridge events
- AWS security service findings, when enabled
- SNS email notifications
- Reports from users or administrators

Initial checklist:
1. Record alert ID, date/time (include timezone), source and account/region.
2. Identify the affected resource and event type.
3. Preserve the original alert and relevant logs.
4. Check whether the alert is expected maintenance or an approved test.
5. Open an incident record and assign an incident coordinator.

## 5. Analysis

**Objective:** determine what happened and how serious it is.

1. Verify the event in the AWS Console and relevant logs.
2. Confirm the resource owner, purpose and data classification.
3. Review the resource policy, access settings and recent configuration changes.
4. Establish the earliest known event and current status.
5. Determine whether unauthorized access is confirmed, suspected or not evidenced.
6. Record evidence references; avoid copying secrets or sensitive data into the incident report.
7. Set severity and notify the service owner.

Questions:
- Which resource is affected?
- What changed and when?
- Was access actually used, or is only exposure configured?
- Which users, services or applications may be affected?
- Is there evidence of data access or modification?

## 6. Containment

**Objective:** limit ongoing exposure while preserving evidence.

For a suspected S3 public-exposure incident:
1. Notify the incident coordinator and resource owner.
2. Obtain approval according to the organization's emergency change process.
3. Apply the least disruptive approved control, such as enabling the appropriate S3 Block Public Access settings or removing an unintended public policy.
4. Preserve relevant CloudTrail and access-log evidence before changing settings when feasible.
5. Verify the resource is no longer publicly accessible using approved administrative checks.
6. Record the exact change, approver, operator and timestamp.

Do not delete the bucket, objects or logs as a containment shortcut.

For unusual API activity:
1. Validate the identity and event context.
2. Contact the identity owner through a trusted channel.
3. Follow the organization's credential/session revocation process if compromise is suspected.
4. Preserve audit evidence and escalate if privileged access may be involved.

## 7. Eradication

**Objective:** remove the root cause.

1. Identify the configuration, identity or application issue that enabled the incident.
2. Correct the root cause using reviewed infrastructure-as-code or an approved change.
3. Remove unnecessary permissions and apply least privilege.
4. Rotate exposed credentials through the approved secrets-management process, if applicable.
5. Review related resources for the same weakness.
6. Document the fix and obtain peer review for important changes.

## 8. Recovery

**Objective:** restore normal service safely.

1. Confirm the root cause has been addressed.
2. Validate access with the service owner and approved test account.
3. Confirm monitoring and alert delivery are functioning.
4. Restore only the access required for normal business operation.
5. Monitor the resource for recurring alerts.
6. Obtain service-owner confirmation and close the incident when criteria are met.

## 9. Post-incident review

Within the organization's defined review period:
- Build a timeline from alert, investigation and change records.
- Identify what worked and what delayed response.
- Record root cause and impact using verified facts.
- Assign owners and due dates to preventive actions.
- Update monitoring, policies, training and this runbook.
- Store the report according to retention requirements.

## 10. Incident record template

| Field | Value |
|---|---|
| Incident ID | |
| Date/time detected and timezone | |
| Reporter / alert source | |
| AWS account and region | |
| Affected resource | |
| Incident type | |
| Severity | |
| Evidence references | |
| Containment action and approver | |
| Root cause | |
| Recovery validation | |
| Lessons learned / action owner | |
