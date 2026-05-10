# Prompt user for all data needed.
# - API Key
# - Template
# - Payload Data
# Build payload
# Send and report response
import json
from CyberimpactScheduler.services import *

api_key = ""
success = False

print("===Welcome to CyberImpact Scheduler===")


while not success:
    print("Please enter your API Key (no quotes needed): ")
    api_key = input().strip()
    success = ping()

print(f"Connection Established.")








