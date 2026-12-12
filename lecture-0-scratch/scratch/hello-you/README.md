# Lecture 0 — Hello, You chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **1:21:21 – 1:30:20**
> Previous: [Hello, World](../hello-world/README.md) · Next: [Meow](../meow/README.md) (1:30:20)

## Start here: making the program talk back

The hello-world program always says the same thing. It is a recording, not a conversation.

This chapter makes it **interactive**. Scratch asks for your name, stores the answer, combines it with `hello,`, and says the result. Along the way, three ideas appear that matter in every language:

- **variables** — named storage for a value
- **return values** versus **side effects**
- **nesting** — one function's output becomes another function's input

The final program is still small, but it is a complete pipeline: ask → answer → join → say.

---

## 1. Ask for a name

The new block lives in **Sensing** (light blue):

```text
ask [What's your name?] and wait
```

Drag it under the green-flag event:

```scratch
when green flag clicked
ask [What's your name?] and wait
```

When you run it, Scratch displays the question and a text box, then **waits**. The script does not move on until the user types something and presses Enter.

The question itself is an **argument** — an input to the `ask` block. Change it to `What's your name, friend?` and the prompt changes.

### Where does the answer go?

Scratch stores the user's response in a built-in **variable** called **`answer`**.

A **variable** is a named container for a value. In algebra, `x` might hold a number. In Scratch, `answer` holds whatever the user typed — text, a number, or even an empty string.

`answer` is a **reporter** block: an oval that returns a value. You can drag it out of the Sensing category and plug it into any oval-shaped slot. That is how the reply travels from the `ask` block to the rest of the program.

> **The first surprise:** `ask` does not show a speech bubble with the answer. It **returns** the answer to the program. The speech bubble comes later, when `say` uses it.

---

## 2. Return value vs. side effect

The lecture draws a distinction that will follow you through the whole course.

| Concept | Who can see it? | Example |
|---|---|---|
| **Return value** | The **code** | The text stored in `answer` |
| **Side effect** | The **human** | A speech bubble, a sound, a movement |

- `ask` produces a **return value**. The value is handed back to the program, where other blocks can use it.
- `say` produces a **side effect**. A human sees the bubble on the stage.

The return value is like a note passed between functions. The side effect is like a poster put on the wall. One is for the program; the other is for the person.

This matters because a function can do both, one, or neither. `ask` shows a prompt (a side effect) **and** returns the answer (a return value). `say` only produces a side effect. A math block like `+` only returns a value. Keeping the two ideas separate helps you predict what a block will do and where its result can go.

---

## 3. The first bug: it happens too fast

A natural first attempt is to use two separate `say` blocks:

```scratch
when green flag clicked
ask [What's your name?] and wait
say [hello,]
say (answer)
```

Run it with the name `David`, and you may see only:

```text
David
```

Where did `hello,` go?

It did happen. The two `say` blocks ran **one after the other** in a few microseconds. The second bubble replaced the first before your eyes could register it. The program is technically doing what you asked; it is just too fast to see.

### The fix: wait

The **Control** category (orange) has a `wait` block:

```scratch
when green flag clicked
ask [What's your name?] and wait
say [hello,]
wait (1) seconds
say (answer)
```

Now the first message stays on screen for a second before the second message replaces it. The lecture uses one second, then two, to make the timing comfortable.

This is a **timing bug**, not a logic bug. The instructions are correct; the pace is wrong. From the user's perspective, that is still a bug. Programming is often a loop of running the program, noticing what feels wrong, and refining it.

> **A design note:** two separate messages still look awkward — `hello,` and then `David` as if they were unrelated. The next section combines them into one breath.

---

## 4. Saying it in one breath: `join`

The **Operators** category (green) contains a block called **`join`**:

```text
join [hello, ] (answer)
```

`join` takes **two arguments** and returns them **concatenated** — joined end to end — as one string.

- The first argument is the literal text `hello, ` (with a space after the comma).
- The second argument is the `answer` variable.
- The result is a single string: `hello, David`.
- That result becomes the input to `say`.

The final script looks like this:

```scratch
when green flag clicked
ask [What's your name?] and wait
say (join [hello, ] (answer))
```

![The final script with ask, a nested join, and say, plus a pipeline showing the answer becoming part of the greeting](visuals/hello_you_script.svg)

*The join block sits inside the say block. The inner block runs first, and its return value becomes the outer block's input.*

### Nesting: inner before outer

The `join` block is **nested** inside the `say` block. Visually, it sits in the oval where `say` expects its message.

The order of evaluation is like parentheses in math:

```text
say ( join ( "hello, " , answer ) )
        └────── inner ──────┘
└──────────── outer ────────────┘
```

1. `join` runs first and produces `hello, David`.
2. `say` receives that string as its argument.
3. The speech bubble appears.

If you tried to run `say` first, it would have nothing to say. Nesting encodes the dependency: the outer function needs the inner function's result.

### The missing-space bug

If the first argument is `hello,` with **no trailing space**, the output is:

```text
hello,David
```

It is grammatically wrong, and it looks wrong. Add a space after the comma:

```text
hello, David
```

Small details matter. This is the kind of bug that is easy to miss in code and obvious in output — which is exactly why you run your programs.

### Try it

| Name typed | Output |
|---|---|
| `David` | `hello, David` |
| `CS50` | `hello, CS50` |
| `Ada` | `hello, Ada` |
| *(nothing)* | `hello, ` |

The function does not care what the name is. It concatenates whatever value arrives.

---

## 5. Watching the pipeline run

Here is the same program as a runtime pipeline: the user types a name, `ask` stores it, `join` combines it with the greeting, and `say` draws the bubble.

![An animation of a name being typed, stored as answer, joined with hello, and shown in a speech bubble](visuals/hello_you_run.gif)

*The answer is a return value used by code. The bubble is a side effect seen by people.*

The pipeline has three stages:

```text
ask "What's your name?"  →  answer = "David"
        ↓
join "hello, " + answer  →  "hello, David"
        ↓
say / speak              →  speech bubble or audio
```

Each stage is a small problem that someone else already solved. You are composing their solutions.

---

## 6. Speaking instead of saying

Scratch can also speak out loud. The **Text to Speech** extension adds a green `speak` block:

1. Click the **Extensions** button at the bottom-left of the palette.
2. Add **Text to Speech**.
3. Replace `say` with `speak`:

```scratch
when green flag clicked
ask [What's your name?] and wait
speak (join [hello, ] (answer))
```

The lecture also tries `set voice to [kitten]` before speaking, which produces a cartoonish meow-like voice, and `giant`, which is deeper. The exact voices depend on the version of Scratch and the browser.

Extensions are optional add-ons. They are useful, but they are not required to understand the core program. The logic is identical: get input, join strings, produce output.

---

## 7. Why composition matters

The final program is a chain of functions, each doing one job:

- `ask` handles the prompt and the input UI.
- `answer` carries the return value.
- `join` combines two strings.
- `say` or `speak` produces the side effect.

You did not implement any of those blocks. You assembled them. That is **abstraction** in practice: trust the layer below, and build on top of it.

The lecture connects this to the chatbot demo. A chatbot API is also a function: you send a message, it runs a model, and it returns a response. You do not need to know how the model works to use it. You just need to know the input and the output.

This is how large programs are built. Not by writing every line from scratch, but by composing smaller pieces that someone — maybe you — has already solved.

---

## 8. Common confusions

| Confusion | The fix |
|---|---|
| "`ask` shows the answer in a bubble." | `ask` **returns** the answer in the `answer` variable. `say` shows the bubble. |
| "`answer` is a block I have to create." | It is a **built-in variable** that Scratch fills after every `ask`. |
| "The two `say` blocks didn't run." | They ran, but the second **replaced** the first too quickly. Use `wait`. |
| "A return value is the same as a side effect." | A return value goes to **code**; a side effect is seen by a **person**. |
| "`join` adds numbers." | `join` **concatenates strings**, even if they look like numbers. |
| "Nesting is just visual." | It defines **evaluation order**: the inner block runs first. |
| "The missing space is harmless." | It changes the output to `hello,David`. Small formatting details matter. |
| "Extensions change the logic." | They add new blocks; the **pipeline** stays the same. |

---

## 9. Check yourself

**1.** Which block asks the user for input, and which category is it in?

<details>
<summary>Answer</summary>

`ask [question] and wait`, from **Sensing** (light blue). It displays the prompt and pauses until the user answers.

</details>

**2.** Where is the user's response stored?

<details>
<summary>Answer</summary>

In the built-in variable **`answer`**. It is a reporter (blue oval) that can be plugged into other blocks.

</details>

**3.** What is the difference between a return value and a side effect?

<details>
<summary>Answer</summary>

A **return value** is handed back to the **code** (the answer text). A **side effect** is something a **human** sees or hears (the speech bubble).

</details>

**4.** Why might two `say` blocks show only the second message?

<details>
<summary>Answer</summary>

They run so quickly that the second bubble **replaces** the first before a human can read it. Add a **`wait`** block between them.

</details>

**5.** What does `join` do, and how many arguments does it take?

<details>
<summary>Answer</summary>

`join` **concatenates two strings** — it takes **two arguments** and returns them joined end to end.

</details>

**6.** What is the output of `join [hello,] (answer)` when `answer` is `David`?

<details>
<summary>Answer</summary>

`hello,David` — there is **no space** after the comma. Use `hello, ` to get `hello, David`.

</details>

**7.** In `say (join [hello, ] (answer))`, which block runs first, and why?

<details>
<summary>Answer</summary>

**`join` runs first**, because it is nested inside `say`. Its return value becomes the argument to `say`. This is like evaluating parentheses from the inside out.

</details>

**8.** How does the Text to Speech extension change the program?

<details>
<summary>Answer</summary>

It adds a **`speak`** block (and voice controls). The pipeline is unchanged: ask, join, then speak instead of say.

</details>

---

## 10. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Interactive program** | A program that responds to input from the user. |
| **`ask ... and wait`** | A Sensing block that prompts the user and waits for a response. |
| **Variable** | A named container that stores a value. |
| **`answer`** | Scratch's built-in variable holding the most recent `ask` response. |
| **Return value** | A value a function hands back to the code. |
| **Side effect** | A visible or audible result of running a function. |
| **String** | A sequence of characters, such as `hello, David`. |
| **`join`** | An Operators block that concatenates two strings. |
| **Concatenation** | Joining strings end to end. |
| **Nesting** | Putting one function inside another so its result becomes an argument. |
| **`wait`** | A Control block that pauses a script for a number of seconds. |
| **Extension** | An optional add-on that provides new blocks, such as Text to Speech. |
| **Bug** | A mistake in a program's logic, timing, or behavior. |

---

## 11. Key takeaways

1. `ask ... and wait` gets input from the user and stores it in **`answer`**.
2. A **return value** goes to the code; a **side effect** is what the human sees or hears.
3. Two `say` blocks can run too fast to read — use **`wait`** to control timing.
4. **`join`** concatenates strings, and the space after the comma matters.
5. **Nesting** lets one function's return value become another function's input.
6. Inner blocks run first, like parentheses in math.
7. Composing small blocks is **abstraction** in practice.
8. Text to speech is an optional **extension**; the pipeline stays the same.

## What's next

- **[Meow](../meow/README.md)** (1:30:20) — playing sounds, repeating actions, and replacing copy-paste with a loop.
- Then Abstractions, Conditionals, Oscartime, and Ivy's Hardest Game.

---

*Notes based on the Lecture 0 transcript, the video's chapter metadata, and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>).*
