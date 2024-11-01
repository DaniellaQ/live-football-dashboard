"""
data_ingestion.py
This script connects to the football API, fetches live match data, and streams it to a Kafka topic.
Author: [Daniella Quinn]
Date: [29/10/2024]
"""

# Install required packages:
# Run the command `pip install -r requirements.txt`.

# Import required libraries
import requests
import json
import os
from datetime import datetime

# Set up API information
API_KEY = '4bf3614fb5mshac1a05581c1c013p11519ejsn9366778a1daf'
BASE_URL = 'https://api-football-v1.p.rapidapi.com/v2/fixtures/live'

headers = {'x-rapidapi-host': "api-football-v1.p.rapidapi.com",
           'x-rapidapi-key': API_KEY
           }

# Function to fetch live data
def fetch_live_data():

    # Make a GET request to the API
    response = requests.get(BASE_URL, headers=headers)
    print(response)

    # Check if the request was successful
    if response.status_code == 200:

        # Parse the JSON response
        data = response.json()
        matches = data.get("response", [])

        # Check if there are any live matches
        if not matches:
            print("No live matches at the moment.")
        else:

        # Process each match
          for match in matches:
            print("Match ID:", match.get("fixture_id"))
            print("Teams:", match.get("teams"))
            print("Score:", match.get("score"))
            print("Statistics:", match.get("statistics"))
            print("-" * 40)

        # Save data to a file
        save_data(data)
    else:
        print("Error fetching data:", response.status_code)

# Function to save data to JSON file
def save_data(data, folder_path="data"):
    if not os.path.exists(folder_path):     # checks if folder path exists
        os.makedirs(folder_path)            # if folder path doesn't exist, create it

    # Generate a unique filename with a timestamp
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    file_name = f"matches_{timestamp}.json"
    file_path = os.path.join(folder_path, file_name)

    with open(file_path, "w") as json_file:
        json.dump(data, json_file)
    print(f"Saved data to {file_path}")

# Main function to fetch and save data
def main():
    data = fetch_live_data()
    if data:
        save_data(data["response"]) #

# Schedule to run at some point(s)
main()