# Lecture 0 — Computer Science chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **14:12 – 15:36**
> Previous: [Artificial Intelligence](../artificial-intelligence/README.md) · Next: [Unary](../unary/README.md) (15:36)

## Overview

This short chapter (about 84 seconds) zooms out from the AI demo and asks the foundational question: **what is computer science?**

It gives the mental model the rest of the course is built on:

1. Computer science is the study of **information** — how to represent it and how to process it.
2. **Computational thinking** is applying ideas from computer science to problems in the real world.
3. Computer science is really about **problem solving**; computers and programming are just tools and methodologies.
4. Problem solving = **input → black box → output**.
5. To work with devices, we need a **standardized representation** of information — and computers use **zeros and ones**.

There is no code in this chapter — it is the conceptual foundation for everything that follows.

---

## 1. What is computer science?

Malan's definition, in three layers:

- **The study of information**
  - How do you **represent** it?
  - How do you **process** it?
- **Computational thinking**
  - The application of ideas from computer science to problems generally in the real world.
- **Problem solving**
  - "Ultimately, I dare say what computer science really is… it's about problem solving."
  - Even though we use computers — and learn to program along the way — "these are really just tools and methodologies that you can leverage to solve problems."

Important distinction: **computer science ≠ programming**. Programming is something you learn along the way; the course is about learning how to think.

---

## 2. The problem-solving model

As the official notes put it: computer programming is about taking some **input** and creating some **output** — thus solving a problem. What happens in between is the **black box**, and that is the focus of this course.

A problem can be distilled into a simple picture:

```mermaid
flowchart LR
    in["input<br/>(the problem)"] --> box["???<br/>(the black box)"]
    box --> out["output<br/>(the solution)"]
```

| Part | Meaning |
|---|---|
| **Input** | The problem you want to solve — the data you start with. |
| **Black box** | The "secret sauce" that transforms the input into the output — the algorithm and its code. |
| **Output** | The goal — the solution you want to produce. |

The **black box in the middle is the focus of the course**: algorithms, data structures, and the code that implements them.

### Connection to the previous chapter

The `chat.py` demo fits this model exactly:

| Part | In the chatbot demo |
|---|---|
| Input | The prompt the human types, e.g. "what is CS50?" |
| Black box | OpenAI's model (`gpt-5`), reached through the API |
| Output | The answer printed in the terminal |

---

## 3. Representation and standardization

Now that we have the input → output model, we need to agree on **how information is represented**:

- We use all kinds of devices — Macs, PCs, phones — and they must understand the same inputs and outputs.
- So there must be a **standardized** way to represent information. Is it English? Is it something else?
- The answer: **computers use zeros and ones entirely. That is their entire alphabet.**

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

## 4. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Computer science** | The study of information: how to represent it and how to process it. |
| **Information** | Data of any kind — numbers, text, images, sound, video. |
| **Computational thinking** | Applying ideas from computer science to solve problems in the real world. |
| **Problem solving** | Taking an input (a problem) and producing an output (a solution). |
| **Input** | The problem to solve — the data you start with. |
| **Output** | The goal — the solution you want to produce. |
| **Black box** | The middle step that turns input into output; the "secret sauce" — where algorithms live. |
| **Representation** | How information is stored/encoded (e.g., as zeros and ones). |
| **Standardization** | Universal agreement on what patterns mean, so devices can communicate. |
| **Binary** | Base-2 number system using only 0 and 1 — the computer's alphabet (teased at the end of the chapter). |

---

## 5. Key takeaways

1. **Computer science is the study of information and problem solving** — not just computers.
2. The **black box between input and output** is where algorithms live, and it is the heart of the course.
3. Information must be **represented in an agreed-upon, standardized way**; computers do it with **zeros and ones**.
4. This chapter is the bridge from "what AI lets you build" to "how everything actually works underneath" — which is what the rest of Lecture 0 covers.

## What's next

> CS50's official notes group this chapter together with Unary and Binary under the heading **"Computer Science and Problem Solving."** The video splits that material into separate chapters; this page follows the video's chapter boundaries.

- **[Unary](../unary/README.md)** (15:36) — counting with one symbol, base 1; the lecture's attendance/fingers example.
- **Binary** (16:06) — counting with zeros and ones, base 2, bits, bytes.
- Then ASCII, Unicode, Color, Representation, Algorithms, Pseudocode, and Scratch.

---

*Notes based on the Lecture 0 transcript and CS50's official lecture notes; chapter timestamps taken from the video's chapter metadata.*
