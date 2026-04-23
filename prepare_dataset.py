import pandas as pd
from feature_extractor import extract_features

# Load phishing dataset
phishing = pd.read_csv("phishing-domains.csv")
phishing.columns = ['url']  # ensure correct column
phishing['label'] = 1

# Load legit dataset
legit = pd.read_csv("legit_urls.csv")

# Ensure correct columns
legit.columns = ['url', 'label']
legit['label'] = legit['label'].astype(int)
# Combine datasets
data = pd.concat([phishing, legit], ignore_index=True)

X = []
y = []

# Extract features
for url, label in zip(data['url'], data['label']):
    try:
        features = extract_features(url)
        X.append(features)
        y.append(label)
    except:
        continue

# Create dataframe
df = pd.DataFrame(X, columns=[
    "url_length",
    "dot_count",
    "hyphen_count",
    "digit_count",
    "subdomain_count",
    "entropy",
    "has_ip"
])

df['label'] = y

# Save processed dataset
df.to_csv("processed_data.csv", index=False)

print("Label counts:")
print(df['label'].value_counts())
print("✅ Dataset processed successfully!")