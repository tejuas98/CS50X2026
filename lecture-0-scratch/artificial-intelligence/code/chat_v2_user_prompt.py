"""
CS50x 2026 — Lecture 0: Artificial Intelligence chapter
Version 2: dynamic prompt.

Now the human types the question at runtime; we store it in a variable
and send it to the model as the input.

Run:
    pip install openai
    export OPENAI_API_KEY="sk-..."   # your OpenAI API key
    python chat_v2_user_prompt.py
"""

from openai import OpenAI

client = OpenAI()

# Ask the human for a question and store their answer in the variable `prompt`.
prompt = input("What's your question? ")

# Send that prompt to the model instead of a hardcoded question.
response = client.responses.create(
    model="gpt-5",
    input=prompt,
)

print(response.output_text)
