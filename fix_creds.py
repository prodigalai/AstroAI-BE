import json

# The exact key provided by the user in the prompt, with careful formatting.
# I am pasting it as a single string literal with implicit concatenation to avoid editor issues.
PRIVATE_KEY = (
    "-----BEGIN PRIVATE KEY-----\n"
    "MIIEvgIBADANBgkqhkiG9w0BAQEFAASCBKgwggSkAgEAAoIBAQClOR2J285QmEnz\n"
    "uWKwitIqb0cBojiOiCFDbaiArGW8fRoSb9tJCnW+uAa69Tt7fyWgb6IZTKOBF7ar\n"
    "fGUlWZN8sM0qDRtcCq95jUvGOucTlefztn9D9SAIjwQ5D3h5RWZ0fiVOYGTvYlTo\n"
    "HwBnpRT4xyz9cPakb1EdNVJ18GbT9kxPs1IUNobBGCP0dti1mfB1EuZgsjSANA2X\n"
    "/7D3g0TaulCRwTI8Da2Sz4zlXV7m8Se9TGckljqxtok8Rcaaddpu3r6etRKR0UHR\n"
    "KlNP3ynwokwM6DMvZMQtBoxTVu1VHQUf45cFnCxX0UDrYRUakwG5RJTlGEO1XY/e\n"
    "8JWcuhKnAgMBAAECggEAFl7k3nkZ9rSf8rWLpL6vFRrLAPAfe0D4TAJpeb6d6ccA\n"
    "hDWL+dhGOAP/uUmh+6csB4yF5KoJS13UGGT35vY5b30a0lJC/ZPezXTxqQ3poq+9\n"
    "37Q6iA+E/lOq7TToiXb5l9VKpNGNaRIlz+X+roneDI8fStOEOaBu2acSGrDpo1Iy\n"
    "nUuiXO6eBhQL09Aa7c5qTnWysvo5ysN1uOw27yPBEcU+QAz/+fqnmOluvow9jnyX\n"
    "v5e0gEOFLcxnH8S3BQvN475pjXga/p5JhOes9F0eHT5c3vosxBLuzlVtPD/Az2q3\n"
    "meguoPiZJUw2Z2EGVeEUzCx8TtH6eWwtiyK0AaGubQKBgQDZMWpZbKSfY5JOqTez\n"
    "OHB/fFNgVggJfHUikmVZqNr+tiwbewL10YzYcZEvhCgWS+iBzztiU9LY3jM6U98t5\n"
    "wx9BsLzddsjXAjSCUYffBmqQXm1X5Z7sjbp3BkP096rbYS6C/bvDDDt3vIZt00eG\n"
    "VNVpSnc9lvX5togKV99PzPv1lQKBgQDCvo3Cai2Fiz94i6CUoY8uysIPUy9ixBCC\n"
    "9o5kcZvYHz0LN7LjikP0Q9G0ttzVyQIWUaAeEDJ7RCI/aqpQBYSHEhsXWp87suM9\n"
    "KdRIO1/mk1yMBjGrbRDo4C+6hWdn0d+fCZiZ94ZZ7ynFaqfwv+ahH6xHjwm+YQU9\n"
    "ibbszLygSwKBgBjNZ9OmcHYzLLYG5PFzOMCE5Ngv7I1oDq+dQx0F+4WZ5sLxR7FO\n"
    "0xMS8QdV2aUbIzGWYW1BNL3LOpwQYBAblCowQKEZu32yJsTrApUZannqDpqHAksJ\n"
    "NE37TS9gSQacZm9XAmYXs4LM6J0KD5TrgyNu+YbzAkvt6EMmHb5DLlKxAoGBAJ2E\n"
    "ZcM4AKQA0pDdV0CBQQAXDko4/Z4EelqDtP73iZeRBN4a6j3zqy1a4bcrJYpiMKb+\n"
    "1OUcMsjTfmQPEbzyCZT7ByCnsx4lfnoNaGAYbmRhEz1LEUfYSxIhq1lR6CbocdkA\n"
    "eQcoV+pMcVv1/erUPWZb6QxkXPw5G3T//A6jN3rrAoGBAJ6G8oJ+EPDDcBql3scC\n"
    "rZ/2WxameydkjPmmQ9Jh3hag4JyMyxpcQ0f5J61zcjeVfc7LflIgQQJSd4l18k9V\n"
    "ukDvWwSIaNy2tcb0s9qMu/YGdzfQ8tZCy5jNi024Y7pqm8/CR2ATHDKfEkdbVBZc\n"
    "UJ0LwTLimnJRF/w1ml8gz9se\n"
    "-----END PRIVATE KEY-----\n"
)

data = {
  "type": "service_account",
  "project_id": "gen-lang-client-0940394499",
  "private_key_id": "dc5a7dc0b7db065b7d39d34d6163d7399a3b2b41",
  "private_key": PRIVATE_KEY,
  "client_email": "astorai@gen-lang-client-0940394499.iam.gserviceaccount.com",
  "client_id": "110305329773027401150",
  "auth_uri": "https://accounts.google.com/o/oauth2/auth",
  "token_uri": "https://oauth2.googleapis.com/token",
  "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
  "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/astorai%40gen-lang-client-0940394499.iam.gserviceaccount.com",
  "universe_domain": "googleapis.com"
}

with open("google_credentials.json", "w") as f:
    json.dump(data, f, indent=2)

print("Regenerated google_credentials.json with clean key structure.")
