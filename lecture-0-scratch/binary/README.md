# Lecture 0 — Binary chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **16:06 – 29:46**
> Previous: [Unary](../unary/README.md) · Next: [ASCII](../ascii/README.md)

## Overview

Binary is how computers write numbers using only two symbols: **0** and **1**. This page builds the idea from scratch. You do not need any prior knowledge of binary. We start with your hand, move to light bulbs, and end with bytes.

The one sentence to remember:

> **Each position is worth twice as much as the position to its right.**

That is the whole trick. Everything else follows from it.

---

## 1. The problem: counting past 5 on one hand

Hold up one hand. Normally you count by adding fingers: one finger = 1, two fingers = 2, and so on up to five. That is **unary** — every finger is worth exactly 1.

But look at a finger differently. A finger is either **up** or **down**. Five fingers therefore have **2 × 2 × 2 × 2 × 2 = 32** possible patterns. If each finger had a different fixed value, those patterns could represent 32 different numbers — from 0 to 31 — instead of only 0 to 5.

So let's agree on a value for each finger, starting at 1 and doubling:

| Finger | Thumb | Index | Middle | Ring | Pinky |
|---|---:|---:|---:|---:|---:|
| Value | 1 | 2 | 4 | 8 | 16 |

Why double? Because each new position should be worth twice the previous one. We will see exactly why in section 3.

Now a number is the **sum of the values of the fingers that are up**:

| Number | Fingers up | Math |
|---:|---|---|
| 0 | none | — |
| 1 | thumb | 1 |
| 2 | index | 2 |
| 3 | index + thumb | 2 + 1 |
| 4 | middle | 4 |
| 5 | middle + thumb | 4 + 1 |
| 6 | middle + index | 4 + 2 |
| 7 | middle + index + thumb | 4 + 2 + 1 |
| 8 | ring | 8 |
| 13 | ring + middle + thumb | 8 + 4 + 1 |
| 21 | pinky + middle + thumb | 16 + 4 + 1 |
| 31 | all five | 16 + 8 + 4 + 2 + 1 |

**Pause and try:** show **13** on one hand.

<details>
<summary>Answer</summary>

13 = 8 + 4 + 1, so raise the **ring**, **middle**, and **thumb**.

</details>

**Pause and try:** show **21**.

<details>
<summary>Answer</summary>

21 = 16 + 4 + 1, so raise the **pinky**, **middle**, and **thumb**.

</details>

The order of the fingers does not matter. What matters is **which fingers are up**. The pattern of up/down is the number.

![Five fingers labeled 1, 2, 4, 8, 16; the thumb, middle, and ring are up, making 13](visuals/finger_binary.svg)

*The thumb, middle, and ring are up: 1 + 4 + 8 = 13. In binary that is `01101`.*

---

## 2. The same idea with light bulbs

A computer has no fingers. It has electricity, and electricity is either flowing or not. So use a light bulb:

- **off = 0**
- **on = 1**

One bulb can show 0 or 1. Two bulbs give four patterns:

| Bulbs | Meaning | Decimal |
|---|---|---:|
| off, off | 0 | 0 |
| off, on | 1 | 1 |
| on, off | 2 | 2 |
| on, on | 3 | 3 |

Three bulbs give eight patterns, 0 through 7.

The trick is the same as the fingers: put the bulbs in a row, give each one a doubling value, and **add the values of the bulbs that are on**.

```
4   2   1
0   1   1   ->  0×4 + 1×2 + 1×1 = 3
```

Inside a computer, the "bulbs" are **transistors** — tiny electrically controlled switches. A modern chip contains billions of them. Each transistor holds one **bit**.

Why only two states? Because "on" and "off" are easy to tell apart. If a wire had to distinguish ten different voltage levels, tiny fluctuations would cause mistakes. Two states are cheap, fast, and reliable. That is the hardware reason binary won.

---

## 3. Bits, and why each place doubles

A **bit** is a single binary digit: **0 or 1**. The word comes from **bi**nary digi**t**.

In everyday **decimal** (base 10), each column is **10 times** the column to its right:

```
thousands  hundreds  tens  ones
  1000       100      10    1
```

So `123` means:

```
1 × 100  +  2 × 10  +  3 × 1  =  123
```

Binary is **base 2**: it has only two digits, 0 and 1. So each column is **2 times** the column to its right:

```
eights  fours  twos  ones
  8       4      2     1
```

So `101` means:

```
1 × 4  +  0 × 2  +  1 × 1  =  5
```

**Important:** `10` in binary is **two**, not ten. The symbols look like decimal, but the base is different. Read binary column by column, not as a decimal word.

### A useful way to think about it

In decimal, when you reach 9 and add 1, the 9 becomes 0 and you carry a 1 into the next column: 9 → 10. Binary does the same thing, except it runs out of digits after **1**:

```
0
1
10   <- carry: the ones place rolled over
11
100  <- carry again
101
110
111
```

That is why binary looks like a pattern of rolling over. The rightmost bit flips every step, the next bit every two steps, the next every four, and so on.

---

## 4. Counting from 0 to 7 with three bits

Three bits have the place values **4, 2, 1**. There are **2³ = 2 × 2 × 2 = 8** patterns:

| Binary | Expanded | Decimal |
|---|---|---:|
| 000 | 0×4 + 0×2 + 0×1 | 0 |
| 001 | 0×4 + 0×2 + 1×1 | 1 |
| 010 | 0×4 + 1×2 + 0×1 | 2 |
| 011 | 0×4 + 1×2 + 1×1 | 3 |
| 100 | 1×4 + 0×2 + 0×1 | 4 |
| 101 | 1×4 + 0×2 + 1×1 | 5 |
| 110 | 1×4 + 1×2 + 0×1 | 6 |
| 111 | 1×4 + 1×2 + 1×1 | 7 |

With three bits, the **largest value is 7**. There are **8 values total**, because 0 is one of them.

What about 8? There is no way to make 8 from 4, 2, and 1 if each bit can only be used once. You need a **fourth bit**, worth 8:

```
1 0 0 0   =   8
```

This is the recurring pattern: **each new bit doubles the range**.

- 1 bit: 0–1
- 2 bits: 0–3
- 3 bits: 0–7
- 4 bits: 0–15
- 5 bits: 0–31
- 8 bits: 0–255

![A four-bit counter counting from 0 to 15, then overflowing back to 0](visuals/binary_counter.gif)

*Four bits can count from 0 to 15. Add one more and the counter overflows back to 0.*

---

## 5. A byte is eight bits

Computers usually group bits in **8s**. That group is called a **byte**.

> **1 byte = 8 bits**

The place values of a byte are:

```
128  64  32  16   8   4   2   1
```

Examples:

| Binary | Math | Decimal |
|---|---|---:|
| `00000000` | all off | 0 |
| `00000001` | 1 | 1 |
| `00000101` | 4 + 1 | 5 |
| `00001010` | 8 + 2 | 10 |
| `11111111` | 128+64+32+16+8+4+2+1 | 255 |

There are **2⁸ = 256** patterns in a byte, so a byte can hold **0 through 255**.

![Eight bit boxes with place values 128 to 1, showing 11111111 = 255 and 00000101 = 5](visuals/byte.svg)

*The same eight positions, read two ways: all ones is 255; `00000101` is 5.*

Be careful with the two numbers:

- **255** is the **largest value** a byte can hold.
- **256** is the **number of different values**, including 0.

256 shows up everywhere in computing. For example, old displays could show only 256 colors because 8 bits can encode 256 different values. Some image formats still use 256-color palettes.

**Pause and try:** what is `00000110` in decimal?

<details>
<summary>Answer</summary>

4 + 2 = **6**.

</details>

**Pause and try:** what is `00001001` in decimal?

<details>
<summary>Answer</summary>

8 + 1 = **9**.

</details>

---

## 6. Bigger numbers, and overflow

Each extra bit doubles the number of patterns:

| Bits | Values | Largest unsigned value |
|---:|---|---:|
| 4 | 16 | 15 |
| 8 | 256 | 255 |
| 16 | 65,536 | 65,535 |
| 32 | 4,294,967,296 | 4,294,967,295 (~4.29 billion) |
| 64 | 18,446,744,073,709,551,616 | ~18.4 quintillion |

With 32 bits, if you also need to store **negative** numbers, you split the range roughly in half: about **−2.1 billion to +2.1 billion**. That is why the lecture says "roughly 4 billion, or 2 billion if you want negatives."

### Overflow

What happens if you add 1 to the largest value and there is no room for another bit?

```
  1111   (15)
+ 0001   (1)
-------
 10000   (16)   <- needs 5 bits
```

With only 4 bits, the leading 1 has nowhere to go, so the result becomes `0000` — **0**. The counter has **wrapped around**.

This is called **overflow**. It is not just a textbook idea: it has caused real bugs in games, software, and financial systems. The fix is to use more bits, or to detect the overflow before it happens.

---

## 7. Why this matters for AI

The recent AI boom is partly a hardware story. Computers became exponentially faster, gained much more memory, and the world produced enormous amounts of data. That confluence — fast hardware meeting the mathematics and statistics of machine learning — is what makes models like `gpt-5` possible.

So binary is not an isolated topic. It is the bottom layer that everything else stands on: numbers, then text, then images, then algorithms, then AI.

---

## 8. Common confusions

| Confusion | The fix |
|---|---|
| "Binary `10` means ten." | No — `10` in binary is **2**. The base changed. |
| "A bit and a byte are the same." | A **bit** is one 0/1. A **byte** is **8 bits**. |
| "255 and 256 are the same." | **255** is the largest byte value; **256** is the count of values (0–255). |
| "Why not just use decimal in computers?" | Ten voltage levels are harder to distinguish reliably than on/off. |
| "Does a leading zero change the number?" | No. `00101` and `101` are both 5; leading zeros just pad to a fixed width. |
| "What does 2⁸ mean?" | 2 multiplied by itself 8 times: 2×2×2×2×2×2×2×2 = **256**. |

---

## 9. Check yourself

Try these before looking at the answers.

**1.** What is `0110` in decimal?

<details>
<summary>Answer</summary>

0×8 + 1×4 + 1×2 + 0×1 = **6**.

</details>

**2.** Write **9** as a 4-bit binary number.

<details>
<summary>Answer</summary>

9 = 8 + 1, so **`1001`**.

</details>

**3.** How many different values can 5 bits represent?

<details>
<summary>Answer</summary>

2⁵ = **32** values, from 0 to 31.

</details>

**4.** How many bits are in one byte, and how many values does one byte have?

<details>
<summary>Answer</summary>

**8 bits**; **256 values** (0–255).

</details>

**5.** What happens if you add 1 to `111` using only 3 bits?

<details>
<summary>Answer</summary>

The result is 8, which needs 4 bits. With only 3 bits, it becomes **`000`** — the value wraps to 0. That is **overflow**.

</details>

---

## 10. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Binary** | Base-2 number system using only 0 and 1. |
| **Base** | How many digits a number system uses. Decimal is base 10; binary is base 2. |
| **Bit** | A single binary digit (0 or 1). |
| **Byte** | 8 bits; 256 possible values (0–255). |
| **Place value** | The weight of each column (e.g., 128, 64, 32 … 1 in a byte). |
| **Transistor** | A tiny switch inside a computer that stores a bit via on/off. |
| **Overflow** | When a value is too big for the available bits and wraps around. |
| **Decimal** | Base-10, the everyday number system (0–9). |
| **Unary** | Base-1: one symbol, added repeatedly. |
| **Unsigned** | A number that cannot be negative, so all bits are used for magnitude. |

---

## 11. Key takeaways

1. Binary uses only **0 and 1**; each position is worth **twice** the position to its right.
2. A **bit** is one binary digit; **8 bits = 1 byte**.
3. Eight bits give **256 patterns**, so a byte holds **0–255**.
4. More bits mean exponentially more values: 32 bits ≈ 4 billion, 64 bits ≈ 18 quintillion.
5. **Overflow** happens when the result does not fit in the available bits.
6. Binary is the bottom layer: numbers → text → images → algorithms → AI.

## 12. Revision card

A one-screen summary for when you come back later. No exercises here — just the method and the numbers worth remembering.

### The method

**Binary → decimal**

1. Write the place values under the bits, right to left.
2. Ignore every column with a `0`.
3. Add the values above the `1`s.

```text
1   1   0   1
8   4   2   1
= 8 + 4 + 1 = 13
```

**Decimal → binary**

1. Find the largest place value that fits.
2. Write `1` there, subtract it, and continue with the remainder.
3. Write `0` wherever the place value does not fit.

```text
13 -> 8 fits  (remainder 5)
   -> 4 fits  (remainder 1)
   -> 2 does not fit
   -> 1 fits
= 1101
```

### Place values

| Width | Place values |
|---|---|
| 4-bit | `8 4 2 1` |
| 8-bit (1 byte) | `128 64 32 16 8 4 2 1` |

### Numbers to remember

| Idea | Value |
|---|---|
| 1 bit | 2 values: `0–1` |
| 4 bits | 16 values: `0–15` |
| 8 bits = 1 byte | 256 values: `0–255` |
| Largest byte | `255` |
| ASCII `A` | `65` = `01000001` |
| RGB channel | 8 bits, `0–255` |
| RGB red | `(255, 0, 0)`; 24 bits per pixel |
| RGB colors | `16,777,216` |
| Binary `10` | **2**, not ten |
| Leading zeros | Do not change the value |
| Overflow | The extra bit is lost; the value wraps |

### The one sentence

> Each position doubles to the left; `1` includes it, `0` skips it; add what you include.

> **Why 255, not 256?** A byte has 256 patterns, but they start at 0, so the largest is 255.

## What's next

- **[ASCII](../ascii/README.md)** (29:46) — how letters get mapped to numbers.
- Then Unicode, Color, Representation, Algorithms, Pseudocode, and Scratch.

---

*Notes based on the Lecture 0 transcript and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>); chapter timestamps taken from the video's chapter metadata.*
