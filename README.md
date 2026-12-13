# CS50X 2026 — Notes & Code

Notes, summaries, and demo code from **CS50x 2026** (Harvard University's introduction to computer science), organized by lecture.

Chapters are written to be read on their own: intuition first, worked examples, common confusions, check-yourself questions with hidden answers, vocabulary, and key takeaways.

## Visuals

Every chapter embeds a static **SVG diagram** and an **animated GIF** from its own `visuals/` folder; the Summing Up recap adds a single lecture-wide diagram. The files are committed to the repo, so the notes render on GitHub with no JavaScript, build step, or separate website.

## Lectures

### Lecture 0 — Scratch

Chapter notes:

> All substantive chapters are covered below. The first two chapter markers — **Introduction** (0:00) and **This is CS50** (2:03) — are the opening and course-introduction segments; technical notes begin with **Artificial Intelligence** at 2:24.

- [Artificial Intelligence (2:24)](lecture-0-scratch/artificial-intelligence/README.md) — AI framing, live chatbot demo, vocabulary, CS50.ai
  - Demo code: [chat_v1 … chat_v4](lecture-0-scratch/artificial-intelligence/code/)
- [Computer Science (14:12)](lecture-0-scratch/computer-science/README.md) — what CS is, computational thinking, input → black box → output, representation
- [Unary (15:36)](lecture-0-scratch/unary/README.md) — base-1 counting, fingers, why it's limiting
- [Binary (16:06)](lecture-0-scratch/binary/README.md) — slow walkthrough: fingers, light bulbs, bits, bytes, overflow
- [ASCII (29:46)](lecture-0-scratch/ascii/README.md) — mapping letters to numbers, `A` = 65, "HI!" and "BOW", [full 128-code table](lecture-0-scratch/ascii/ascii-table.md)
- [Unicode (40:52)](lecture-0-scratch/unicode/README.md) — all languages and emoji, code points, why the same emoji looks different
- [Color (44:57)](lecture-0-scratch/color/README.md) — RGB, pixels, 24-bit color, hex, why images are big
- [Representation (50:17)](lecture-0-scratch/representation/README.md) — video as frames, music as numbers, file formats, context
- [Algorithms (55:23)](lecture-0-scratch/algorithms/README.md) — phone-book search, linear vs binary, big-O
- [Pseudocode (1:04:45)](lecture-0-scratch/pseudocode/README.md) — phone-book steps, functions, conditionals, booleans, loops, compilers
- [Scratch (1:14:09)](lecture-0-scratch/scratch/README.md) — MIT's visual language, IDE, sprites, stage coordinates, block categories
- [Hello, World (1:18:15)](lecture-0-scratch/scratch/hello-world/README.md) — green flag, `say`, arguments, side effects
- [Hello, You (1:21:21)](lecture-0-scratch/scratch/hello-you/README.md) — `ask`/`answer`, variables, `join`, return values, text-to-speech
- [Meow (1:30:20)](lecture-0-scratch/scratch/meow/README.md) — sounds, loops, refactoring, why copy-paste is bad design
- [Abstractions (1:33:51)](lecture-0-scratch/scratch/abstractions/README.md) — custom blocks, parameters, interface vs implementation
- [Conditionals (1:37:55)](lecture-0-scratch/scratch/conditionals/README.md) — `forever`, `if`, boolean expressions, petting the cat
- [Oscartime (1:40:05)](lecture-0-scratch/scratch/oscartime/README.md) — costumes, falling trash, collision, custom blocks, score variable
- [Ivy's Hardest Game (1:51:59)](lecture-0-scratch/scratch/ivys-hardest-game/README.md) — keyboard polling, one-pixel wall collision, autonomous bouncers, homing enemies, speed tuning
- [Summing Up (recap)](lecture-0-scratch/summary/README.md) — the official end-of-lecture recap, chapter index, and key terms

### Lecture 0 chapter map

Timestamps from the video's chapter metadata:

| Chapter | Start |
|---|---|
| Introduction | 0:00 |
| This is CS50 | 2:03 |
| Artificial Intelligence | 2:24 |
| Computer Science | 14:12 |
| Unary | 15:36 |
| Binary | 16:06 |
| ASCII | 29:46 |
| Unicode | 40:52 |
| Color | 44:57 |
| Representation | 50:17 |
| Algorithms | 55:23 |
| Pseudocode | 1:04:45 |
| Scratch | 1:14:09 |
| Hello, World | 1:18:15 |
| Hello, You | 1:21:21 |
| Meow | 1:30:20 |
| Abstractions | 1:33:51 |
| Conditionals | 1:37:55 |
| Oscartime | 1:40:05 |
| Ivy's Hardest Game | 1:51:59 |

## Official notes coverage

Every section of CS50's official Lecture 0 notes is represented in the repo:

| Official notes section | Covered in |
|---|---|
| Welcome! | [Artificial Intelligence §1](lecture-0-scratch/artificial-intelligence/README.md#1-framing-ai-is-the-elephant-in-the-room) |
| Visual Studio Code and chat.py | [Artificial Intelligence §2](lecture-0-scratch/artificial-intelligence/README.md#2-the-live-demo-building-your-own-chatbot) + [code](lecture-0-scratch/artificial-intelligence/code/) |
| Computer Science and Problem Solving | [Computer Science](lecture-0-scratch/computer-science/README.md), [Unary](lecture-0-scratch/unary/README.md), [Binary](lecture-0-scratch/binary/README.md) |
| ASCII | [ASCII](lecture-0-scratch/ascii/README.md) + [full 128-code table](lecture-0-scratch/ascii/ascii-table.md) |
| Unicode | [Unicode](lecture-0-scratch/unicode/README.md) |
| RGB | [Color](lecture-0-scratch/color/README.md) + [Representation](lecture-0-scratch/representation/README.md) |
| Algorithms | [Algorithms](lecture-0-scratch/algorithms/README.md) |
| Pseudocode | [Pseudocode](lecture-0-scratch/pseudocode/README.md) |
| What's Ahead | [Pseudocode §3](lecture-0-scratch/pseudocode/README.md#3-from-zeros-and-ones-to-hello-world) |
| Scratch | [Scratch](lecture-0-scratch/scratch/README.md) |
| Hello World | [Hello, World](lecture-0-scratch/scratch/hello-world/README.md) |
| Hello, You | [Hello, You](lecture-0-scratch/scratch/hello-you/README.md) |
| Meow, Loops, and Abstraction | [Meow](lecture-0-scratch/scratch/meow/README.md) + [Abstractions](lecture-0-scratch/scratch/abstractions/README.md) |
| Conditionals | [Conditionals](lecture-0-scratch/scratch/conditionals/README.md) |
| Oscartime | [Oscartime](lecture-0-scratch/scratch/oscartime/README.md) |
| Ivy's Hardest Game | [Ivy's Hardest Game](lecture-0-scratch/scratch/ivys-hardest-game/README.md) |
| Summing Up | [Summing Up](lecture-0-scratch/summary/README.md) |

## Run the chatbot demo

> CS50 describes the lecture's `chat.py` as illustrative only and says not to attempt to run it; the versions here are a study reconstruction. See the [AI chapter notes](lecture-0-scratch/artificial-intelligence/README.md#8-run-the-code-yourself).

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
    ├── artificial-intelligence/   # notes + code/ + visuals/
    ├── computer-science/          # notes + visuals/
    ├── unary/                     # notes + visuals/
    ├── binary/                    # notes + visuals/
    ├── ascii/                     # notes + 128-code table + visuals/
    ├── unicode/                   # notes + visuals/
    ├── color/                     # notes + visuals/
    ├── representation/            # notes + visuals/
    ├── algorithms/                # notes + visuals/
    ├── pseudocode/                # notes + code/ + visuals/
    ├── scratch/                   # hub + visuals/
    │   ├── hello-world/           # notes + code/ + visuals/
    │   ├── hello-you/             # notes + code/ + visuals/
    │   ├── meow/                  # notes + code/ + visuals/
    │   ├── abstractions/          # notes + code/ + visuals/
    │   ├── conditionals/          # notes + code/ + visuals/
    │   ├── oscartime/             # notes + code/ + visuals/
    │   └── ivys-hardest-game/     # notes + code/ + visuals/
    └── summary/                   # recap + visuals/
```

## Sources

- [CS50x 2026 Lecture 0 video](https://youtu.be/UuIEbpQms8o)
- [Official Lecture 0 notes](https://cs50.harvard.edu/x/notes/0/)
- [Week 0 course page](https://cs50.harvard.edu/x/2026/weeks/0/)
