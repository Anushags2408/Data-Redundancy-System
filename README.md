# Cloud Data Redundancy Removal System

## 📌 Project Description
This project detects and removes duplicate data before storing it in a cloud database.

The system:
- Identifies duplicate records using fuzzy matching
- Validates new data against existing database
- Prevents duplicate entries
- Stores only unique data in SQLite database

## ⚙️ Technologies Used
- Python
- Pandas
- FuzzyWuzzy (String Matching)
- SQLite Database

## 🚀 How to Run
1. Install requirements
   pip install -r requirements.txt

2. Run the program
   python main.py

## 🎯 Output
The system checks new records and:
- Adds unique data
- Rejects duplicate data
- Maintains clean database

## 👩‍💻 Author
Anusha