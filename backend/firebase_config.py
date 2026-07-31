import firebase_admin
from firebase_admin import credentials, firestore, auth

# Load Firebase credentials
cred = credentials.Certificate("serviceAccountKey.json")

# Initialize Firebase app (only once)
if not firebase_admin._apps:
    firebase_admin.initialize_app(cred)

# Firestore database
db = firestore.client()