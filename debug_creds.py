import json
from google.oauth2 import service_account

KEY_FILE = "google_credentials.json"

try:
    with open(KEY_FILE, 'r') as f:
        data = json.load(f)
    
    print("JSON loaded successfully.")
    
    # Try to clean the private key
    private_key = data.get("private_key", "")
    print(f"Original Private Key length: {len(private_key)}")
    
    # Attempt to load credentials
    creds = service_account.Credentials.from_service_account_info(data)
    print("Credentials object created properly.")
    
    # If successful, try creating a dummy signature to verify key validity (optional but good)
    # But usually just creating the object parses the key.
    
except Exception as e:
    print(f"Error loading credentials: {e}")
    if "Invalid base64-encoded string" in str(e):
        print("Attempting to fix private key formatting...")
        # Common fix: ensure headers are correct and newlines are strict \n
        pkey = data["private_key"]
        # sometimes copy paste adds spaces
        pkey = pkey.replace("PRIVATE KEY----- ", "PRIVATE KEY-----\n")
        pkey = pkey.replace(" -----END", "\n-----END")
        pkey = pkey.replace(" ", "") # hazardous if spaces are in headers, but let's be careful
        
        # Better: Reconstruct it
        # The user's input might have had spaces mixed in the base64 block
