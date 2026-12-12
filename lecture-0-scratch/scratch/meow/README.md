# Lecture 0 — Meow chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **1:30:20 – 1:33:51**
> Previous: [Hello, You](../hello-you/README.md) · Next: [Abstractions](../abstractions/README.md) (1:33:51)

## Start here: make the cat meow three times

The cat can already talk. Now make it **meow**.

This short chapter is about a habit that separates a program that merely works from one that is well built. The first version is correct. It is also repetitive, fragile, and annoying to change. Fixing it introduces **loops**.

The lesson is bigger than Scratch:

> **Correct code is not automatically good code.**

---

## 1. Version 1: copy, paste, repeat

The sound lives in the **Sound** category (pink). The key block is:

```text
play sound [Meow] until done
```

`until done` means the block waits for the sound to finish before the script continues. To leave a pause between meows, add a **`wait`** block from Control (orange).

Three meows, one second apart:

```scratch
when green flag clicked
play sound [Meow] until done
wait (1) seconds
play sound [Meow] until done
wait (1) seconds
play sound [Meow] until done
```

Run it. The cat meows three times.

It works. So what is wrong with it?

### The problem is not the output

The output is exactly right: three meows, evenly spaced. The problem is the **design**.

- The same two blocks appear **three times**.
- To change the pause, you must edit **every** `wait` block.
- To change the number of meows, you must add or remove copies by hand.
- At 60, 600, or 6,000 repetitions, you will eventually forget one and introduce a bug.

The lecture demonstrates this directly: change the wait from one second to two, and now you have to change it in **both** places. Change it in one place only and the rhythm becomes inconsistent — a bug that is easy to create and hard to notice.

This is sometimes called a **code smell**: a pattern that suggests the design can be improved. It is also the problem behind the **DRY** principle — *Don't Repeat Yourself*.

> **Copy-paste is a signal, not a strategy.** If you find yourself duplicating a block of code, ask what would let you say it once.

---

## 2. Version 2: one loop

The **Control** category (orange) contains a `repeat` block:

```scratch
when green flag clicked
repeat (3)
    play sound [Meow] until done
    wait (1) seconds
```

The loop **hugs** the blocks inside it. It runs them three times, then moves on.

The behavior is identical: three meows, one second apart. The structure is not.

![A before-and-after comparison: three duplicated play/wait stacks versus one repeat block containing a single play/wait pair](visuals/meow_compare.svg)

*Before: three copies, three places to edit. After: one loop, one place to edit.*

Now:

- The number of meows is controlled in **one place** — the `3` in `repeat (3)`.
- The pause is controlled in **one place** — the `wait (1)` inside the loop.
- The code expresses the idea **"meow three times"** instead of listing three separate meows.

This is a **refactor**: the behavior stays the same, but the design improves. Refactoring is not about adding features. It is about making the same features easier to understand, change, and trust.

---

## 3. What is a loop?

A **loop** repeats a sequence of instructions.

- The blocks inside the loop form its **body**.
- Each run through the body is an **iteration** or **pass**.
- `repeat (n)` runs the body **n times**, then exits.
- Loops can contain other blocks, including other loops. That is **nesting**.

Loops are one of the four building blocks from the pseudocode chapter, alongside functions, conditionals, and boolean expressions. The phone-book search used a loop when it said "go back to line 3." Scratch's `repeat` block is the same idea with a counter.

### Watching the passes

![A cat meowing three times as a repeat 3 loop runs, with a pass counter and the active block highlighted](visuals/meow_loop.gif)

*Pass 1: play, wait. Pass 2: jump back, play, wait. Pass 3: play, wait, then exit.*

The loop does not "know" what a meow is. It only knows how to run its body a fixed number of times. That separation is what makes it reusable: put different blocks inside, and the same loop repeats something else.

> **A loop is not magic.** It is a jump back to the top of the body, plus a counter that stops after the requested number of passes. The counter is the reason the loop terminates.

---

## 4. Why this is a small act of abstraction

Compare the two ways of thinking:

| Version | What you say |
|---|---|
| Copy-paste | "Play, wait, play, wait, play, wait." |
| Loop | "Meow three times." |

The loop hides the mechanical repetition behind a single idea. That is **abstraction**: naming a behavior and hiding its details.

The next chapter takes the next step. Instead of a loop that contains a sound and a wait, you will define a custom **`meow`** block — a new puzzle piece that means "make the cat meow." Then the program becomes:

```text
when green flag clicked
meow (3)
```

At that point, the implementation is out of sight. You think in terms of **what** you want, not **how** it is done.

That is the same move as using `say` without knowing how MIT draws a speech bubble, or using a chatbot API without knowing how the model works.

---

## 5. Correct vs. well designed

The lecture keeps returning to this distinction.

- **Correct** means the program produces the right output for valid inputs.
- **Well designed** means the program is easy to read, change, and extend without breaking.

Both versions of the meow program are correct. Only the loop version is well designed. At three repetitions the difference feels small. At 600 repetitions it is the difference between a one-line change and an afternoon of editing.

This is why programmers talk about **maintainability**. Code is read and modified far more often than it is written. Optimizing for the person who will change it later — often you — is not vanity. It is engineering.

---

## 6. Common confusions

| Confusion | The fix |
|---|---|
| "The copy-paste version is wrong." | It is **correct**; it is just **poorly designed**. Both produce three meows. |
| "A loop is only for saving space." | It also **centralizes change** and makes the intent clearer. |
| "`repeat (3)` means repeat forever." | It runs the body exactly **three times**, then exits. `forever` is a different block. |
| "The `wait` block is inside the loop, so it runs once." | It runs **every pass**, because it is part of the body. |
| "Refactoring changes behavior." | Refactoring keeps behavior the same while improving **structure**. |
| "Copy-paste is fine if the code is short." | It becomes a problem as soon as the duplicated value or logic needs to change. |
| "Loops are the only way to repeat." | They are one way; recursion and custom blocks are others you will meet later. |

---

## 7. Check yourself

**1.** Which category contains the `play sound` block, and what does `until done` mean?

<details>
<summary>Answer</summary>

**Sound** (pink). `until done` waits for the sound to finish before the script continues.

</details>

**2.** Why is the three-copy version considered badly designed?

<details>
<summary>Answer</summary>

Because the same play/wait pair is **duplicated**. Changing the pause or the count requires editing multiple places, which is error-prone.

</details>

**3.** What does `repeat (3)` do?

<details>
<summary>Answer</summary>

It runs the blocks **inside** it exactly **three times**, then continues after the loop.

</details>

**4.** What is one iteration of a loop?

<details>
<summary>Answer</summary>

One **pass** through the loop's body — one complete run of the enclosed blocks.

</details>

**5.** What is refactoring?

<details>
<summary>Answer</summary>

Improving the **structure** of code without changing its **behavior**. The three-meow output stays the same.

</details>

**6.** How does the loop version make changing the pause easier?

<details>
<summary>Answer</summary>

There is only **one** `wait` block inside the loop, so you change the pause in **one place**.

</details>

**7.** What is the next abstraction step after the loop?

<details>
<summary>Answer</summary>

Defining a **custom `meow` block** that hides the sound and wait, so the program can say `meow (3)` instead of showing the implementation.

</details>

---

## 8. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Loop** | A construct that repeats a set of instructions. |
| **`repeat (n)`** | A Scratch Control block that runs its body `n` times. |
| **Iteration / pass** | One run through a loop's body. |
| **Loop body** | The blocks enclosed by the loop. |
| **Duplication** | Copying the same code multiple times. |
| **Refactoring** | Improving code structure without changing behavior. |
| **Modularity** | Organizing code into independent, reusable pieces. |
| **DRY** | "Don't Repeat Yourself" — avoid duplicating logic. |
| **Code smell** | A pattern that suggests a deeper design problem. |
| **Maintainability** | How easy code is to read, change, and extend. |
| **`play sound ... until done`** | A Sound block that plays a sound and waits for it to finish. |

---

## 9. Key takeaways

1. Copy-pasting the same blocks **works**, but it is not **well designed**.
2. A **loop** replaces repetition with a single, parameterized instruction.
3. Changing one value in one place is safer than changing many copies.
4. `repeat (3)` runs its **body** three times; each run is an **iteration**.
5. Refactoring improves structure without changing behavior.
6. Loops are abstraction: they let you think "repeat this," not every individual step.
7. If you see repeated code, look for a loop — or a custom block.

## What's next

- **[Abstractions](../abstractions/README.md)** (1:33:51) — defining your own `meow` block, adding a parameter `n`, and hiding the implementation.
- Then Conditionals, Oscartime, and Ivy's Hardest Game.

---

*Notes based on the Lecture 0 transcript, the video's chapter metadata, and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>).*
