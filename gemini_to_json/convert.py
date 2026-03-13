import json

def save_json(data, filename):
    """Save a Python dictionary as a JSON file."""
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)
    print(f"✅ JSON saved to {filename}")

def clean_text(text):
    """Simple text cleanup: remove extra spaces, lower case, etc."""
    return text.strip().lower()
