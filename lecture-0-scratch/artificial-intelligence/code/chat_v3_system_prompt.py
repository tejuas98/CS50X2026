"""
CS50x 2026 — Lecture 0: Artificial Intelligence chapter
Version 3: user prompt + system prompt.

- user_prompt   = what the human asks
- system_prompt = standing instructions for how the AI should behave,
                  so the human no longer has to type "in one sentence"
                  every single time.

Run:
    pip install openai
    export OPENAI_API_KEY="sk-..."   # your OpenAI API key
    python chat_v3_system_prompt.py
"""

from openai import OpenAI

client = OpenAI()

# Standing instructions for the AI.
system_prompt = "limit your answer to one sentence"

# The question from the human.
user_prompt = input("What's your question? ")

# Pass the user's question and the system instructions to the model.
response = client.responses.create(
    model="gpt-5",
    input=user_prompt,
    instructions=system_prompt,
)

print(response.output_text)
