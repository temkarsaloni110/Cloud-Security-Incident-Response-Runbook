from remediation_playbooks import (
    public_bucket_exposure_playbook,
    excessive_permissions_playbook,
    dispatch_playbook,
)


def test_public_bucket_playbook_requires_approval():
    result = public_bucket_exposure_playbook({"resource_name": "demo-bucket"})
    assert result["status"] == "requires_human_approval"
    assert result["resource"] == "demo-bucket"
    assert len(result["actions"]) >= 4


def test_permissions_playbook_requires_approval():
    result = excessive_permissions_playbook({"resource_name": "demo-role"})
    assert result["status"] == "requires_human_approval"
    assert result["resource"] == "demo-role"


def test_dispatch_unknown_type_uses_manual_review():
    result = dispatch_playbook({"type": "unknown"})
    assert result["playbook"] == "manual_review"
