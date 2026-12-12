# Lecture 0 — Meow chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **1:30:20 – 1:33:51**
> Previous: [Hello, You](../hello-you/README.md) · Next: [Abstractions](../abstractions/README.md)

## Overview

This short chapter makes the cat meow three times. The first version works — but it is **badly designed**. Fixing it introduces **loops** and the habit of factoring out repeated code.

The lesson is bigger than Scratch: **correct code is not automatically good code**. Repetition makes programs hard to change and easy to break.

---

## 1. The first version: copy and paste

Using the **Sound** category (pink), the obvious program is:

```scratch
when green flag clicked
play sound [Meow v] until done
wait (1) seconds
play sound [Meow v] until done
wait (1) seconds
play sound [Meow v] until done
```

It does exactly what we want: three meows, one second apart.

### Why it is still bad

- The same two blocks are repeated three times.
- To change the pause, you must edit **every** `wait` block.
- To change the number of meows, you must add or delete copies by hand.
- At 60, 600, or 6,000 repetitions, you will eventually forget one and introduce a bug.

This is sometimes called a **code smell**: a pattern that suggests the design can be improved. It is also the problem behind the **DRY** principle — *Don't Repeat Yourself*.

---

## 2. The loop version

The **Control** category (orange) has a `repeat` block:

```scratch
when green flag clicked
repeat (3)
    play sound [Meow v] until done
    wait (1) seconds
```

The loop **hugs** the blocks inside it and runs them three times.

Now:

- The number of meows is controlled in **one place**.
- The pause is controlled in **one place**.
- The code expresses the idea "meow three times" instead of listing three separate meows.

This is a **refactor**: the behavior stays the same, but the design improves.

---

## 3. What is a loop?

- A **loop** repeats a sequence of instructions.
- Scratch's `repeat (n)` runs the enclosed blocks **n times**.
- The blocks inside the loop form its **body**.
- Loops can contain any blocks, including other loops (nesting).

Loops are one of the four fundamental building blocks from the pseudocode chapter, alongside functions, conditionals, and boolean expressions.

---

## 4. Why this is abstraction

The loop hides the repetition. Instead of thinking "play, wait, play, wait, play, wait," you think:

> "Meow three times."

That is a small act of **abstraction**: naming a behavior and hiding its mechanical details. The next chapter takes the next step — defining a custom `meow` block so you can say "meow" without even thinking about the sound and the wait.

---

## 5. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Loop** | A construct that repeats a set of instructions. |
| **`repeat (n)`** | A Scratch Control block that runs its body `n` times. |
| **Iteration** | One pass through a loop's body. |
| **Loop body** | The blocks enclosed by the loop. |
| **Duplication** | Copying the same code multiple times. |
| **Refactoring** | Improving code structure without changing behavior. |
| **Modularity** | Organizing code into independent, reusable pieces. |
| **DRY** | "Don't Repeat Yourself" — avoid duplicating logic. |
| **Code smell** | A pattern that suggests deeper design problems. |
| **`play sound ... until done`** | A Sound block that plays a sound and waits for it to finish. |

---

## 6. Key takeaways

1. Copy-pasting the same blocks **works**, but it is not **well designed**.
2. A **loop** replaces repetition with a single, parameterized instruction.
3. Changing one value in one place is safer than changing many copies.
4. Refactoring improves structure without changing behavior.
5. Loops are abstraction: they let you think in terms of "repeat this," not every individual step.
6. If you see repeated code, look for a loop — or a custom block.

## What's next

- **[Abstractions](../abstractions/README.md)** (1:33:51) — defining your own `meow` block, adding a parameter `n`, and hiding the implementation.
- Then Conditionals, Oscartime, and Ivy's Hardest Game.

---

*Notes based on the Lecture 0 transcript, the video's chapter metadata, and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>).*
