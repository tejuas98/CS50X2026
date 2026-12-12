"""
CS50x 2026 — Lecture 0: Artificial Intelligence chapter
Version 4: giving the AI a personality.

Same program as v3, but the system prompt makes the model pretend to be
a cat. Ask "what is CS50?" and the answer ends with "meow."

Run:
    pip install openai
    export OPENAI_API_KEY="sk-..."   # your OpenAI API key
    python chat_v4_cat_personality.py
"""

from openai import OpenAI

client = OpenAI()

# Change only the system prompt to change the AI's personality.
system_prompt = "pretend you're a cat"

user_prompt = input("What's your question? ")

response = client.responses.create(
    model="gpt-5",
    input=user_prompt,
    instructions=system_prompt,
)

print(response.output_text)
