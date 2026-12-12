# Lecture 0 — Hello, You chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **1:21:21 – 1:30:20**
> Previous: [Hello, World](../hello-world/README.md) · Next: [Meow](../meow/README.md)

## Overview

The previous program always says the same thing. This chapter makes it **interactive**: Scratch asks for your name, stores the answer in a **variable**, combines it with `hello,`, and says or speaks the result.

Along the way it introduces two ideas that matter in every language:

- the difference between a **return value** and a **side effect**
- **nesting** functions so one function's output becomes another function's input

---

## 1. Asking for a name

The key block is in **Sensing** (light blue):

```scratch
when green flag clicked
ask [What's your name?] and wait
say (answer)
```

- `ask ... and wait` displays a text box and pauses until the user answers.
- The question is an **argument** — an input to the block.
- Scratch stores the user's response in a built-in **variable** called `answer`.
- `answer` is a reporter (an oval), so it can be plugged into other blocks.

A **variable** is a named container for a value — like `x` in algebra, but it can hold text as well as numbers.

---

## 2. Return value vs side effect

The `ask` block does **not** immediately produce a speech bubble. Instead, it **returns** the answer to the program.

| Concept | Who sees it? | Example |
|---|---|---|
| **Return value** | The code | The text stored in `answer` |
| **Side effect** | The human | A speech bubble, a sound, a movement |

`ask` returns a value; `say` produces a side effect. The `answer` variable is how the return value travels from one block to another.

---

## 3. The first bug: it happens too fast

A natural first attempt is two separate `say` blocks:

```scratch
when green flag clicked
ask [What's your name?] and wait
say [hello,]
say (answer)
```

When you run it, you may see only the name — not `hello,`. Why?

- The two `say` blocks run **one after the other** in microseconds.
- The second speech bubble replaces the first before your eyes can register it.
- The program is technically doing what you asked; it is just too fast to see.

### The fix: a `wait` block

```scratch
when green flag clicked
ask [What's your name?] and wait
say [hello,]
wait (1) seconds
say (answer)
```

The `wait` block (Control, orange) pauses the script so the human can see the first message. This is a **timing bug**, not a logic bug — but from the user's perspective, it is still a bug.

> Programming is often a process of trial and error: run it, notice what is wrong, and refine.

---

## 4. Saying it in one breath: `join`

Instead of two messages, combine the text and the answer with the **`join`** block (Operators, green):

```scratch
when green flag clicked
ask [What's your name?] and wait
say (join [hello,] (answer))
```

- `join` takes **two arguments** and returns them concatenated as one string.
- The first argument is the literal text `hello,`.
- The second argument is the `answer` variable.
- The result — `hello, David` — is passed to `say`.
- The `say` block is **nested** around `join`: the inner function runs first, and its return value becomes the outer function's input.

### The missing-space bug

If the first argument is `hello,` with no trailing space, the output is:

```
hello,David
```

Add a space after the comma:

```scratch
say (join [hello, ] (answer))
```

Now the output is `hello, David`. Small details matter.

---

## 5. Speaking instead of saying

Scratch can also **speak** out loud using the **Text to Speech** extension:

1. Click the extensions button (bottom-left of the palette).
2. Add **Text to Speech**.
3. Replace `say` with the green `speak` block:

```scratch
when green flag clicked
ask [What's your name?] and wait
speak (join [hello, ] (answer))
```

You can also use `set voice to [kitten v]` before speaking for a cat voice (or `giant` for something less cute). The extension is optional and may not be available in every offline setup.

---

## 6. How the pieces compose

The full program is a pipeline of small problems solved by other people:

```
ask "What's your name?"  →  answer variable
        ↓
join "hello, " + answer  →  "hello, David"
        ↓
say / speak              →  speech bubble or audio
```

Each block is a function someone else implemented. You compose them:

- `ask` handles the input UI.
- `answer` carries the return value.
- `join` combines strings.
- `say` or `speak` produces the side effect.

This is the same **abstraction** idea as using a chatbot API: you do not implement the lower layer; you assemble building blocks.

---

## 7. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Interactive program** | A program that responds to user input. |
| **`ask ... and wait`** | A Sensing block that prompts the user and waits for a response. |
| **Variable** | A named container that stores a value. |
| **`answer`** | Scratch's built-in variable holding the most recent `ask` response. |
| **Return value** | A value that a function hands back to the code. |
| **Side effect** | A visible or audible result of running a function. |
| **String** | A sequence of characters, such as `hello, David`. |
| **`join`** | An Operators block that concatenates two strings. |
| **Concatenation** | Joining strings end to end. |
| **Nesting** | Putting one function inside another so its result becomes an argument. |
| **`wait`** | A Control block that pauses a script for a number of seconds. |
| **Extension** | An optional add-on that provides new blocks (e.g., Text to Speech). |
| **Bug** | A mistake in a program's logic or behavior. |

---

## 8. Key takeaways

1. `ask ... and wait` gets input from the user and stores it in **`answer`**.
2. A **return value** goes to the code; a **side effect** is what the human sees or hears.
3. Two `say` blocks can run too fast to read — use **`wait`** to control timing.
4. **`join`** concatenates strings; watch the space after the comma.
5. **Nesting** lets one function's return value become another function's input.
6. Composing small blocks is **abstraction** in practice.
7. Text-to-speech is an optional **extension** that turns text into audio.

## What's next

- **[Meow](../meow/README.md)** (1:30:20) — playing sounds, repeating actions, and replacing copy-paste with a loop.
- Then Abstractions, Conditionals, Oscartime, and Ivy's Hardest Game.

---

*Notes based on the Lecture 0 transcript, the video's chapter metadata, and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>).*
