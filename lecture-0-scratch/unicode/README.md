# Lecture 0 — Unicode chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **40:52 – 44:57**
> Previous: [ASCII](../ascii/README.md) · Next: [Color](../color/README.md)

## Overview

ASCII runs out of room at 256 symbols. **Unicode** is the modern superset: a standard that aims to represent **all human languages** — past, present, and future — plus symbols and emoji.

The key idea: a character's **code point** is standardized, but how it is **drawn** can vary by platform.

---

## 1. Why ASCII wasn't enough

- Standard ASCII defines only **128 codes** (0–127), even though a byte can hold 256 patterns.
- That covers English letters, digits, and punctuation — not:
  - accented characters (é, ñ, ü);
  - non-Latin scripts (Greek, Cyrillic, Arabic, Hebrew, Chinese, Japanese, Korean, Hindi…);
  - many symbols and emoji.
- So the world needed a much larger character set.

---

## 2. Unicode

- A standard maintained by the **Unicode Consortium**, charged with creating a digital representation of **all human language — past, present, and future**.
- Uses more bits per character than ASCII: **16, 24, or even 32 bits** in the lecture's framing.
- With 32 bits there are up to **~4 billion** possible patterns — far more room than ASCII's 128.
- It is a **superset of ASCII**: the first 128 code points match ASCII, so old English text still works.
- The standard is actively maintained; **new characters and emoji are added over time**.

Unicode assigns each character a number called a **code point** (written like `U+1F602`). The actual bytes used to store that code point depend on the **encoding** (e.g., UTF-8, UTF-16).

> **Good to know:** in practice, Unicode code points run from `U+0000` to `U+10FFFF` — about **1.1 million** possible characters, of which over 150,000 are assigned today. The lecture's "4 billion" is the size of a 32-bit space, showing how much headroom there is.

---

## 3. Emoji are characters

Emoji look like images, but they are **characters** in Unicode:

- Each emoji has a **code point** and is stored as bits like any other character.
- The **font/rendering** decides what it looks like. Apple, Google, Microsoft, and Telegram each draw the same emoji differently.
- Example: the **face with tears of joy** emoji.
  - On iOS it looks one way; on Android another; on Telegram it may even be animated.
  - Same underlying character, different artwork.

So when you send an emoji, you are not really sending a picture — you are sending a **number** that the recipient's device draws.

---

## 4. The bytes behind 😂

The lecture shows a 32-bit pattern for the face with tears of joy and computes it as **4,036,991,106**.

- The emoji's Unicode code point is **U+1F602**.
- In **UTF-8**, it is stored as four bytes: **F0 9F 98 82**.
- Interpreted as a 32-bit integer, `F0 9F 98 82` = **4,036,991,106** — the number on the slide.

This is a nice reminder that encodings are layered: a code point, a byte encoding, and a rendered glyph are three different things.

---

## 5. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Unicode** | A standard character set covering the world's writing systems and emoji. |
| **Code point** | The number Unicode assigns to a character (e.g., U+1F602). |
| **Encoding** | How code points are stored as bytes (UTF-8, UTF-16, …). |
| **Emoji** | Characters rendered as colorful images, standardized by Unicode. |
| **Glyph / font** | The visual design a platform uses to draw a character. |
| **Superset** | A set that contains everything in another set (Unicode contains ASCII). |

---

## 6. Key takeaways

1. ASCII's 256 symbols can't represent the world's languages.
2. **Unicode** extends the character set to millions of possible characters (and emoji).
3. Unicode standardizes the **character**, not the **artwork** — platforms render emoji differently.
4. Text files are still just bytes; the encoding tells software how to interpret them.

Learn more: [Unicode](https://en.wikipedia.org/wiki/Unicode) · [Emoji](https://en.wikipedia.org/wiki/Emoji).

## What's next

- **[Color](../color/README.md)** (44:57) — representing colors with RGB.
- Then Representation, Algorithms, Pseudocode, and Scratch.

---

*Notes based on the Lecture 0 transcript and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>); chapter timestamps taken from the video's chapter metadata.*
