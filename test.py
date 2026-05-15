import urllib.request
import json
import os

api_key = "AIzaSyAcF5_xG92LqCNBPT0hIgiG74vXegFU3a4"
url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"

try:
    req = urllib.request.Request(url)
    with urllib.request.urlopen(req) as response:
        data = json.loads(response.read().decode())
        models = [m['name'] for m in data.get('models', []) if 'generateContent' in m.get('supportedGenerationMethods', [])]
        print("Available Models for generateContent:")
        for m in models:
            print("- " + m)
except Exception as e:
    print(f"Error: {e}")
