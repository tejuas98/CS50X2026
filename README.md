# CS50X 2026 — Notes & Code

Notes, summaries, and demo code from **CS50x 2026** (Harvard University's introduction to computer science), organized by lecture.

## Lectures

### Lecture 0 — Scratch

- [Artificial Intelligence chapter — notes + vocabulary](lecture-0-scratch/artificial-intelligence/README.md)
- Demo code: [chatbot versions 1–4](lecture-0-scratch/artificial-intelligence/code/)
  - `chat_v1_hardcoded.py` — one fixed question
  - `chat_v2_user_prompt.py` — the human types the question
  - `chat_v3_system_prompt.py` — standing instructions ("limit your answer to one sentence")
  - `chat_v4_cat_personality.py` — "pretend you're a cat"

## Run the chatbot demo

```bash
pip install -r requirements.txt
export OPENAI_API_KEY="sk-..."   # your OpenAI API key
python lecture-0-scratch/artificial-intelligence/code/chat_v3_system_prompt.py
```

## Repo structure

```
.
├── README.md
├── requirements.txt
└── lecture-0-scratch/
    └── artificial-intelligence/
        ├── README.md
        └── code/
            ├── chat_v1_hardcoded.py
            ├── chat_v2_user_prompt.py
            ├── chat_v3_system_prompt.py
            └── chat_v4_cat_personality.py
```
