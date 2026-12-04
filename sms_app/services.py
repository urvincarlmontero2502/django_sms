import os
from dataclasses import dataclass
import requests


@dataclass
class SMSResult:
    success: bool
    status_label: str
    detail: str
    sid: str = ""


def send_sms_via_provider(to_phone: str, body: str) -> SMSResult:
    api_key = os.getenv("TEXTBEE_API_KEY", "").strip()
    device_id = os.getenv("TEXTBEE_DEVICE_ID", "").strip()

    if not api_key:
        return SMSResult(
            success=False,
            status_label="Configuration Error",
            detail="TEXTBEE_API_KEY is not configured in the environment.",
        )

    url = "https://api.textbee.dev/api/v1/gateway/send-sms"
    headers = {
        "x-api-key": api_key,
        "Content-Type": "application/json",
    }
    payload = {
        "recipients": [to_phone],
        "message": body,
    }
    if device_id:
        payload["deviceId"] = device_id

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=15)
        data = response.json() if response.content else {}

        if response.status_code in (200, 201):
            inner = data.get("data", {}) if isinstance(data.get("data"), dict) else {}
            batch_id = str(inner.get("smsBatchId") or inner.get("_id") or "")
            return SMSResult(
                success=True,
                status_label="Submitted to Gateway",
                detail=(
                    f"Queued on TextBee gateway (Batch ID: {batch_id or 'N/A'}). "
                    "Gateway acceptance means queued for the Android SIM, not confirmed carrier delivery."
                ),
                sid=batch_id,
            )

        error_msg = data.get("message") or f"HTTP {response.status_code}"
        return SMSResult(
            success=False,
            status_label="Provider Rejected",
            detail=f"TextBee rejected the request: {error_msg}",
        )
    except requests.RequestException:
        return SMSResult(
            success=False,
            status_label="Connection Error",
            detail="Could not reach the TextBee API. Check your internet connection.",
        )