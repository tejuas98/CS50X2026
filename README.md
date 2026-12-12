# CS50X 2026 — Notes & Code

Notes, summaries, and demo code from **CS50x 2026** (Harvard University's introduction to computer science), organized by lecture.

## Lectures

### Lecture 0 — Scratch

Chapter notes:

> All substantive chapters are covered below. The first two chapter markers — **Introduction** (0:00) and **This is CS50** (2:03) — are the opening and course-introduction segments; technical notes begin with **Artificial Intelligence** at 2:24.

- [Artificial Intelligence (2:24)](lecture-0-scratch/artificial-intelligence/README.md) — AI framing, live chatbot demo, vocabulary, CS50.ai
  - Demo code: [chat_v1 … chat_v4](lecture-0-scratch/artificial-intelligence/code/)
- [Computer Science (14:12)](lecture-0-scratch/computer-science/README.md) — what CS is, computational thinking, input → black box → output, representation
- [Unary (15:36)](lecture-0-scratch/unary/README.md) — base-1 counting, fingers, why it's limiting
- [Binary (16:06)](lecture-0-scratch/binary/README.md) — bits, bytes, transistors, counting to 255
- [ASCII (29:46)](lecture-0-scratch/ascii/README.md) — mapping letters to numbers, `A` = 65, "HI!" and "BOW"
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
- [Ivy's Hardest Game (1:51:59)](lecture-0-scratch/scratch/ivys-hardest-game/README.md) — keyboard movement, wall collision, Yale, MIT, homing enemies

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

## Run the chatbot demo

> CS50 describes the lecture's `chat.py` as illustrative only and says not to attempt to run it; the versions here are a study reconstruction. See the [AI chapter notes](lecture-0-scratch/artificial-intelligence/README.md#6-run-the-code-yourself).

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
    ├── artificial-intelligence/
    │   ├── README.md
    │   └── code/
    │       ├── chat_v1_hardcoded.py
    │       ├── chat_v2_user_prompt.py
    │       ├── chat_v3_system_prompt.py
    │       └── chat_v4_cat_personality.py
    ├── computer-science/
    │   └── README.md
    ├── unary/
    │   └── README.md
    ├── binary/
    │   └── README.md
    ├── ascii/
    │   └── README.md
    ├── unicode/
    │   └── README.md
    ├── color/
    │   └── README.md
    ├── representation/
    │   └── README.md
    ├── algorithms/
    │   └── README.md
    ├── pseudocode/
    │   ├── README.md
    │   └── code/
    │       └── phonebook_pseudocode.txt
    └── scratch/
        ├── README.md
        ├── hello-world/
        │   ├── README.md
        │   └── code/
        │       └── hello_world.txt
        ├── hello-you/
        │   ├── README.md
        │   └── code/
        │       └── hello_you.txt
        ├── meow/
        │   ├── README.md
        │   └── code/
        │       └── meow_loop.txt
        ├── abstractions/
        │   ├── README.md
        │   └── code/
        │       └── meow_custom_block.txt
        ├── conditionals/
        │   ├── README.md
        │   └── code/
        │       └── pet_cat.txt
        ├── oscartime/
        │   ├── README.md
        │   └── code/
        │       └── oscartime_scripts.txt
        └── ivys-hardest-game/
            ├── README.md
            └── code/
                └── ivys_scripts.txt
```

## Sources

- [CS50x 2026 Lecture 0 video](https://youtu.be/UuIEbpQms8o)
- [Official Lecture 0 notes](https://cs50.harvard.edu/x/notes/0/)
- [Week 0 course page](https://cs50.harvard.edu/x/2026/weeks/0/)
