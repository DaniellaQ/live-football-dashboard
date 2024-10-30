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

# Set up API information
API_KEY = '4bf3614fb5mshac1a05581c1c013p11519ejsn9366778a1daf'
BASE_URL = 'https://api-football-v1.p.rapidapi.com/v2/fixtures/live'

headers = {'x-rapidapi-host': "api-football-v1.p.rapidapi.com",
           'x-rapidapi-key': API_KEY
           }

# Testing
response = requests.get(BASE_URL, headers=headers)
# print(response)

# Checking if successful
if response.status_code == 200:

    # Parse JSON response
    data = response.json()
    #Process further
else:
    print("Failed to retrieve data. Status code:",
response.status_code)



#######
# # Function to fetch live data
# def fetch_live_data():
#     # Make a GET request to the API
#     response = requests.get(BASE_URL, headers=headers)
#
#     # Check if the request was successful
#     if response.status_code == 200:
#         # Parse the JSON response
#         data = response.json()
#         matches = data.get("response", [])
#
#         # Check if there are any live matches
#         if not matches:
#             print("No live matches at the moment.")
#         else:
#         # Process each match
#           for match in matches:
#             print("Match ID:", match.get("fixture_id"))
#             print("Teams:", match.get("teams"))
#             print("Score:", match.get("score"))
#             print("Statistics:", match.get("statistics"))
#             print("-" * 40)
#     else:
#         print("Error fetching data:", response.status_code)
#
#
# # Test the function
# fetch_live_data()