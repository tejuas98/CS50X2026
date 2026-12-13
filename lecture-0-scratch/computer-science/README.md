# Lecture 0 — Computer Science chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **14:12 – 15:36**
> Previous: [Artificial Intelligence](../artificial-intelligence/README.md) · Next: [Unary](../unary/README.md) (15:36)

## Overview

This short chapter — about 84 seconds — zooms out from the AI demo and asks the foundational question: **what is computer science?**

The answer is not "the study of computers." It is the study of **information**: how to represent it and how to process it. The mental model for the rest of the course is simple:

> **input → black box → output**

You have a problem (input). You want a solution (output). The work happens in the middle, and that middle is what this course teaches you to build.

![Input box, black box labeled algorithm, and output box](visuals/input_output.svg)

*The black box is not magic. It is a sequence of small steps — an algorithm — plus the code that carries them out.*

---

## 1. What is computer science?

Malan's definition, in three layers:

- **The study of information**
  - How do you **represent** it?
  - How do you **process** it?
- **Computational thinking**
  - The application of ideas from computer science to problems in the real world.
- **Problem solving**
  - "Ultimately, I dare say what computer science really is… it's about problem solving."
  - Computers and programming are "really just tools and methodologies that you can leverage to solve problems."

Important distinction: **computer science ≠ programming**. Programming is something you learn along the way. The course is about learning how to think: take a problem, break it down, design a solution, and express it precisely enough for a computer to execute.

That is why the course starts with Scratch, then moves to C, Python, SQL, and web programming. The languages change. The thinking does not.

---

## 2. The problem-solving model

Computer programming is about taking some **input** and creating some **output** — thus solving a problem. What happens in between is the **black box**, and that is the focus of this course.

| Part | Meaning |
|---|---|
| **Input** | The problem you want to solve — the data you start with. |
| **Black box** | The "secret sauce" that transforms the input into the output — the algorithm and its code. |
| **Output** | The goal — the solution you want to produce. |

The **black box in the middle is the focus of the course**: algorithms, data structures, and the code that implements them.

### Same shape, different problem

| Input | Black box | Output |
|---|---|---|
| A list of attendance | Count the students | 37 |
| A photo | Detect edges | A filtered image |
| A prompt: "What is CS50?" | `gpt-5` | An answer |
| A song | Compress it | A smaller file |

The boxes look the same in every program. Only the middle changes. That is why learning to build the middle is so valuable: the same skill applies to text, images, sound, video, and AI.

![A dot travels from input, through a pulsing black box, to output](visuals/black_box.gif)

*Input goes in, the black box does the work, output comes out. The middle is where the programming happens.*

### Connection to the previous chapter

The `chat.py` demo fits this model exactly:

| Part | In the chatbot demo |
|---|---|
| Input | The prompt the human types, e.g. "what is CS50?" |
| Black box | OpenAI's model (`gpt-5`), reached through the API |
| Output | The answer printed in the terminal |

You did not build the model. You used it. That is abstraction: someone else built the black box, and you connected your input to it.

---

## 3. Representation and standardization

Now that we have the input → output model, we need to agree on **how information is represented**:

- We use all kinds of devices — Macs, PCs, phones — and they must understand the same inputs and outputs.
- So there must be a **standardized** way to represent information.
- The answer: **computers use zeros and ones entirely. That is their entire alphabet.**

Why zeros and ones? Because electricity is either flowing or not. Two states are easy to detect reliably. More states would be harder to build and easier to get wrong. (The [Binary](../binary/README.md) chapter builds this idea from scratch.)

This is the teaser for the next chapters:

| Chapter | Start | What it covers |
|---|---|---|
| Unary | 15:36 | Counting with a single symbol (base 1) |
| Binary | 16:06 | Counting with two symbols (base 2) |
| ASCII | 29:46 | Mapping letters to numbers |
| Unicode | 40:52 | Extending the character set to all languages + emoji |
| Color | 44:57 | RGB: representing colors with three numbers |
| Representation | 50:17 | Images, video, music |

### Why standardization matters

If everyone agrees that a given pattern of zeros and ones means the letter `A`, then:

- a message typed on one device displays correctly on another;
- an image file opens the same way in different programs;
- a song sounds the same on different players.

Standards are agreements — and computer science is full of them.

---

## 4. Common confusions

| Confusion | The fix |
|---|---|
| "Computer science is the study of computers." | It is the study of **information** and **problem solving**. Computers are the tool. |
| "The black box is magic." | It is a sequence of steps you can learn to build. "Black box" just means the user does not see inside. |
| "Programming and computer science are the same." | Programming is a skill used in CS; CS is broader — representation, algorithms, design, and reasoning. |
| "Input and output are always text." | They can be numbers, text, images, sound, video, or sensor data. |
| "Standards are boring details." | Without them, devices could not exchange anything. Standards are what make the modern web work. |

---

## 5. Check yourself

**1.** What is computer science the study of?

<details>
<summary>Answer</summary>

**Information** — how to represent it and how to process it — and, more broadly, **problem solving**.

</details>

**2.** What are the three parts of the problem-solving model?

<details>
<summary>Answer</summary>

**Input → black box → output.**

</details>

**3.** What lives inside the black box?

<details>
<summary>Answer</summary>

The **algorithm** and the code that implements it — the steps that transform input into output.

</details>

**4.** Why do computers use zeros and ones?

<details>
<summary>Answer</summary>

Electricity is reliably either **on** or **off**. Two states are simple and cheap to build, and they can be standardized across devices.

</details>

**5.** Is programming the same as computer science?

<details>
<summary>Answer</summary>

No. Programming is a tool used in computer science. CS is about information, algorithms, and solving problems.

</details>

---

## 6. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Computer science** | The study of information: how to represent it and how to process it. |
| **Information** | Data of any kind — numbers, text, images, sound, video. |
| **Computational thinking** | Applying ideas from computer science to solve problems in the real world. |
| **Problem solving** | Taking an input (a problem) and producing an output (a solution). |
| **Input** | The problem to solve — the data you start with. |
| **Output** | The goal — the solution you want to produce. |
| **Black box** | The middle step that turns input into output; where algorithms live. |
| **Representation** | How information is stored/encoded (e.g., as zeros and ones). |
| **Standardization** | Universal agreement on what patterns mean, so devices can communicate. |
| **Binary** | Base-2 number system using only 0 and 1 — the computer's alphabet. |

---

## 7. Key takeaways

1. **Computer science is the study of information and problem solving** — not just computers.
2. The **black box between input and output** is where algorithms live, and it is the heart of the course.
3. Information must be **represented in an agreed-upon, standardized way**; computers do it with **zeros and ones**.
4. This chapter is the bridge from "what AI lets you build" to "how everything actually works underneath" — which is what the rest of Lecture 0 covers.

## 8. Revision card

A one-screen summary for revision. No exercises — just the method and the facts worth remembering.

### The idea in steps

- Start with the **input**: the problem or the data you are given.
- Put it through the **black box**: the algorithm and the code that carries it out.
- Get the **output**: the solution you wanted.
- Agree on a **standard** for the bits, so every device reads them the same way.

### Rules to remember

| Idea | Value |
|---|---|
| Computer science | The study of information: how to represent it and how to process it |
| Programming | A tool used in computer science, not the whole field |
| Problem-solving model | input -> black box -> output |
| Black box | The algorithm and its code |
| The computer's alphabet | zeros and ones only |
| Why zeros and ones | Electricity is reliably on or off |
| Standards | Agreements about what a pattern of bits means |

### The one sentence

> Input goes in, the black box does the work, output comes out; computer science is learning to build that middle.

## What's next

> CS50's official notes group this chapter together with Unary and Binary under the heading **"Computer Science and Problem Solving."** The video splits that material into separate chapters; this page follows the video's chapter boundaries.

- **[Unary](../unary/README.md)** (15:36) — counting with one symbol, base 1; the lecture's attendance/fingers example.
- **[Binary](../binary/README.md)** (16:06) — counting with zeros and ones, base 2, bits, bytes.
- Then ASCII, Unicode, Color, Representation, Algorithms, Pseudocode, and Scratch.

---

*Notes based on the Lecture 0 transcript and CS50's official lecture notes; chapter timestamps taken from the video's chapter metadata.*
