from feature_extractor import extract_features

url = "http://secure-login-bank123.com"

features = extract_features(url)

print("Features:", features)