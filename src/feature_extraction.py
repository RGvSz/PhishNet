import re
import pandas as pd

def extract_features(url):
    features = {}
    features['url_length'] = len(url)
    features['num_digits'] = sum(c.isdigit() for c in url)
    features['num_special'] = len(re.findall(r'[\W_]', url))
    features['has_https'] = int(url.lower().startswith('https://'))
    u = re.sub(r'^https?://', '', url, flags=re.I)
    domain = u.split('/')[0].split(':')[0]
    parts = domain.split('.')
    sd = max(0, len(parts) - 2)
    features['num_subdomains'] = sd
    if len(parts) >= 2:
        main = parts[-2]
    else:
        main = parts[0]
    features['domain_length'] = len(main)
    features['contains_ip'] = int(bool(re.match(r'^\d+\.\d+\.\d+\.\d+$', domain)))
    return pd.DataFrame([features])
