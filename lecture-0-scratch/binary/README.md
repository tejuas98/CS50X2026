# Lecture 0 — Binary chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **16:06 – 29:46**
> Previous: [Unary](../unary/README.md) · Next: [ASCII](../ascii/README.md)

## Overview

**Binary** is the number system computers actually use: **base-2**, with only two digits, **0** and **1**. This chapter explains why, how to count in it, and how bits become bytes.

The core reason is hardware: electricity is either flowing or not, so two reliable states are far easier to build than ten.

---

## 1. Counting on one hand

With unary, one hand counts to 5. With binary, the **positions** of your fingers carry meaning:

| Finger | Place value |
|---|---|
| Thumb | 1 |
| Index | 2 |
| Middle | 4 |
| Ring | 8 |
| Pinky | 16 |

- Five fingers give **2⁵ = 32 patterns**, so you can count **0 through 31**.
- Count by raising the fingers whose place values add up to your number: 5 = 4 + 1, so middle + thumb.

Position matters — this is the key idea binary shares with decimal.

---

## 2. Bits and place values

- A **bit** is a **binary digit**: a single 0 or 1.
- In binary, each column is a power of 2: **… 8, 4, 2, 1** (2³, 2², 2¹, 2⁰).
- In decimal, each column is a power of 10: **… 100, 10, 1** (10², 10¹, 10⁰).

### Counting with 3 bits

| Binary | Math | Decimal |
|---|---|---|
| 000 | 4×0 + 2×0 + 1×0 | 0 |
| 001 | 4×0 + 2×0 + 1×1 | 1 |
| 010 | 4×0 + 2×1 + 1×0 | 2 |
| 011 | 4×0 + 2×1 + 1×1 | 3 |
| 100 | 4×1 + 2×0 + 1×0 | 4 |
| 101 | 4×1 + 2×0 + 1×1 | 5 |
| 110 | 4×1 + 2×1 + 1×0 | 6 |
| 111 | 4×1 + 2×1 + 1×1 | 7 |

With 3 bits you can represent **7** as the largest value — 8 possibilities including 0.

To represent **8**, you need a **4th bit**: `1000`.

---

## 3. Light bulbs and transistors

- Think of each bit as a **light bulb**: **off = 0**, **on = 1**.
- A single bulb counts only 0–1.
- Three bulbs count 0–7.
- Inside a computer, the "bulbs" are **transistors** — tiny switches, millions or billions of them, each holding a bit.
- A transistor can let electricity through (1) or block it (0).

---

## 4. Bytes

Computers usually group bits in **8s**:

- **1 byte = 8 bits**
- 8 bits give **2⁸ = 256** patterns: **0 through 255**.
- `11111111` = 128 + 64 + 32 + 16 + 8 + 4 + 2 + 1 = **255**
- `00000101` = 4 + 1 = **5**
- `00000000` = **0**

256 shows up everywhere in computing — e.g., old displays that could show only 256 colors.

| Term | Size |
|---|---|
| Bit | 1 binary digit |
| Byte | 8 bits |
| Kilobyte (KB) | ~1,000 bytes |
| Megabyte (MB) | ~1,000,000 bytes |
| Gigabyte (GB) | ~1,000,000,000 bytes |

---

## 5. Bigger numbers

- **32 bits**: 2³² ≈ **4.29 billion** patterns. With negatives, roughly ±2 billion.
- **64 bits**: 2⁶⁴ ≈ **18.4 quintillion** patterns — common in modern laptops and phones.

The pattern: each extra bit **doubles** the range.

---

## 6. Overflow

If you keep adding 1 but have no room for the next bit, the number wraps around:

```
 1111  (15)
+0001
------
10000  → only 0000 fits in 4 bits → 0
```

This is **overflow**. It explains real bugs and was why the lecture warned that running out of bits can make a counter jump back to zero.

---

## 7. Why this matters for AI

The AI boom is partly a hardware story: computers became exponentially faster, gained much more memory, and the world produced enormous amounts of data. That confluence — hardware meeting the math — is what makes models like `gpt-5` possible.

---

## 8. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Binary** | Base-2 number system using only 0 and 1. |
| **Base-2** | Another name for binary — two digits. |
| **Bit** | A single binary digit (0 or 1). |
| **Byte** | 8 bits; 256 possible values (0–255). |
| **Place value** | The weight of each column (e.g., 8, 4, 2, 1 in binary). |
| **Transistor** | A tiny switch inside a computer that stores a bit via on/off. |
| **Overflow** | When a value is too big for the available bits and wraps around. |
| **Decimal** | Base-10, the everyday number system (0–9). |

---

## 9. Key takeaways

1. Binary uses only **0 and 1**; each position is a power of 2.
2. **8 bits = 1 byte**, giving values **0–255**.
3. More bits mean exponentially more values: 32 bits ≈ 4 billion, 64 bits ≈ 18 quintillion.
4. **Overflow** happens when there aren't enough bits.
5. Hardware (transistors, electricity) is why binary is the computer's native language.

## What's next

- **[ASCII](../ascii/README.md)** (29:46) — how letters get mapped to numbers.
- Then Unicode, Color, Representation, Algorithms, Pseudocode, and Scratch.

---

*Notes based on the Lecture 0 transcript and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>); chapter timestamps taken from the video's chapter metadata.*
