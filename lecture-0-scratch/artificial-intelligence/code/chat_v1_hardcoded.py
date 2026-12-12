"""
CS50x 2026 — Lecture 0: Artificial Intelligence chapter
Version 1: hardcoded chatbot.

The program is permanently configured to answer ONE fixed question.

Run:
    pip install openai
    export OPENAI_API_KEY="sk-..."   # your OpenAI API key
    python chat_v1_hardcoded.py
"""

from openai import OpenAI

# A "client" is our program's connection to OpenAI's API.
client = OpenAI()

# Ask the model one fixed question.
response = client.responses.create(
    model="gpt-5",
    input="in one sentence, what is CS50?",
)

# Print the model's answer to the terminal.
print(response.output_text)
