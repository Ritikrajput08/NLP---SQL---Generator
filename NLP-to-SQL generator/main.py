import google.generativeai as genai
import csv
import os
from dotenv import load_dotenv

# Load environment variables
dotenv_path = ".env"
load_dotenv(dotenv_path)
API_KEY = os.getenv("API_KEY")

# Configure Gemini API
genai.configure(api_key=API_KEY)

# Load CSV data into a list
def load_csv_data(file_path):
    data = []
    with open(file_path, "r") as file:
        csv_reader = csv.reader(file)
        for row in csv_reader:
            data.append(row)
    return data

data = load_csv_data("data.csv")
# print("Data:", data)

# Initialize model
model = genai.GenerativeModel("gemini-2.0-flash")

# Loop for user queries
while True:
    text = input("Enter the text: ")
    if text.lower() in ["exit", "quit", "q"]:
        print("Exiting...")
        break

    response = model.generate_content(
        f"{data} this is my data. Give the SQL query according to {text}. "
        f"Then the tabular output. Give only the SQL query and table."
    )
    print(response.text)
