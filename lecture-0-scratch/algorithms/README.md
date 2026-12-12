# Lecture 0 — Algorithms chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **55:23 – 1:04:45**
> Previous: [Representation](../representation/README.md) · Next: [Pseudocode](../pseudocode/README.md)

## Overview

We can now represent inputs — numbers, text, images, video, music — as bits. But computer science is not only about **representing** information; it is about **processing** it to solve a problem.

An **algorithm** is a step-by-step set of instructions for solving a problem. This chapter uses a familiar example — finding a name in a phone book — to show that multiple correct algorithms can differ dramatically in **efficiency**.

> "It's not just about writing correct code or getting the job done, but doing it well and doing it quickly." — the lecture

---

## 1. What is an algorithm?

- An **algorithm** is a finite sequence of precise steps that transforms an input into an output.
- **Software** is an implementation of algorithms in code.
- Different algorithms can solve the same problem correctly but with very different speed and resource use.
- Computer science cares about both **correctness** and **efficiency** — CPU time, memory, money, people, or whatever resource is scarce.

The lecture's running example: find **John Harvard** in a phone book (or in the contacts app on a phone).

---

## 2. Three algorithms for the same problem

Assume the phone book has about **1,000 pages**, sorted alphabetically, and we want to find one name.

### Algorithm 1 — one page at a time (linear search)

Start at page 1 and turn one page at a time until you find the name.

- **Correct:** yes, if you pay attention.
- **Worst case:** 1,000 page turns (if the name is on the last page or missing).
- **Big-O:** `O(n)` — time grows in direct proportion to the number of pages.

### Algorithm 2 — two pages at a time

Turn two pages at a time: 2, 4, 6, 8, …

- **Twice as fast** as Algorithm 1 in the typical case.
- **Bug risk:** you can jump past the target — John Harvard could be sandwiched between the two pages you skipped.
- **Fix:** when you pass the J section, **double back one page** and check it.
- **Worst case:** about 500 turns plus one extra check.
- **Big-O:** `O(n/2)` in the lecture's notation — still a straight line, just half as steep.

### Algorithm 3 — divide and conquer (binary search)

Open to the **middle** of the book. Compare the name there with the target:

- If it is the target, done.
- If the target comes **earlier**, throw away the right half and repeat on the left.
- If the target comes **later**, throw away the left half and repeat on the right.

Each step **halves** the problem:

```
1000 → 500 → 250 → 125 → 63 → 32 → 16 → 8 → 4 → 2 → 1
```

That is about **10 steps** for 1,000 pages — because `2¹⁰ = 1024`.

- **Correct:** yes, provided the book is **sorted**.
- **Big-O:** `O(log n)` — grows very slowly as the problem grows.

> This is why the phone book is alphabetized. Binary search only works when the data is in order.

---

## 3. Comparing the three

| Phone book pages | One at a time (`n`) | Two at a time (`n/2`) | Halving (`log₂ n`) |
|---:|---:|---:|---:|
| 1,000 | 1,000 | 500 | ~10 |
| 2,000 | 2,000 | 1,000 | ~11 |
| 4,000 | 4,000 | 2,000 | ~12 |
| 8,000 | 8,000 | 4,000 | ~13 |

Notice what happens when the problem **doubles**:

- Linear search takes **twice as long**.
- Two-at-a-time search also takes **twice as long**.
- Binary search needs **one more step**.

The lecture imagines Cambridge and Allston merging their phone books: 1,000 pages become 2,000. The first two algorithms double their work; the halving algorithm barely notices.

---

## 4. Visualizing efficiency

The lecture plots the algorithms on a graph:

- **x-axis:** size of the problem (e.g., number of pages)
- **y-axis:** time to solve it (e.g., page turns or seconds)

| Algorithm | Shape | Big-O | Intuition |
|---|---|---|---|
| One page at a time | Straight line, steep | `O(n)` | Work equals problem size |
| Two pages at a time | Straight line, half as steep | `O(n/2)` | Same shape, better constant factor |
| Halving | Slowly rising curve | `O(log n)` | Doubling the problem adds one step |

> **Good to know:** big-O notation usually ignores constant factors, so `O(n/2)` is formally `O(n)`. The lecture writes `n/2` to emphasize that the second algorithm is genuinely twice as fast in practice. The important jump is from **linear** (`n`) to **logarithmic** (`log n`).

---

## 5. Correctness vs efficiency

All three algorithms can be called "correct," but only after the second one handles the skipped-page bug. The lecture's larger point:

- A correct algorithm that is too slow may be useless at scale.
- A fast algorithm that is wrong is worse than useless.
- Good design means finding an approach that is **both correct and efficient**.
- The resource you optimize depends on the problem: time, memory, bandwidth, money, or human effort.

This is the beginning of **algorithm analysis**, which the course revisits in Week 3 (Algorithms) with sorting and searching.

---

## 6. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Algorithm** | A step-by-step set of instructions for solving a problem. |
| **Input / output** | The data a problem starts with and the result it produces. |
| **Linear search** | Checking items one by one from the beginning. |
| **Binary search** | Repeatedly halving a **sorted** search space. |
| **Big-O notation** | A way to describe how an algorithm's time grows with input size. |
| **`O(n)`** | Time grows linearly with the input size. |
| **`O(log n)`** | Time grows logarithmically; doubling the input adds one step. |
| **Logarithm** | The inverse of exponentiation: `log₂ 1024 = 10` because `2¹⁰ = 1024`. |
| **Correctness** | Whether an algorithm produces the right answer for every valid input. |
| **Efficiency** | How well an algorithm uses time and other resources. |
| **Worst case** | The input that makes an algorithm take the most work. |

---

## 7. Key takeaways

1. An **algorithm** is a precise, step-by-step recipe for turning input into output.
2. The phone-book problem has at least three solutions: linear, two-at-a-time, and binary search.
3. **Binary search** is dramatically faster because each step eliminates half the remaining possibilities.
4. `O(n)` grows proportionally to the input; `O(log n)` grows very slowly.
5. **Correctness alone is not enough** — efficiency and good design matter.
6. Sorted data is what makes binary search possible.

## What's next

- **[Pseudocode](../pseudocode/README.md)** (1:04:45) — writing the phone-book algorithm in human-readable steps, and meeting functions, conditionals, boolean expressions, and loops.
- Then Scratch.

---

*Notes based on the Lecture 0 transcript, the video's chapter metadata, and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>).*
