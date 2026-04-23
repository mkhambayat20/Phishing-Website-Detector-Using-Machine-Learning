import requests

API_KEY = "AIzaSyDRaRIcINNTVNN0l3uG2YyIyx12pBfpQp8"

def check_google_safe_browsing(url):
    endpoint = f"https://safebrowsing.googleapis.com/v4/threatMatches:find?key={API_KEY}"

    payload = {
        "client": {
            "clientId": "phishing-detector",
            "clientVersion": "1.0"
        },
        "threatInfo": {
            "threatTypes": [
                "MALWARE",
                "SOCIAL_ENGINEERING",
                "UNWANTED_SOFTWARE"
            ],
            "platformTypes": ["ANY_PLATFORM"],
            "threatEntryTypes": ["URL"],
            "threatEntries": [
                {"url": url}
            ]
        }
    }

    try:
        response = requests.post(endpoint, json=payload)

        if response.status_code == 200:
            data = response.json()

            if "matches" in data:
                return True  # Threat detected
            else:
                return False  # Safe
        else:
            return None

    except:
        return None