import joblib
import pandas as pd
from feature_extractor import extract_features
import os
import sys
from safe_browsing import check_google_safe_browsing

# Fix for EXE path
def resource_path(filename):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, filename)

# Load model
model = joblib.load(resource_path("phishing_model.pkl"))

feature_names = [
    "url_length",
    "dot_count",
    "hyphen_count",
    "digit_count",
    "subdomain_count",
    "entropy",
    "has_ip"
]

def predict_url(url):
    features = extract_features(url)

    feature_names = [
        "url_length",
        "dot_count",
        "hyphen_count",
        "digit_count",
        "subdomain_count",
        "entropy",
        "has_ip"
    ]

    df = pd.DataFrame([features], columns=feature_names)

    prediction = model.predict(df)[0]
    result = "Phishing" if prediction == 1 else "Legitimate"

    # ===== REPORT =====
    report = []

    # ===== GOOGLE SAFE BROWSING CHECK =====
    api_result = check_google_safe_browsing(url)

    if api_result is True:
        result = "Phishing"
        report.append("🔴 Flagged by Google Safe Browsing (real-world threat database)")
    elif api_result is False:
        report.append("🟢 Not found in Google Safe Browsing blacklist")
    else:
        report.append("⚠ Could not verify with Google Safe Browsing")

    # ===== FEATURE ANALYSIS =====
    report.append("🔴 Long URL increases phishing risk"
                  if features[0] > 75 else "🟢 URL length is normal")

    report.append("🔴 Too many dots indicate subdomain abuse"
                  if features[1] > 3 else "🟢 Dot usage is normal")

    report.append("🔴 Multiple hyphens suggest suspicious domain"
                  if features[2] > 2 else "🟢 Domain naming looks clean")

    report.append("🔴 Many digits indicate possible fake domain"
                  if features[3] > 4 else "🟢 Digit usage is normal")

    report.append("🔴 Too many subdomains → phishing pattern"
                  if features[4] > 2 else "🟢 Subdomain structure is normal")

    report.append("🔴 High randomness (entropy) → suspicious"
                  if features[5] > 4.0 else "🟢 URL structure is predictable")

    report.append("🔴 IP address used → HIGH RISK"
                  if features[6] == 1 else "🟢 Proper domain used")

    # ===== SUMMARY =====
    if result == "Phishing":
        summary = "⚠ This URL is classified as phishing based on ML + real-world threat intelligence."
    else:
        summary = "✔ This URL appears legitimate based on ML and threat intelligence checks."

    return result, report, summary