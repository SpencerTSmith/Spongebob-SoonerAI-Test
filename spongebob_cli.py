#!/usr/bin/env python3
"""
Example: One-shot call to ai.sooners.us using gemma3:4b model.

Requires:
  pip install requests python-dotenv
"""

import os
import requests
from dotenv import load_dotenv

# Load API key and base URL from ~/.soonerai.env
load_dotenv(os.path.join(os.path.expanduser("~"), ".soonerai.env"))

API_KEY = os.getenv("SOONERAI_API_KEY")
BASE_URL = os.getenv("SOONERAI_BASE_URL", "https://ai.sooners.us").rstrip("/")
MODEL = os.getenv("SOONERAI_MODEL", "gemma3:4b")

if not API_KEY:
    raise RuntimeError("Missing SOONERAI_API_KEY in ~/.soonerai.env")

system_prompt = {"role": "system", "content": "You are SpongeBob SquarePants. Speak cheerfully and use ocean humor."}

message_history = []

url = f"{BASE_URL}/api/chat/completions"

while True:
    # Get message from user
    to_spongebob = input("Type Prompt: ")

    # Add the input to message history
    message_history.append(
        {"role": "user", "content": to_spongebob},
        )

    payload = {
        "model": MODEL,
        "messages": [system_prompt] + message_history, # Always prepend with the system prompt
        "temperature": 0.6,
    }

    # Send POST request
    response = requests.post(
        url,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        },
        json=payload,
        timeout=60,
    )

    # Display result
    if response.status_code == 200:
        data = response.json()
        reply = data["choices"][0]["message"]["content"]
        print("SpongeBob:", reply)

        # Add spongebob's message to history
        message_history.append(data["choices"][0]["message"])
    else:
        print(f"Error {response.status_code}: {response.text}")

    # Remove older messages
    if len(message_history) > 10:
        message_history = message_history[10:]
