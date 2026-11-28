# Manual Intervention Guidelines

Automation may fail, produce an unclear alert, or be inappropriate for a high-impact change. In those cases, pause automated action and use this controlled process.

## General procedure

1. Acknowledge the alert and record its ID and timestamp.
2. Confirm the AWS account, region, resource and owner.
3. Check whether the activity is approved or part of a planned change.
4. Preserve logs and evidence using approved read-only methods.
5. Contact the incident coordinator and service owner.
6. Agree on a containment action and record approval.
7. Have an authorized administrator perform the change.
8. Verify the result independently.
9. Record actions, timestamps, operator and outcome.
10. Escalate unresolved or high-severity incidents under organizational policy.

## Scenario A: Public bucket exposure

- Do not upload test or sensitive files to the demonstration bucket.
- Confirm the finding and bucket owner.
- Review bucket policy, ACL and account-level/public-access-block settings.
- Obtain approval before changing access.
- Restrict unintended public access using approved settings.
- Verify the intended application still works.
- Record evidence and the change reference.

## Scenario B: Excessive permissions

- Identify the role or user and confirm its owner.
- Review permissions and recent activity.
- Determine the minimum access required for the business task.
- Prepare a policy change for peer review.
- Apply the approved change through the organization's change process.
- Test required workflows and monitor for access-denied errors.

## When to stop automation

Stop and request human review when:
- the affected resource is production-critical;
- the finding is ambiguous or conflicts with known change activity;
- evidence may be lost by an automated action;
- the proposed action could interrupt service or data access;
- the function lacks required permissions or returns an unexpected error.

## Escalation

Escalate to the incident coordinator, cloud platform owner and security lead. If regulated or personal data may be involved, follow the organization's privacy, legal and notification procedures.
