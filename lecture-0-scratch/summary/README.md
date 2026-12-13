# Lecture 0 — Summing Up

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · End of lecture
> Previous: [Ivy's Hardest Game](../scratch/ivys-hardest-game/README.md)

## Overview

This page is the recap that closes Lecture 0. It is not a separate video chapter; it is the official **Summing Up** section of CS50's notes. It ties together the whole lecture: AI, representation, algorithms, pseudocode, abstraction, and Scratch.

> "This was CS50! Welcome aboard! See you next time!" — the lecture's closing

---

## 1. What you learned (official recap)

- While AI can help remove human bottlenecks, learning the **fundamentals** of computer science and the **foundational building blocks** of programming will let you use emerging technologies better and better.
- There are reasonable and unreasonable ways to use AI in this course: the **CS50 Duck** is allowed; other AI tools are prohibited by the **Academic Honesty Policy**.
- **Problem solving** is the essence of computer science.
- Computers understand **numbers, text, images, music, and video** through standardized representations.
- **Pseudocoding** is a fundamental programming skill: write the steps before you write the code.
- **Abstraction** will play a role throughout the course: hide details behind simpler interfaces.
- The basic **building blocks of programming** are functions, conditionals, loops, and variables.
- You can now build a project in **Scratch**.

---

## 2. The whole lecture in one picture

![A ladder of Lecture 0 layers, from 0 and 1 up through numbers, text, color and media, algorithms, pseudocode, and Scratch, beside three recurring ideas: representation, algorithms, and abstraction](visuals/lecture0_ladder.svg)

*Each layer is built on the ones below it. Representation stores the world as numbers; algorithms transform it; abstraction keeps it manageable.*

Every chapter in this lecture is one rung on that ladder. The bottom is a single bit; the top is a Scratch project that moves, keeps score, and reacts to you.

---

## 3. Chapter-by-chapter recap

| Chapter | One-line recap |
|---|---|
| [Artificial Intelligence](../artificial-intelligence/README.md) | AI is a powerful abstraction layer; fundamentals keep you in the driver's seat; use only the CS50 Duck. |
| [Computer Science](../computer-science/README.md) | CS is the study of information and problem solving: input → black box → output. |
| [Unary](../unary/README.md) | Base-1 counting with one symbol; simple, but it does not scale. |
| [Binary](../binary/README.md) | Base-2 counting with 0 and 1; bits, bytes, transistors, and values 0–255. |
| [ASCII](../ascii/README.md) | Maps 128 characters to numbers; `A` = 65, `H` = 72, `I` = 73, `!` = 33. |
| [Unicode](../unicode/README.md) | Extends the character set to the world's languages and emoji; code points vs. rendering. |
| [Color](../color/README.md) | RGB uses three bytes per pixel; images are grids of colored pixels. |
| [Representation](../representation/README.md) | Video is a sequence of images; music can be described with numbers; file formats provide context. |
| [Algorithms](../algorithms/README.md) | Step-by-step problem solving; linear vs. binary search; `O(n)` vs. `O(log n)`. |
| [Pseudocode](../pseudocode/README.md) | Human-readable steps; functions, conditionals, boolean expressions, loops; compilers and abstraction. |
| [Scratch](../scratch/README.md) | MIT's visual language; IDE, sprites, stage, coordinates, block categories. |
| [Hello, World](../scratch/hello-world/README.md) | Green flag event, `say` function, argument, side effect. |
| [Hello, You](../scratch/hello-you/README.md) | `ask`/`answer`, variables, return values, `join`, text-to-speech. |
| [Meow](../scratch/meow/README.md) | Loops replace copy-paste; correct code should also be well designed. |
| [Abstractions](../scratch/abstractions/README.md) | Custom blocks, parameters, interface vs. implementation. |
| [Conditionals](../scratch/conditionals/README.md) | `forever` + `if`; boolean expressions; polling; debugging timing bugs. |
| [Oscartime](../scratch/oscartime/README.md) | Costumes, falling sprites, collision, custom blocks, score variables, incremental development. |
| [Ivy's Hardest Game](../scratch/ivys-hardest-game/README.md) | Keyboard movement, wall collision, autonomous enemies, homing, speed tuning. |

---

## 4. Vocabulary you should now know

| Term | Meaning | Where |
|---|---|---|
| **Bit** | A single 0 or 1. | [Binary](../binary/README.md) |
| **Byte** | 8 bits; 256 possible values (0–255). | [Binary](../binary/README.md) |
| **ASCII** | A 128-character mapping from letters to numbers. | [ASCII](../ascii/README.md) |
| **Unicode** | A standard covering the world's characters and emoji. | [Unicode](../unicode/README.md) |
| **RGB** | Red, green, blue — three bytes per pixel. | [Color](../color/README.md) |
| **Algorithm** | A step-by-step procedure for solving a problem. | [Algorithms](../algorithms/README.md) |
| **Pseudocode** | Human-readable steps for an algorithm. | [Pseudocode](../pseudocode/README.md) |
| **Function** | A named action that performs a piece of work. | [Pseudocode](../pseudocode/README.md) |
| **Conditional** | A choice based on a true/false condition. | [Conditionals](../scratch/conditionals/README.md) |
| **Loop** | Repetition of a set of instructions. | [Meow](../scratch/meow/README.md) |
| **Variable** | A named container for a value. | [Hello, You](../scratch/hello-you/README.md) |
| **Abstraction** | Hiding details behind a simpler interface. | [Abstractions](../scratch/abstractions/README.md) |
| **Compiler** | Translates source code into machine code. | [Pseudocode](../pseudocode/README.md) |

---

## 5. Key takeaways

1. **Computers only have zeros and ones**, but with standards we can represent numbers, text, images, video, and music.
2. **Context is everything**: the same bits can be a number, a letter, or a color.
3. **Algorithms** turn input into output; efficiency matters, not just correctness.
4. **Pseudocode** helps you think before you code and communicate your design.
5. **Abstraction** lets you build on the work of others — from CPU instructions to Scratch blocks to AI APIs.
6. **Functions, conditionals, loops, and variables** are the building blocks of every language you will use.
7. **AI is a tool, not a replacement for fundamentals.** You stay the driver.

---

## 6. Revision card

Every number from Lecture 0 on one screen. No exercises — just what to recall.

### The ladder

```text
1 bit      2 values     0-1
4 bits     16 values    0-15
8 bits     256 values   0-255    = 1 byte
16 bits    65,536       0-65,535
32 bits    ~4.29 billion
```

Two formulas cover all of it:

```text
values = 2^n        largest = 2^n - 1
```

### Place values

| Width | Place values |
|---|---|
| 4-bit | `8 4 2 1` |
| 8-bit | `128 64 32 16 8 4 2 1` |

### Text

| Idea | Value |
|---|---|
| `A` | **65** = `01000001` |
| `a` | **97** (uppercase + **32**) |
| Character `0` | **48** |
| Space | **32** |
| ASCII | **128** codes |
| Unicode | **1,114,112** code points; UTF-8 uses **1–4 bytes** |

### Color and media

| Idea | Value |
|---|---|
| One color | **3 bytes** = 24 bits |
| One channel | **0–255** |
| Possible colors | **16,777,216** |
| Pure red | `255, 0, 0` = `#FF0000` |
| Raw 1080p frame | ~**6.2 MB** |
| 30 fps, raw | ~**186 MB** per second |
| CD audio | **44,100** samples/s, 16-bit, stereo |

### Algorithms and Scratch

| Idea | Value |
|---|---|
| Linear search | `O(n)` |
| Binary search | `O(log n)`, sorted data only |
| 1,000 pages | ~**10** steps |
| 1,000,000 items | ~**20** steps |
| Scratch stage | **480 × 360**; x `-240..240`, y `-180..180` |

### The one sentence

> Everything is bits; standards decide what they mean; algorithms decide what they do.

---

## 7. What's next

- **Week 1 — C**: the same building blocks in a text-based language, plus compilers, memory, and syntax.
- Then arrays, algorithms, memory, data structures, Python, SQL, AI, web, and Flask.

---

*Recap based on the official Lecture 0 notes (<https://cs50.harvard.edu/x/notes/0/>) and the lecture transcript.*
