# Lecture 0 — ASCII chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **29:46 – 40:52**
> Previous: [Binary](../binary/README.md) · Next: [Unicode](../unicode/README.md)

## Overview

Binary lets computers store **numbers**. To store **text**, we need an agreed-upon mapping from letters to numbers. That mapping is **ASCII** — the American Standard Code for Information Interchange.

The big idea: a pattern of bits has **no inherent meaning**. Context (the program, the file type) decides whether `01000001` is the number 65, the letter `A`, or part of a color.

---

## 1. Giving letters a number

- Computers only have zeros and ones.
- To represent `A`, `B`, `C`, humans standardized on numbers for each character.
- A byte per character is the common unit.

ASCII was created decades ago and is still the foundation of text encoding today.

---

## 2. ASCII basics

| Character | Decimal | Binary |
|---|---|---|
| A | 65 | 01000001 |
| B | 66 | 01000010 |
| C | 67 | 01000011 |
| H | 72 | 01001000 |
| I | 73 | 01001001 |
| O | 79 | 01001111 |
| W | 87 | 01010111 |
| a | 97 | 01100001 |
| b | 98 | 01100010 |
| z | 122 | 01111010 |

The uppercase letters run **65–90**; lowercase letters run **97–122**.

### The 32 trick

Lowercase letters are exactly **32 more** than their uppercase versions (97 − 65 = 32). In binary, that means **one bit** differs — the 32's place. A computer can switch case by flipping that single bit.

---

## 3. "HI!" in bytes

The message `HI!` is three characters, so three bytes:

| Letter | Decimal | Binary |
|---|---|---|
| H | 72 | 01001000 |
| I | 73 | 01001001 |
| ! | 33 | 00100001 |

If you received those three bytes in a text message, your phone would render **HI!** — because it agrees on the ASCII mapping.

---

## 4. The ASCII chart and its limits

- ASCII defines **128 codes**, numbered **0–127**, which fit in **7 bits**.
- A byte has **8 bits**, so there are **256 possible bit patterns** — but standard ASCII uses only the lower half (0–127). The upper half (128–255) was left for extended/vendor-specific characters.
- Codes 0–31 are control characters (newline, tab, etc.); 32–126 are printable; 127 is DEL.

The complete 128-entry table is in **[ascii-table.md](ascii-table.md)**. You can also read more about ASCII on [Wikipedia](https://en.wikipedia.org/wiki/ASCII).

**The limitation:** 128 standard codes are enough for English letters, digits, and common punctuation — but not for accented characters, other writing systems, or emoji. That's why **Unicode** exists.

---

## 5. The volunteer demo: spelling "BOW"

Eight volunteers each held one bit. In three rounds they spelled:

| Round | Decimal | Binary | Character |
|---|---|---|---|
| 1 | 66 | 01000010 | B |
| 2 | 79 | 01001111 | O |
| 3 | 87 | 01010111 | W |

Which spells **BOW** — proof that a shared standard lets 8 people (or 8 bits) communicate a message.

---

## 6. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **ASCII** | American Standard Code for Information Interchange — a mapping of characters to numbers. |
| **Character code** | The number assigned to a character (e.g., A = 65). |
| **Encoding** | A standard way of representing information as numbers/bits. |
| **Control character** | A non-printable code (e.g., newline) in the ASCII range 0–31. |
| **Context** | The interpretation a program gives to a pattern of bits (number vs letter vs color). |

---

## 7. Key takeaways

1. Text is stored as **numbers**, via an agreed-upon mapping.
2. ASCII maps `A`=65, `B`=66, … and lowercase letters are 32 above uppercase.
3. One character generally takes **one byte**.
4. ASCII defines **128** standard codes — enough for English, not for the world.
5. The same bits can mean different things depending on context.

## What's next

- **[Unicode](../unicode/README.md)** (40:52) — expanding the character set to all languages and emoji.
- Then Color, Representation, Algorithms, Pseudocode, and Scratch.

---

*Notes based on the Lecture 0 transcript and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>); chapter timestamps taken from the video's chapter metadata.*
