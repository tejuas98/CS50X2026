# Lecture 0 — Artificial Intelligence chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter starts at **2:24**

## Where this chapter sits

The **Artificial Intelligence** chapter of Lecture 0 runs from **2:24 to 14:12**. It has three parts:

1. **Framing** — why AI is "the elephant in the room," how it changes programming, and why fundamentals still matter.
2. **A live demo** — building a working chatbot in ~10 lines of Python on top of OpenAI's API.
3. **The virtual rubber duck** — CS50.ai as an AI tutor, plus the course's AI policy.

After 14:12 the next chapter, **Computer Science**, begins — it sets up representing information with zeros and ones (binary, ASCII, colors, images, video, audio), followed by algorithms and Scratch.

### Chapter timeline (approximate)

| Time | What happens |
|---|---|
| 2:24 | AI framing: the elephant in the room |
| 4:44 | Opens VS Code and the terminal |
| 5:41 | Writes `chat.py` version 1 (hardcoded question) |
| 7:59 | Runs it — gets an answer about CS50 |
| 8:13 | Version 2: `input()` makes the prompt dynamic |
| 9:33 | Experiments: "in one word, what is CS50?" → "Course" |
| 10:27 | Version 3: introduces the **system prompt** |
| 11:43 | "Pretend you're a cat" → answer ends in "meow" |
| 12:30 | Rubber-duck debugging discussion |
| 13:13 | CS50.ai virtual duck + course AI policy |
| 14:12 | Chapter ends — the "Computer Science" chapter begins |

---

## 1. Framing: AI is the elephant in the room

- AI is providing **new advancements and excitement** across computer science and the wider world — and it will keep changing programming.
- What AI lets you do:
  - ask the computer to help **solve a problem**;
  - **find bugs** and mistakes in your code;
  - increasingly, **tell it what features to add** to your software.
- Why this matters: humans have always been the **bottleneck** — there are only so many hours in a day and so many people on a team, but always more bugs to fix and features to build.
- But **fundamentals still matter**. CS50 "has never been about teaching you how to program" — that's a side effect. The goal is to teach you **how to think**: take input, produce correct output, and master tools. You'll learn Scratch, C, Python, SQL, HTML/CSS/JS — and, more importantly, how to teach yourself new things.
- You stay **"in the driver's seat"** — the driver, the pilot, an **empowered creator**. AI should not remove the need to learn fundamentals; knowing them lets you use AI to create new opportunities for yourself and those you serve.

Analogies used in the lecture:

| Analogy | Point |
|---|---|
| **Calculators** | They exist, but knowing addition and subtraction is still valuable. |
| **Calculus** | After learning the sixth way to take a derivative, you get the *idea* — then you can lean on a copilot for the mechanical part. |

---

## 2. The live demo: building your own chatbot

### Setup

- **VS Code** — an **IDE** (integrated development environment): a text editor used in industry to write and run code. Like Notepad/TextEdit, but for code (no bold/underline).
- **Terminal** — the window at the bottom of VS Code where you type commands, e.g. `python chat.py`.
- **Python** — the language used for the demo; files end in `.py`.

The demo file is `chat.py`; the code lives at the top of the window and is run from the terminal at the bottom.

### Version 1 — hardcoded chatbot

```python
from openai import OpenAI

client = OpenAI()

response = client.responses.create(
    model="gpt-5",
    input="in one sentence, what is CS50?",
)

print(response.output_text)
```

What each piece does:

| Line | Meaning |
|---|---|
| `from openai import OpenAI` | Imports code someone else wrote so our program can talk to OpenAI. |
| `client = OpenAI()` | Creates a **client**: our program's connection to the service. |
| `client.responses.create(...)` | Sends a request to the API. `input` is the question; `model` picks the statistical model. |
| `model="gpt-5"` | The model powering the AI ("the latest and greatest version at least as of today"). |
| `print(response.output_text)` | Prints the model's answer in the terminal. |

Run it with `python chat.py`. The answer came back as a solid CS50 description (problem solving, algorithms, data structures, C, Python, SQL).

**Limitation:** the program is **hardcoded** — permanently configured to answer that one question.

### Version 2 — dynamic user prompt

The human should be able to ask anything, so the program asks for input:

```python
from openai import OpenAI

client = OpenAI()

prompt = input("What's your question? ")

response = client.responses.create(
    model="gpt-5",
    input=prompt,
)

print(response.output_text)
```

- `input()` asks the human for text and **returns** whatever they type.
- `prompt = ...` stores that answer in a **variable** (named storage, like x/y/z in math).
- The `input` argument to the API is now whatever the human typed.

Results from the lecture:

| Question | Answer |
|---|---|
| "in one sentence, what is CS50?" | A similar CS50 description as before |
| "in one word, what is CS50?" | **"Course"** |
| "in one word, which is better, Harvard or Stanford?" | **"Depends."** (the AI didn't fully obey — a fun moment) |

### Version 3 — system prompt

The human keeps typing "in one sentence," "in one word"… Instead, give the AI **standing instructions**:

```python
from openai import OpenAI

client = OpenAI()

system_prompt = "limit your answer to one sentence"
user_prompt = input("What's your question? ")

response = client.responses.create(
    model="gpt-5",
    input=user_prompt,
    instructions=system_prompt,
)

print(response.output_text)
```

- **User prompt** = what the human asks.
- **System prompt** = instructions that shape *how* the AI behaves, so the human doesn't have to repeat them every time.

Result: "what is CS50?" → *"Harvard University's flagship introductory computer science course."*

### Bonus — personality

Change the system prompt to:

```python
system_prompt = "pretend you're a cat"
```

Ask "what is CS50?" again, and the answer is the normal description ending in **"meow."** — the model follows behavioral instructions.

> The official lecture notes combine the two demos into a single system prompt — `"Limit your answer to one sentence. Pretend you're a cat."` — while the lecture demonstrated them one at a time.

### Why this demo matters

- In **~10 lines of code**, you get a working chatbot — not all of which you understand yet, and that's the point of the course.
- It uses the same primitives CS50 teaches (functions, variables, inputs/outputs) at a **higher level of abstraction**.
- Code is an implementation of an **algorithm** — step-by-step instructions — and AI services are just another layer of abstraction you can build on (like compilers were).

---

## 3. Vocabulary introduced along the way

| Term | Meaning |
|---|---|
| **VS Code** | An **IDE** (integrated development environment) for writing and running code — industry-standard, largely free/open source. |
| **IDE** | Integrated development environment: an editor plus tools to run and debug code. |
| **Terminal** | Window where you type commands like `python chat.py`. |
| **Python / `.py`** | The programming language and its file extension. |
| **API** (application programming interface) | Features/functionality a company exposes so your own code can use them. |
| **Import / library** | Pulling in code someone else already wrote. |
| **Client** | An object representing your program's connection to a service. |
| **Model** | The statistical engine doing the work (here, `gpt-5`). |
| **Prompt** | The input/question you send to the AI. |
| **System prompt** | Standing instructions that shape the AI's behavior. |
| **User prompt** | The question actually typed by the human. |
| **Variable** | A named place to store a value (`prompt`, `user_prompt`, `system_prompt`). |
| **`input()`** | Asks the human for text and returns it. |
| **`print()`** | Displays output in the terminal. |
| **Hardcoded** | Fixed in the source code; not dynamic. |
| **Return value** | A value the code receives back from a function (the human may never see it). |
| **Side effect** | Something visible/audible that happens as a result (e.g., a speech bubble). |
| **CS50 Duck** | CS50's own AI tutor at cs50.ai — the only AI tool permitted in the course. |

---

## 4. The virtual rubber duck (CS50.ai)

### Rubber-duck debugging

A real programming tradition: keep a rubber duck (or any inanimate object) on your desk. When you're stuck on a bug and no human is available, **explain the problem out loud to the duck**. Verbalizing your confusion and organizing your thoughts often triggers the "light bulb" moment where you hear your own mistake — and solve it yourself.

### CS50's virtual duck

- CS50 gives you a **virtual duck**, built into the course tooling.
- URLs: **cs50.ai** and **cs50.dev**.
- It's designed to behave like a **good human tutor**: it knows CS, and it **leads you toward the solution without spoiling it** — much like a human tutor would.

### Course policy on AI

- CS50's [**Academic Honesty Policy**](https://cs50.harvard.edu/x/syllabus/#academic-honesty) prohibits the use of **any AI tool besides the CS50 Duck** — that means ChatGPT, Claude, Gemini, and similar tools are **not allowed**.
- The **CS50 Duck** is allowed and encouraged — alongside humans: the instructor, TAs, and classmates.

---

## 5. Key takeaways

1. AI is a **power tool and another abstraction layer** — you stand on the shoulders of others, but you must know how to assemble the building blocks.
2. **Fundamentals still matter**: you stay the pilot; AI is the copilot.
3. A chatbot is just **a program calling an API** — input goes in, model processes it, text comes out.
4. **Prompts have layers**: the user prompt (what is asked) and the system prompt (how to behave).
5. AI changes the economics of programming, but not the need to think clearly and solve problems well — which is exactly what CS50 is about.

---

## 6. Run the code yourself

```bash
pip install -r ../../../requirements.txt   # or: pip install openai
export OPENAI_API_KEY="sk-..."            # your OpenAI API key
python code/chat_v1_hardcoded.py
```

> **Important (from CS50):** the `chat.py` demo was "only done for illustrative purposes." CS50 intentionally excludes it from the course's source code because it "requires substantial environment configuration," and the course page says: "You should not attempt to run this code yourself!" The versions in this repo are a reconstruction for study; running them is optional and requires your own OpenAI API key and environment setup.

> Note: the code calls OpenAI's API, which requires an API key and a funded account. The demo from the lecture used `gpt-5`; you can change the `model` string to any model available to you.

## Files

| File | Description |
|---|---|
| [`code/chat_v1_hardcoded.py`](code/chat_v1_hardcoded.py) | One fixed question |
| [`code/chat_v2_user_prompt.py`](code/chat_v2_user_prompt.py) | The human types the question |
| [`code/chat_v3_system_prompt.py`](code/chat_v3_system_prompt.py) | Adds a system prompt |
| [`code/chat_v4_cat_personality.py`](code/chat_v4_cat_personality.py) | "Pretend you're a cat" |

---

*Cross-checked against CS50's official Lecture 0 notes: <https://cs50.harvard.edu/x/notes/0/>.*
