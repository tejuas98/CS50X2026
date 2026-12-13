# Lecture 0 — Algorithms chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **55:23 – 1:04:45**
> Previous: [Representation](../representation/README.md) · Next: [Pseudocode](../pseudocode/README.md) (1:04:45)

## Start here: what is an algorithm?

We now know how to **represent** almost anything as bits: numbers, letters, images, video, sound.

But representing information is only half the job. Computer science is also about **processing** it — taking an input, doing something to it, and producing an output.

That "doing something" is an **algorithm**: a step-by-step set of instructions for solving a problem.

> "It's not just about writing correct code or getting the job done, but doing it well and doing it quickly." — the lecture

This chapter makes that concrete with a familiar problem: finding a name in a phone book. Three different algorithms solve it. All three are correct (with one fix). They are wildly different in **efficiency**.

---

## 1. The phone-book problem

You have a phone book with about **1,000 pages**, sorted alphabetically. You want to find **John Harvard**.

How do you do it?

There is no single answer. There are at least three reasonable approaches, and the lecture calls them **good, better, and best**.

### Algorithm 1 — one page at a time (linear search)

Start at page 1 and turn one page at a time until you find the name.

- **Correct?** Yes, if you pay attention.
- **Worst case?** About **1,000 page turns** — if John is on the last page, or not in the book at all.
- **Big-O:** `O(n)`. The work grows in direct proportion to the number of pages.

This is **linear search**: check every item, one by one, from the beginning.

It works. It is also painfully slow at scale.

### Algorithm 2 — two pages at a time

Turn two pages at a time: 2, 4, 6, 8, …

- **Faster?** About **twice as fast** — 500 turns instead of 1,000.
- **Correct?** Not quite. You can **skip past** John Harvard. If he is on an odd-numbered page between two even pages, you will jump right over him.
- **Fix:** when you pass the J section, **double back one page** and check it. Now it is correct.
- **Big-O:** `O(n/2)` in the lecture's notation — still a straight line, just half as steep.

The lesson: an algorithm can be fast and still **wrong**, and a small fix can make it correct without losing the speed.

### Algorithm 3 — divide and conquer (binary search)

Open the book to the **middle** and look at the name there.

- If it is John Harvard, done.
- If John comes **earlier** in the alphabet, throw away the right half and repeat on the left.
- If John comes **later**, throw away the left half and repeat on the right.

The lecture does this literally — and tears the phone book in half each time.

![Bars showing the page count halving from 1000 to 500 to 250 down to 1](visuals/halving.svg)

*Each step removes half of what remains. After about ten halvings, one page is left.*

Each step **halves** the problem:

```
1000 → 500 → 250 → 125 → 63 → 32 → 16 → 8 → 4 → 2 → 1
```

That is about **10 steps** for 1,000 pages — because `2¹⁰ = 1024`.

- **Correct?** Yes, provided the book is **sorted**.
- **Big-O:** `O(log n)`. The work grows very slowly as the problem grows.

This is **binary search**. It is the same strategy your phone uses when autocomplete narrows thousands of contacts down to one.

> Binary search only works if the data is **ordered**. If the phone book were shuffled, the middle page would tell you nothing about where John is.

---

## 2. Watching the race

Here is the same problem on a sorted list of 32 numbers, looking for **29**:

![Linear search checks one box at a time while binary search halves the range; linear needs 29 checks and binary needs 5](visuals/search_race.gif)

*Linear search checks 29 boxes. Binary search checks 5. Same answer, very different amount of work.*

The difference gets more dramatic as the list grows:

| List size | Linear search (worst case) | Binary search (worst case) |
|---:|---:|---:|
| 32 | 32 checks | 5 checks |
| 1,000 | 1,000 checks | ~10 checks |
| 1,000,000 | 1,000,000 checks | ~20 checks |
| 1,000,000,000 | 1,000,000,000 checks | ~30 checks |

Binary search barely notices when the problem gets bigger. That is the power of **logarithmic** growth.

---

## 3. The graph: n vs n/2 vs log n

The lecture plots the three algorithms:

- **x-axis:** size of the problem (number of pages)
- **y-axis:** time to solve it (page turns, seconds, CPU cycles — whatever you are measuring)

| Algorithm | Shape | Big-O | Intuition |
|---|---|---|---|
| One page at a time | straight line, steep | `O(n)` | Work equals problem size |
| Two pages at a time | straight line, half as steep | `O(n/2)` | Same shape, better constant factor |
| Halving | slowly rising curve | `O(log n)` | Doubling the problem adds one step |

### What happens when the problem doubles?

The lecture imagines **Cambridge and Allston** merging their phone books. Overnight, the book goes from **1,000 to 2,000 pages**.

- Linear search takes **twice as long**.
- Two-at-a-time search also takes **twice as long**.
- Binary search needs **one more step**.

That is the whole argument for better algorithms. The computer does not get faster; the **method** does.

> **Good to know:** big-O notation ignores constant factors, so `O(n/2)` is formally the same as `O(n)`. The lecture writes `n/2` to emphasize that the second algorithm is genuinely twice as fast in practice. The important jump is from **linear** (`n`) to **logarithmic** (`log n`).

### Logarithms without math

Ignore the word for a moment. `log₂ n` answers one question:

> **How many times can I cut `n` in half before I reach 1?**

| n | Halving trail | `log₂ n` |
|---|---|---:|
| 8 | 8 → 4 → 2 → 1 | **3** |
| 16 | 16 → 8 → 4 → 2 → 1 | **4** |
| 1,000 | 1000 → 500 → … → 1 | **~10** |
| 1,000,000 | 1000000 → … → 1 | **~20** |

So when you see `log n`, read **"number of halvings."** Nothing more.

That is also why doubling the input adds exactly **one** step:

```text
1,000 pages -> 10 halvings
2,000 pages -> 11 halvings    (one extra cut at the start)
```

In computer science, `log` means `log₂` unless stated otherwise. Changing the base only changes a constant factor, and big-O ignores constants anyway.

### Big-O without math

Big-O is not a stopwatch and it is not a formula to evaluate. It is a **growth label**: what happens to the work when the input grows?

The only test you need:

> **Double the input. What happens to the work?**

| Big-O | Read it as | Double the input → | Example |
|---|---|---|---|
| `O(1)` | fixed work | same | jump straight to a page |
| `O(log n)` | halving | **+1 step** | binary search |
| `O(n)` | one per item | **2× the work** | linear search |
| `O(n²)` | every pair | **4× the work** | nested loops |

Three rules keep it simple:

1. **Ignore constants.** `O(2n)` and `O(n/2)` are both `O(n)`.
2. **Keep the biggest term.** `O(n + 10)` is `O(n)`.
3. **It is not seconds.** A fast laptop and a slow laptop have the same big-O — the shape of the curve is the same.

No arithmetic required. Just keep asking the doubling question.

---

## 4. What "efficiency" means

An algorithm uses resources. Depending on the problem, the scarce resource might be:

- **Time** — CPU seconds, page turns, network round trips
- **Memory** — RAM, disk, cache
- **Bandwidth** — bytes sent over a network
- **Money** — cloud compute, licenses, people
- **Human effort** — how many people are needed to run or maintain it

The lecture's point is that computer science is not only about **correctness**. A correct algorithm that is too slow may be useless at scale. A fast algorithm that is wrong is worse than useless. Good design finds an approach that is **both correct and efficient**.

This is the beginning of **algorithm analysis**, which the course revisits in Week 3 with sorting and searching in code.

---

## 5. Algorithm vs. code

An **algorithm** is the idea — the steps.

**Code** is an implementation of that idea in a language the computer understands.

```
algorithm:  open the middle page, compare, discard half, repeat
code:       a function that does exactly that
```

The same algorithm can be written in C, Python, JavaScript, or Scratch. The language changes; the steps do not.

That is why CS50 teaches multiple languages. You are not just collecting syntax. You are learning different tools for different problems — and learning to think in algorithms, which transfer across all of them.

---

## 6. Common confusions

| Confusion | The fix |
|---|---|
| "An algorithm is code." | An algorithm is the **step-by-step idea**. Code is one implementation of it. |
| "Binary search always works." | Only on **sorted** data. On unsorted data, the middle tells you nothing. |
| "Two pages at a time is a different big-O." | It is still **linear** (`O(n)`); it just has a smaller constant factor. |
| "1,000 pages take 500 steps with binary search." | No — about **10**, because each step halves the search space (`2¹⁰ ≈ 1000`). |
| "Big-O measures seconds." | It measures **growth**, not wall-clock time. A slow computer and a fast computer have the same big-O. |
| "The fastest algorithm is always best." | It must be **correct** first. A wrong answer delivered quickly is still wrong. |
| "Logarithms are base-10 only." | In CS, `log n` usually means `log₂ n`. Changing the base only changes a constant factor. |

---

## 7. Check yourself

**1.** What is an algorithm?

<details>
<summary>Answer</summary>

A **step-by-step set of instructions** for solving a problem — transforming an input into an output.

</details>

**2.** What is the worst case for linear search in a 1,000-page phone book?

<details>
<summary>Answer</summary>

About **1,000 page turns** — if the name is on the last page or missing.

</details>

**3.** Why is "two pages at a time" not automatically correct?

<details>
<summary>Answer</summary>

You can **skip over** the target if it is on the page between the two you turned. You need to double back one page to check.

</details>

**4.** How many steps does binary search need for 1,000 pages, and why?

<details>
<summary>Answer</summary>

About **10**, because each step halves the remaining pages and `2¹⁰ = 1024`.

</details>

**5.** What condition must hold for binary search to work?

<details>
<summary>Answer</summary>

The data must be **sorted**. Otherwise, comparing with the middle page does not tell you which half to keep.

</details>

**6.** If the phone book doubles from 1,000 to 2,000 pages, how much more work does each algorithm do?

<details>
<summary>Answer</summary>

Linear and two-at-a-time take **twice as long**. Binary search needs **one more step**.

</details>

**7.** Is `O(n/2)` a better big-O class than `O(n)`?

<details>
<summary>Answer</summary>

No. Big-O ignores constant factors, so both are **`O(n)`**. The `n/2` version is faster in practice, but it still grows linearly.

</details>

---

## 8. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Algorithm** | A step-by-step set of instructions for solving a problem. |
| **Software** | An implementation of algorithms in code. |
| **Input / output** | The data a problem starts with and the result it produces. |
| **Linear search** | Checking items one by one from the beginning. |
| **Binary search** | Repeatedly halving a **sorted** search space. |
| **Big-O notation** | A way to describe how an algorithm's work grows with input size. |
| **`O(n)`** | Work grows linearly with the input size. |
| **`O(log n)`** | Work grows logarithmically; doubling the input adds one step. |
| **Logarithm** | The inverse of exponentiation: `log₂ 1024 = 10` because `2¹⁰ = 1024`. |
| **Correctness** | Whether an algorithm produces the right answer for every valid input. |
| **Efficiency** | How well an algorithm uses time and other resources. |
| **Worst case** | The input that makes an algorithm do the most work. |
| **Constant factor** | A fixed multiplier ignored by big-O but relevant in practice. |

---

## 9. Key takeaways

1. An **algorithm** is a precise recipe for turning input into output; **code** is one implementation of it.
2. The phone-book problem has at least three solutions: **linear**, **two-at-a-time**, and **binary search**.
3. **Binary search** is dramatically faster because each step eliminates **half** the remaining possibilities.
4. Binary search requires **sorted** data.
5. `O(n)` grows in proportion to the input; `O(log n)` grows very slowly. Doubling the input adds just **one step**.
6. **Correctness alone is not enough** — efficiency and good design matter.
7. The choice of algorithm can matter more than the speed of the computer running it.

## 10. Revision card

A one-screen summary for revision. No exercises — just the method and the facts worth remembering.

### The method

1. Open the middle of the **sorted** book.
2. If the name is there, you are done.
3. If it comes earlier, keep the left half; if later, keep the right half.
4. Repeat until one page is left; if the name is not there, quit.

```text
1000 -> 500 -> 250 -> 125 -> 63 -> 32 -> 16 -> 8 -> 4 -> 2 -> 1
~10 steps, because 2^10 = 1024
```

### Rules to remember

| Idea | Value |
|---|---|
| Linear search | `O(n)`: worst case = one check per item |
| Two pages at a time | ~500 turns, still `O(n)`; double back one page |
| Binary search | `O(log n)`: only on sorted data |
| 1,000 pages, binary search | ~10 steps |
| 1,000,000 items | ~20 binary checks vs 1,000,000 linear |
| Doubling the input | 2x work for `O(n)`; 1 extra step for `O(log n)` |
| `log₂ n` | the number of halvings until you reach 1 |
| Big-O is | a growth label, not seconds |
| `O(1)` | fixed work, however big the input |
| Algorithm vs code | The idea vs one implementation of it |

### The one sentence

> Halve a sorted search space and 1,000 pages take about 10 steps, not 1,000.

## What's next

- **[Pseudocode](../pseudocode/README.md)** (1:04:45) — writing the phone-book algorithm in human-readable steps, and meeting functions, conditionals, boolean expressions, and loops.
- Then Scratch.

---

*Notes based on the Lecture 0 transcript, the video's chapter metadata, and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>).*
