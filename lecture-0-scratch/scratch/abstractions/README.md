# Lecture 0 — Abstractions chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **1:33:51 – 1:37:55**
> Previous: [Meow](../meow/README.md) · Next: [Conditionals](../conditionals/README.md)

## Overview

The loop version of Meow still makes you assemble the same blocks every time you want the cat to meow. This chapter takes the next step: **define your own block** called `meow`, give it an input `n`, and hide the implementation.

This is **abstraction** — the central idea that lets programmers build on one another's work. You use `wait`, `repeat`, and `say` without knowing how MIT implemented them. Now you can create blocks others (or future you) can use the same way.

---

## 1. Making a custom block

In Scratch, open **My Blocks** (pink) and click **Make a Block**. Name it `meow`.

Scratch adds a **definition** to your programming area:

```scratch
define meow
play sound [Meow v] until done
wait (1) seconds
```

This block is the **implementation**: the mechanical steps that make a meow.

Now a `meow` block appears in the palette. Use it in the main script:

```scratch
when green flag clicked
repeat (3)
    meow
```

The definition can be dragged out of the way — but it is **not deleted**. It still runs whenever `meow` is called. Out of sight, out of mind.

---

## 2. Adding a parameter

It would be better if `meow` could meow any number of times. Edit the custom block and add an **input** (a number) named `n`, with the label `times`.

The definition becomes:

```scratch
define meow (n) times
repeat (n)
    play sound [Meow v] until done
    wait (1) seconds
```

The main script becomes simply:

```scratch
when green flag clicked
meow (3) times
```

Now the main program says what it means — "meow three times" — and the definition holds the how.

---

## 3. Interface vs implementation

This is the heart of abstraction:

| Layer | In this example |
|---|---|
| **Interface** | `meow (n) times` — what the block promises to do |
| **Implementation** | `repeat n { play sound; wait }` — how it does it |
| **User** | The main script, which only needs the interface |

Once the implementation is correct, you can stop thinking about it. You can also change it later — a different sound, a different pause — without changing every place that calls `meow`.

> "The implementation details are out of sight, out of mind. Once they're correct, I don't need to worry about them again." — the lecture

---

## 4. This is how all programming works

Scratch itself is built from abstractions:

- You use `wait`, `repeat`, and `forever` without knowing how MIT implemented them.
- You use `say` without knowing how Scratch draws a speech bubble.
- You use the OpenAI API without knowing how the neural network works.

Each layer stands on the shoulders of the layer below:

```
CPU instructions → Scratch blocks → your custom blocks → your program
```

Abstraction is what makes large programs possible: no one can hold every detail in their head at once.

---

## 5. Why custom blocks matter

1. **Reuse.** Write the logic once; call it many times.
2. **Readability.** `meow 3 times` is clearer than six low-level blocks.
3. **Maintainability.** Fix or change the implementation in one place.
4. **Naming.** A good name documents intent.
5. **Teamwork.** Others can use your block without reading its internals.

This is the same reason functions exist in C, Python, and every other language.

---

## 6. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Abstraction** | Hiding implementation details behind a simpler interface. |
| **Custom block** | A block you define yourself in Scratch. |
| **`define` block** | The hat block that holds a custom block's implementation. |
| **My Blocks** | The Scratch category where custom blocks are created. |
| **Parameter / argument** | An input that customizes a block's behavior (`n`). |
| **Interface** | What a block or function promises to do. |
| **Implementation** | The internal steps that fulfill the promise. |
| **Encapsulation** | Bundling implementation behind a clean interface. |
| **Reuse** | Using the same block or function in multiple places. |
| **API** | An interface provided by one piece of software for another to use. |

---

## 7. Key takeaways

1. **Make a Block** lets you define your own reusable block.
2. A custom block separates its **interface** from its **implementation**.
3. Adding a **parameter** makes a block flexible: `meow (n) times`.
4. The main script becomes shorter and more expressive.
5. Abstraction is recursive: Scratch blocks are themselves abstractions over lower-level code.
6. You already rely on abstraction whenever you use a library or API.

## What's next

- **[Conditionals](../conditionals/README.md)** (1:37:55) — `forever`, `if`, boolean expressions, and making the cat react to the mouse.
- Then Oscartime and Ivy's Hardest Game.

---

*Notes based on the Lecture 0 transcript, the video's chapter metadata, and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>).*
