from dotenv import load_dotenv
import os
import requests
import sys

load_dotenv()
api_key = os.getenv("Groq")

if not api_key:
    print("Error: Groq API key not found in environment variable 'Groq'. Please add it to your .env file (Groq = \"<your_key>\") and reload the environment.")
    sys.exit(1)

url = "https://api.groq.ai/v1/responses"
payload = {"model": "grok-1.0", "input": "What is the capital of India"}

try:
    resp = requests.post(url, headers={"Authorization": f"Bearer {api_key}"}, json=payload, timeout=10)
    resp.raise_for_status()
except requests.exceptions.ConnectionError as e:
    print("Network error: failed to connect to Groq API host. This often means DNS or network connectivity issues.")
    print("Detail:", e)
    # Optional local mock fallback when GROQ_MOCK=1 (useful for development without network)
    if os.getenv("GROQ_MOCK") == "1":
        print("GROQ_MOCK=1 detected — using local mock response for development.")
        data = {"mock": True, "answer": "New Delhi"}
    else:
        print("Suggestions: check your internet connection, DNS settings, VPN/proxy, or firewall. Try: 'nslookup api.groq.ai' or 'ping api.groq.ai'.")
        sys.exit(1)
except requests.exceptions.Timeout:
    print("Request timed out. Try increasing timeout or check your network connectivity.")
    sys.exit(1)
except requests.exceptions.HTTPError as e:
    print("HTTP error:", e)
    try:
        print("Response body:", resp.text)
    except Exception:
        pass
    sys.exit(1)
except Exception as e:
    print("Unexpected error:", e)
    sys.exit(1)

# If we already have a mock 'data' (from fallback), skip parsing resp
if 'resp' in locals():
    try:
        data = resp.json()
    except ValueError:
        print("Failed to parse JSON response. Raw response:")
        print(resp.text)
        sys.exit(1)

print("Response:", data)
if 'resp' in locals():
    print(resp.json())