import requests
from django.conf import settings


def send_sms(phone, message):

    url = "https://www.fast2sms.com/dev/bulkV2"

    headers = {
        "authorization": settings.FAST2SMS_API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "route": "q",
        "message": message,
        "language": "english",
        "flash": 0,
        "numbers": phone
    }

    response = requests.post(url, json=payload, headers=headers)

    return response.json()