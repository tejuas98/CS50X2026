# Lecture 0 — Unary chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **15:36 – 16:06**
> Previous: [Computer Science](../computer-science/README.md) · Next: [Binary](../binary/README.md) (16:06)

## Overview

Before binary, humans count with **unary** — also called **base-1**. It is the simplest possible number system: you have **one symbol**, and you represent a number by **repeating that symbol**.

Fingers, tally marks, and a row of light bulbs are all unary. It works, but it does not scale. This short chapter shows why, and sets up the next chapter, where a second symbol changes everything.

![Tally marks for 1, 3, 5, and 8, compared with 13 marks versus binary 1101](visuals/unary_tally.svg)

*Unary is counting by repetition. To represent 13, you need 13 marks; binary needs only four bits.*

---

## 1. What is unary?

- **Unary notation** uses a single symbol — one "digit."
- To represent a number, you repeat the symbol that many times.
- It is called **base-1** because there is only one digit available.

Human examples:

- Counting on your fingers: one finger = 1, two fingers = 2, and so on.
- Tally marks: `•`, `••`, `•••`, `••••`…
- A row of light bulbs: one bulb on per unit.

There are no place values and no clever encoding. The value is literally the **count of symbols**.

---

## 2. The lecture example: counting on one hand

Malan asks: with **one human hand**, how high can you count?

- Using unary, you get **1, 2, 3, 4, 5** — one finger per number.
- To go past 5, you need **another hand, your toes, or something else**.
- His conclusion: unary is **"fairly limiting."**

The official notes use a related everyday example: taking **attendance** for a class by counting **one finger at a time**.

![A tally row growing from 0 to 8 while the binary value stays four bits wide](visuals/unary_count.gif)

*The tally row grows one mark per number. The binary row stays four bits wide.*

---

## 3. Why unary doesn't scale

The problem is **space**:

- Representing `n` in unary needs `n` symbols.
- Representing **255** in unary would need **255 light bulbs turned on**.
- Binary represents 255 with just **8 bits** — eight switches.

That difference is not cosmetic. Hardware has to store and move every symbol. A representation that grows one-for-one with the number wastes space and energy.

Computer hardware is also happiest with two clear states — electricity **on** or **off**. Binary matches that reality; unary does not.

---

## 4. Unary vs decimal vs binary

| Number | Unary (base 1) | Decimal (base 10) | Binary (base 2) |
|---:|---|---|---|
| 1 | • | 1 | 1 |
| 2 | •• | 2 | 10 |
| 3 | ••• | 3 | 11 |
| 4 | •••• | 4 | 100 |
| 5 | ••••• | 5 | 101 |
| 8 | •••••••• | 8 | 1000 |
| 13 | ••••••••••••• | 13 | 1101 |

Notice how binary needs **fewer symbols** as numbers grow. That efficiency is the whole point of the next chapter.

---

## 5. Common confusions

| Confusion | The fix |
|---|---|
| "Unary is not really a number system." | It is. It is **base-1**: one digit, repeated. |
| "Fingers are always unary." | They are unary only if each finger counts as 1. In the Binary chapter, fingers get **place values** instead. |
| "Unary is useless." | It is simple and intuitive, and it is a useful stepping stone. It is just not how computers count. |
| "More symbols always means a better system." | What matters is **place value**, not the number of symbols. Binary beats unary with only two symbols. |

---

## 6. Check yourself

**1.** What does "base-1" mean?

<details>
<summary>Answer</summary>

There is only **one digit** available, so values are represented by repeating that one symbol.

</details>

**2.** How many symbols does unary need to represent 12?

<details>
<summary>Answer</summary>

**12** symbols.

</details>

**3.** Why is unary impractical for computers?

<details>
<summary>Answer</summary>

The space needed grows **one-for-one** with the number. Representing 255 would need 255 symbols, while binary needs only 8 bits.

</details>

**4.** What is the key difference between unary and binary?

<details>
<summary>Answer</summary>

Unary has **one symbol and no place values**. Binary has **two symbols and place values**, so each position can stand for a different power of two.

</details>

---

## 7. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Unary** | A number system that uses a single symbol, repeated to represent values. |
| **Base-1** | Another name for unary — only one digit is available. |
| **Base** | How many distinct digits a number system uses (base-1 = unary, base-2 = binary, base-10 = decimal). |
| **Decimal / base-10** | The everyday system using digits 0–9. |
| **Binary / base-2** | The computer's system using only 0 and 1. |
| **Tally** | A mark used to count in unary. |

---

## 8. Key takeaways

1. **Unary is the simplest representation**: one symbol, repeated. Value = number of symbols.
2. It works naturally for **fingers and tally marks**, but becomes impractical fast.
3. It motivates **binary**: with two symbols and place values, computers can represent large numbers compactly.
4. Representation is always a **choice** — and better representations unlock better problem solving.

## 9. Revision card

A one-screen summary for revision. No exercises — just the method and the facts worth remembering.

### The method

1. Pick one symbol: a finger, a tally mark, a lit bulb.
2. Repeat it once per unit; the value is the count of symbols.
3. To go higher, add more symbols. There are no place values.

```text
13 -> •••••••••••••   (13 marks)
13 -> 1101            (4 bits in binary)
```

### Numbers to remember

| Idea | Value |
|---|---|
| Base | 1: a single symbol, repeated |
| One hand in unary | 1 to 5 |
| `n` in unary | `n` symbols |
| 13 in unary | 13 marks |
| 13 in binary | `1101`, 4 bits |
| 255 in unary | 255 light bulbs |
| 255 in binary | 8 bits |

### The one sentence

> Unary has one symbol and no place values: the value is simply how many marks you wrote.

## What's next

- **[Binary](../binary/README.md)** (16:06 – 29:46) — base-2, bits, light bulbs, transistors, bytes, and counting up to 255.
- Then ASCII, Unicode, Color, Representation, Algorithms, Pseudocode, and Scratch.

---

*Notes based on the Lecture 0 transcript and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>); chapter timestamps taken from the video's chapter metadata.*
