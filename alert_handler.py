"""Educational Lambda handler for formatting and forwarding incident alerts."""

import json
import os
from datetime import datetime, timezone

import boto3


def build_alert(event):
    """Convert an incoming event into a compact, non-secret alert message."""
    detail = event.get("detail", {}) if isinstance(event, dict) else {}
    return {
        "alert_type": event.get("detail-type", "Unknown event"),
        "source": event.get("source", "unknown"),
        "event_name": detail.get("eventName", "not-provided"),
        "event_source": detail.get("eventSource", "not-provided"),
        "account": event.get("account", "unknown"),
        "region": event.get("region", "unknown"),
        "time": event.get("time") or datetime.now(timezone.utc).isoformat(),
        "severity": "REVIEW",
        "recommended_action": "Validate the event and follow the incident response runbook.",
    }


def lambda_handler(event, context):
    """Publish a summarized alert to the configured SNS topic."""
    topic_arn = os.environ.get("ALERT_TOPIC_ARN")
    if not topic_arn:
        raise ValueError("ALERT_TOPIC_ARN environment variable is required")

    alert = build_alert(event or {})
    sns = boto3.client("sns")
    response = sns.publish(
        TopicArn=topic_arn,
        Subject="Cloud security event requires review",
        Message=json.dumps(alert, indent=2),
    )
    return {"status": "alert_published", "message_id": response.get("MessageId")}
