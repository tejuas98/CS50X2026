# Lecture 0 — Hello, World chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **1:18:15 – 1:21:21**
> Previous: [Scratch](../README.md) · Next: [Hello, You](../hello-you/README.md)

## Overview

This is the first actual Scratch program: click the green flag, and the cat says **hello, world**.

It looks trivial, but it contains the whole input → algorithm → output model from the start of the lecture:

- **Input:** the text `hello, world`
- **Algorithm/function:** the `say` block
- **Output (side effect):** a speech bubble on the stage

---

## 1. The program

```scratch
when green flag clicked
say [hello, world]
```

The blocks are in [`code/hello_world.txt`](code/hello_world.txt).

### How to build it

1. Open a Scratch project at <https://scratch.mit.edu>.
2. In the **Events** category (yellow), drag out `when green flag clicked`.
3. In the **Looks** category (purple), drag out `say [hello]`.
4. Snap the `say` block underneath the event block.
5. Click the white oval and type `hello, world`.
6. Click the **green flag** above the stage.

The cat says the message. Click the **red stop sign** to stop the script.

---

## 2. What each part means

### The hat block: `when green flag clicked`

- This is an **event**: a trigger that starts a script.
- The green flag is Scratch's universal "go" button.
- A script only runs when its hat block fires.

### The function: `say`

- `say` is a **function** — a named action implemented by Scratch's creators.
- It takes an **argument** (also called a **parameter**): the text in the white oval.
- The argument is an **input** that changes the function's behavior.
- `say` produces a **side effect**: something visible on the screen.

> A function is a piece of functionality implemented in code. An algorithm is the idea; a function is one incarnation of that idea.

### The argument

- The white oval is **editable** because `say` expects an input.
- Change it to `hello, David`, `hello, CS50`, or anything else.
- The block's shape tells you it accepts a value: an oval-shaped slot.

---

## 3. Input → black box → output

The lecture maps this tiny program onto the course's problem-solving model:

| Part of the model | In this program |
|---|---|
| **Input** | `hello, world` typed into the `say` block |
| **Black box / algorithm** | The `say` function, implemented by MIT |
| **Output** | The speech bubble appearing on screen |

The output here is a **side effect** — a visible or audible result — rather than a **return value** that code can use. (Hello, You introduces return values.)

---

## 4. Why this matters

- Even a one-line program is **input, processing, output**.
- You did not implement `say`; you **used** it. That is abstraction: someone else solved the hard lower-level problem, and you compose their solution.
- The same pattern scales: a chatbot API is also a function that takes an input and produces an output.
- The green flag is an event; events are how programs become interactive.

---

## 5. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Event** | A trigger that starts a script, such as clicking the green flag. |
| **Hat block** | A block that starts a script; it has a rounded top. |
| **Stack block** | A block that connects vertically under another block. |
| **Function** | A named action that performs a piece of work. |
| **Argument / parameter** | An input passed to a function. |
| **Side effect** | A visible or audible result, such as a speech bubble. |
| **Speech bubble** | The visual output of the `say` block. |
| **Green flag** | Scratch's start button. |
| **Stop sign** | Scratch's button for stopping all scripts. |

---

## 6. Key takeaways

1. `when green flag clicked` is an **event**; `say` is a **function**.
2. The text in the oval is an **argument** — the function's input.
3. The speech bubble is a **side effect**, not a return value.
4. This tiny program still follows **input → algorithm → output**.
5. Using a block someone else wrote is **abstraction** in action.

## What's next

- **[Hello, You](../hello-you/README.md)** (1:21:21) — asking for a name, storing the answer in a variable, joining strings, and speaking.
- Then Meow, Abstractions, Conditionals, Oscartime, and Ivy's Hardest Game.

---

*Notes based on the Lecture 0 transcript, the video's chapter metadata, and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>).*
