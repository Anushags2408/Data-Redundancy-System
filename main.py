import pandas as pd
import requests
from database import create_table, insert_record, fetch_all_records
from redundancy_checker import is_duplicate

# API endpoint (our cloud server)
API_URL = "http://127.0.0.1:5000/upload"


# Step 1: Read new CSV data and clean duplicates
def process_new_data(file_path):
    df = pd.read_csv(file_path)

    for index, row in df.iterrows():
        name = row["name"]
        email = row["email"]
        phone = row["phone"]

        if not is_duplicate(name, email, phone):
            insert_record(name, email, phone)
        else:
            print(f"❌ Skipped duplicate: {name}")


# Step 2: Upload clean database to API
def upload_to_api(records):
    print("\n🌐 Uploading Clean Data To Cloud API...\n")

    for name, email, phone in records:
        data = {
            "name": name,
            "email": email,
            "phone": phone
        }

        response = requests.post(API_URL, json=data)
        print("🌐 Uploaded:", response.json())


# Main program execution
if __name__ == "__main__":
    # Create database table
    create_table()

    # Process new CSV file
    process_new_data("data/sample_new_data.csv")

    # Fetch clean records from database
    print("\n📌 Final Clean Database:")
    records = fetch_all_records()

    for r in records:
        print(r)

    # Upload clean records to API
    upload_to_api(records)