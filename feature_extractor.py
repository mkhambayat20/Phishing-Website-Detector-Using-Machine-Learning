import re
import tldextract
import math

# Measure randomness of URL
def url_entropy(url):
    prob = [float(url.count(c)) / len(url) for c in set(url)]
    return -sum([p * math.log2(p) for p in prob])

# Check if URL contains IP address
def has_ip(url):
    return 1 if re.search(r'\d+\.\d+\.\d+\.\d+', url) else 0

def extract_features(url):
    features = []

    # 1. URL Length
    features.append(len(url))

    # 2. Number of dots
    features.append(url.count('.'))

    # 3. Number of hyphens
    features.append(url.count('-'))

    # 4. Number of digits
    features.append(sum(c.isdigit() for c in url))

    # 5. Subdomain count
    ext = tldextract.extract(url)
    subdomain = ext.subdomain
    features.append(len(subdomain.split('.')) if subdomain else 0)

    # 6. Entropy
    features.append(url_entropy(url))

    # 7. IP presence
    features.append(has_ip(url))

    return features