from fuzzywuzzy import fuzz
from database import fetch_all_records

SIMILARITY_THRESHOLD = 85

def is_duplicate(new_name, new_email, new_phone):
    existing_records = fetch_all_records()

    for name, email, phone in existing_records:

        # Exact email match → definite duplicate
        if new_email == email:
            return True

        # Fuzzy name matching → possible false duplicate
        similarity = fuzz.ratio(new_name.lower(), name.lower())
        if similarity > SIMILARITY_THRESHOLD:
            print(f"⚠ Possible similar record found: {name}")
            return True

    return False