import requests
from django.conf import settings


def send_sms_via_textbee(phone_number: str, message: str) -> dict:
    """Submit an SMS request to the TextBee gateway API."""
    api_key = settings.TEXTBEE_API_KEY.strip()
    device_id = settings.TEXTBEE_DEVICE_ID.strip()
    api_url = settings.TEXTBEE_API_URL

    if not api_key:
        return {
            "success": False,
            "error": "SMS service is not configured. Missing API credentials.",
        }

    headers = {
        "x-api-key": api_key,
        "Content-Type": "application/json",
    }
    payload = {
        "recipients": [phone_number],
        "message": message,
    }
    if device_id:
        payload["deviceId"] = device_id

    try:
        response = requests.post(api_url, json=payload, headers=headers, timeout=15)
    except requests.exceptions.Timeout:
        return {
            "success": False,
            "error": "Request timed out while contacting the SMS provider.",
        }
    except requests.exceptions.ConnectionError:
        return {
            "success": False,
            "error": "Network error: unable to reach the SMS provider.",
        }
    except requests.exceptions.RequestException:
        return {
            "success": False,
            "error": "Unexpected network error occurred while sending the SMS.",
        }

    if response.status_code in (200, 201):
        try:
            data = response.json().get("data", {})
        except ValueError:
            data = {}
        batch_id = data.get("smsBatchId", "N/A")
        return {
            "success": True,
            "batch_id": batch_id,
            "status": "Submitted (Pending Carrier Delivery)",
            "detail": (
                f"Message accepted and queued by TextBee (Batch ID: {batch_id}). "
                "Note: API submission succeeded, but final carrier delivery is not yet confirmed."
            ),
        }

    if response.status_code == 401:
        return {
            "success": False,
            "error": "Authentication failed with the SMS provider. Check server configuration.",
        }

    if response.status_code == 400:
        try:
            provider_msg = response.json().get("message", "")
        except ValueError:
            provider_msg = ""
        detail = f" ({provider_msg})" if provider_msg else ""
        return {
            "success": False,
            "error": f"SMS provider rejected the request{detail}. Check the recipient number and device status.",
        }

    if response.status_code == 429:
        return {
            "success": False,
            "error": "SMS provider rate limit reached. Please try again later.",
        }

    return {
        "success": False,
        "error": f"SMS provider returned an unexpected error (HTTP {response.status_code}).",
    }