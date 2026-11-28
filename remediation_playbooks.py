"""Two guarded, educational remediation playbooks.

These functions produce recommended actions for an operator. They do not
change AWS resources. A human must review and approve any real remediation.
"""


def public_bucket_exposure_playbook(finding):
    """Return a containment checklist for a possible public S3 bucket."""
    bucket_name = finding.get("resource_name", "unknown-bucket")
    return {
        "playbook": "public_bucket_exposure",
        "resource": bucket_name,
        "status": "requires_human_approval",
        "actions": [
            "Validate the finding and confirm the bucket owner.",
            "Check whether the bucket contains non-public information.",
            "Preserve relevant audit evidence.",
            "Ask an authorized administrator to review S3 Block Public Access and bucket policy.",
            "Verify access is restricted and record the change.",
        ],
    }


def excessive_permissions_playbook(finding):
    """Return a least-privilege review checklist for an IAM finding."""
    identity = finding.get("resource_name", "unknown-identity")
    return {
        "playbook": "excessive_permissions",
        "resource": identity,
        "status": "requires_human_approval",
        "actions": [
            "Confirm the identity owner and business purpose.",
            "Review recent activity and attached permissions.",
            "Identify permissions that are not required for the role.",
            "Have an authorized reviewer approve a least-privilege policy change.",
            "Test required workflows and document the result.",
        ],
    }


def dispatch_playbook(finding):
    """Choose a playbook based on a normalized finding type."""
    finding_type = (finding or {}).get("type", "").lower()
    if finding_type == "public_bucket":
        return public_bucket_exposure_playbook(finding)
    if finding_type == "excessive_permissions":
        return excessive_permissions_playbook(finding)
    return {
        "playbook": "manual_review",
        "status": "no_automatic_playbook",
        "actions": ["Classify the finding and follow the incident response runbook."],
    }
