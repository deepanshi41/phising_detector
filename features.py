from urllib.parse import urlparse
import re

def extract_features(url):
    features = {}
    parsed = urlparse(url)
    features['having_IP_Address'] = 1 if re.match(r'\d+\.\d+\.\d+\.\d+', parsed.netloc) else -1
    features['URL_Length'] = 1 if len(url) > 54 else 0
    features['Shortining_Service'] = 1 if 'bit.ly' in url else -1
    features['having_At_Symbol'] = 1 if '@' in url else -1
    features['double_slash_redirecting'] = 1 if '//' in url[7:] else -1
    features['Prefix_Suffix'] = 1 if '-' in parsed.netloc else -1
    features['having_Sub_Domain'] = 1 if len(parsed.netloc.split('.')) > 2 else -1
    features['SSLfinal_State'] = 1 if parsed.scheme == 'https' else -1
    # Add remaining 22 features as 0 or simplified (match dataset)
    for i in range(22):
        features[f'feature_{i}'] = 0  # Placeholder; video may show full extraction
    return list(features.values())