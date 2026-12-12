# Lecture 0 — Unary chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **15:36 – 16:06**
> Previous: [Computer Science](../computer-science/README.md) · Next: [Binary](../binary/README.md) (16:06)

## Overview

This 30-second chapter introduces the simplest way humans count — **unary**, also called **base-1** — and shows why it quickly stops being practical. It is the stepping stone to binary, which the next chapter covers.

The key idea: in unary you have **only one symbol**, so you represent a number by **repeating that symbol** — fingers, tally marks, or light bulbs.

---

## 1. What is unary?

- **Unary notation** uses a single symbol (one "digit").
- To represent a number, you repeat the symbol that many times.
- It is also called **base-1**, because there is only one digit available.

Human examples:

- Counting on your fingers: one finger = 1, two fingers = 2, and so on.
- Tally marks: `•`, `••`, `•••`, `••••`…

There are no place values and no clever encoding — the value is literally the **count of symbols**.

---

## 2. The lecture example: counting on one hand

Malan asks: with **one human hand**, how high can you count?

- Using unary, you get **1, 2, 3, 4, 5** — one finger per number.
- To go past 5, you need **another hand, your toes, or something else**.
- His conclusion: unary is **"fairly limiting."**

The official notes use a related everyday example: taking **attendance** for a class by counting **one finger at a time**.

---

## 3. Why unary doesn't scale

- Space grows **linearly** with the number: representing `n` needs `n` symbols.
- Later in the lecture, Malan points out what this would mean for a computer: representing **255** in unary would require **255 light bulbs turned on** — versus just **8 bits** in binary.
- Computer hardware is happiest with two clear states (electricity **on** or **off**), which is why binary wins.

Unary is simple and intuitive, but it is not how computers count.

---

## 4. Unary vs decimal vs binary

| Number | Unary (base 1) | Decimal (base 10) | Binary (base 2) |
|---|---|---|---|
| 1 | • | 1 | 1 |
| 2 | •• | 2 | 10 |
| 3 | ••• | 3 | 11 |
| 4 | •••• | 4 | 100 |
| 5 | ••••• | 5 | 101 |

Notice how binary needs fewer symbols as numbers grow — that efficiency is the whole point of the next chapter.

---

## 5. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Unary** | A number system that uses a single symbol, repeated to represent values. |
| **Base-1** | Another name for unary — only one digit is available. |
| **Base** | How many distinct digits a number system uses (base-1 = unary, base-2 = binary, base-10 = decimal). |
| **Decimal / base-10** | The everyday system using digits 0–9. |
| **Binary / base-2** | The computer's system using only 0 and 1 (previewed at the end of this chapter). |
| **Tally** | A mark used to count in unary. |

---

## 6. Key takeaways

1. **Unary is the simplest representation**: one symbol, repeated. Value = number of symbols.
2. It works naturally for **fingers and tally marks**, but becomes impractical fast.
3. It motivates **binary**: with two symbols and place values, computers can represent large numbers compactly.
4. Representation is always a **choice** — and better representations unlock better problem solving.

## What's next

- **Binary** (16:06 – 29:46) — base-2, bits, light bulbs, transistors, bytes, and counting up to 255.
- Then ASCII, Unicode, Color, Representation, Algorithms, Pseudocode, and Scratch.

---

*Notes based on the Lecture 0 transcript and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>); chapter timestamps taken from the video's chapter metadata.*
